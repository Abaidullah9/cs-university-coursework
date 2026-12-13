import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import joblib
import warnings
warnings.filterwarnings("ignore")

# --- CONFIGURATION ---
DATASET_DIR = r'D:\Semeser_6\ML\Assignment\Urdu Alphabet Dataset' 
BATCH_SIZE = 16
EPOCHS = 15
LEARNING_RATE = 0.001

print("Starting End-to-End ML Pipeline (CNN vs Random Forest)...")

# ==========================================
# Phase 1: DATA PREPROCESSING 
# ==========================================
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((64, 64)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

full_dataset = datasets.ImageFolder(root=DATASET_DIR, transform=transform)
class_names = full_dataset.classes
num_classes = len(class_names)

# Split dataset (80% Train, 20% Val)
train_size = int(0.8 * len(full_dataset))
val_size = len(full_dataset) - train_size
train_dataset, val_dataset = torch.utils.data.random_split(full_dataset, [train_size, val_size])

train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=BATCH_SIZE, shuffle=False)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ==========================================
# Phase 2: MODEL 1 - CUSTOM CNN
# ==========================================
print("\n--- Training Custom CNN ---")
class CustomCNN(nn.Module):
    def __init__(self, num_classes):
        super(CustomCNN, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.fc1 = nn.Linear(64 * 16 * 16, 128)
        self.fc2 = nn.Linear(128, num_classes)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.pool(self.relu(self.conv1(x)))
        x = self.pool(self.relu(self.conv2(x)))
        x = x.view(-1, 64 * 16 * 16)
        x = self.relu(self.fc1(x))
        x = self.fc2(x)
        return x

cnn_model = CustomCNN(num_classes).to(device)
cnn_optimizer = optim.Adam(cnn_model.parameters(), lr=LEARNING_RATE)
cnn_criterion = nn.CrossEntropyLoss()

cnn_history = {'train_loss': [], 'val_loss': [], 'train_acc': [], 'val_acc': []}

for epoch in range(EPOCHS):
    cnn_model.train()
    running_loss, correct, total = 0.0, 0, 0
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        cnn_optimizer.zero_grad()
        outputs = cnn_model(images)
        loss = cnn_criterion(outputs, labels)
        loss.backward()
        cnn_optimizer.step()
        
        running_loss += loss.item() * images.size(0)
        _, predicted = torch.max(outputs, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()
        
    cnn_history['train_loss'].append(running_loss / total)
    cnn_history['train_acc'].append(correct / total)
    
    # Validation
    cnn_model.eval()
    val_loss, val_correct, val_total = 0.0, 0, 0
    with torch.no_grad():
        for images, labels in val_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = cnn_model(images)
            loss = cnn_criterion(outputs, labels)
            val_loss += loss.item() * images.size(0)
            _, predicted = torch.max(outputs, 1)
            val_total += labels.size(0)
            val_correct += (predicted == labels).sum().item()
            
    cnn_history['val_loss'].append(val_loss / val_total)
    cnn_history['val_acc'].append(val_correct / val_total)
    print(f"Epoch {epoch+1}/{EPOCHS} | CNN Train Acc: {cnn_history['train_acc'][-1]:.4f} | CNN Val Acc: {cnn_history['val_acc'][-1]:.4f}")

# Extract CNN Evaluation Metrics
cnn_model.eval()
cnn_preds, cnn_true = [], []
with torch.no_grad():
    for images, labels in val_loader:
        images = images.to(device)
        outputs = cnn_model(images)
        _, preds = torch.max(outputs, 1)
        cnn_preds.extend(preds.cpu().numpy())
        cnn_true.extend(labels.numpy())

cnn_acc = accuracy_score(cnn_true, cnn_preds)
cnn_f1 = f1_score(cnn_true, cnn_preds, average='macro')
torch.save(cnn_model.state_dict(), 'urdu_cnn_model.pth')

# ==========================================
# Phase 3: MODEL 2 - RANDOM FOREST
# ==========================================
print("\n--- Training Random Forest Classifier ---")
def extract_flattened_features(dataloader):
    X, y = [], []
    for images, labels in dataloader:
        X.extend(images.view(images.size(0), -1).numpy())
        y.extend(labels.numpy())
    return np.array(X), np.array(y)

X_train, y_train = extract_flattened_features(train_loader)
X_test, y_test = extract_flattened_features(val_loader)

# To generate a training curve, we use warm_start=True to add trees incrementally
rf_model = RandomForestClassifier(n_estimators=0, warm_start=True, random_state=42, n_jobs=-1)
rf_history = {'train_acc': [], 'val_acc': [], 'n_trees': []}

# Incrementally add 5 trees at a time until we reach 100
for n_trees in range(5, 105, 5):
    rf_model.n_estimators = n_trees
    rf_model.fit(X_train, y_train)
    
    train_preds = rf_model.predict(X_train)
    val_preds = rf_model.predict(X_test)
    
    rf_history['train_acc'].append(accuracy_score(y_train, train_preds))
    rf_history['val_acc'].append(accuracy_score(y_test, val_preds))
    rf_history['n_trees'].append(n_trees)
    print(f"RF Trees: {n_trees}/100 | Train Acc: {rf_history['train_acc'][-1]:.4f} | Val Acc: {rf_history['val_acc'][-1]:.4f}")

# Final RF Metrics
rf_preds = rf_model.predict(X_test)
rf_acc = accuracy_score(y_test, rf_preds)
rf_f1 = f1_score(y_test, rf_preds, average='macro')

joblib.dump(rf_model, 'urdu_rf_model.joblib')
print(f"\nFinal Scores -> CNN: Acc={cnn_acc:.4f}, F1={cnn_f1:.4f} | RF: Acc={rf_acc:.4f}, F1={rf_f1:.4f}")

# ==========================================
# Phase 4: GENERATING THE PDF GRAPHS
# ==========================================
print("\nGenerating Graphs...")

def plot_confusion_matrix(y_true, y_pred, title, filename):
    cm = confusion_matrix(y_true, y_pred, labels=range(num_classes))
    plt.figure(figsize=(14, 12))
    # 'annot=True' adds the numbers, 'fmt='d'' ensures they are whole integers
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=class_names, yticklabels=class_names)
    plt.title(f'Confusion Matrix ({title})')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.xticks(rotation=90)
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

# 1. CNN Curves (Acc & Loss)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 10))
ax1.plot(cnn_history['train_acc'], label='train', marker='o')
ax1.plot(cnn_history['val_acc'], label='val', marker='o')
ax1.set_title('CNN Accuracy over Epochs')
ax1.set_xlabel('Epoch')
ax1.set_ylabel('Accuracy')
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.legend()

ax2.plot(cnn_history['train_loss'], label='train', marker='o')
ax2.plot(cnn_history['val_loss'], label='val', marker='o')
ax2.set_title('CNN Loss over Epochs')
ax2.set_xlabel('Epoch')
ax2.set_ylabel('Loss')
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.legend()
plt.tight_layout()
plt.savefig('cnn_training_curves.png')
plt.close()

# 2. Random Forest Training Curve
plt.figure(figsize=(8, 5))
plt.plot(rf_history['n_trees'], rf_history['train_acc'], label='train', marker='s', color='#2ca02c')
plt.plot(rf_history['n_trees'], rf_history['val_acc'], label='val', marker='s', color='#d62728')
plt.title('Random Forest Accuracy vs. Number of Trees')
plt.xlabel('Number of Estimators (Trees)')
plt.ylabel('Accuracy')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('rf_training_curve.png')
plt.close()

# 3. CNN Matrix
plot_confusion_matrix(cnn_true, cnn_preds, "CNN", 'cnn_confusion_matrix.png')

# 4. Random Forest Matrix
plot_confusion_matrix(y_test, rf_preds, "Random Forest", 'rf_confusion_matrix.png')

# 5. Model Comparison Bar Chart
plt.figure(figsize=(8, 6))
labels = ['CNN', 'Random Forest']
accuracy_scores = [cnn_acc, rf_acc]
f1_scores = [cnn_f1, rf_f1]

x = np.arange(len(labels))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 6))
rects1 = ax.bar(x - width/2, accuracy_scores, width, label='Accuracy', color='#1f77b4')
rects2 = ax.bar(x + width/2, f1_scores, width, label='F1 Macro', color='#ff7f0e')

ax.set_ylabel('Score')
ax.set_title('Final Model Performance Comparison')
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylim(0, 1.05)
ax.grid(axis='y', linestyle='--', alpha=0.6)
ax.legend()

# Add value labels on top of bars
for rects in [rects1, rects2]:
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.2f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3), 
                    textcoords="offset points",
                    ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('model_comparison.png')
plt.close()

print("Success! Generated 5 high-quality graphs for your report.")