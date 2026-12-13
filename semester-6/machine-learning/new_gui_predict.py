import os
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import torch
import torch.nn as nn
from torchvision import transforms
import joblib
import numpy as np

# --- 1. RECREATE THE CNN ARCHITECTURE ---
class UrduCNN(nn.Module):
    def __init__(self, num_classes):
        super(UrduCNN, self).__init__()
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

# --- 2. LOAD CLASS NAMES AND BOTH MODELS ---
try:
    with open("classes.txt", "r") as f:
        class_names = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    class_names = ["Run training first!"]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load CNN
cnn_model = UrduCNN(len(class_names))
if os.path.exists('urdu_cnn_model.pth'):
    cnn_model.load_state_dict(torch.load('urdu_cnn_model.pth', map_location=device, weights_only=True))
cnn_model.to(device)
cnn_model.eval()

# Load Random Forest
try:
    rf_model = joblib.load('urdu_rf_model.joblib')
except FileNotFoundError:
    rf_model = None

# Transform pipeline matching the training process
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((64, 64)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

# --- 3. GUI DESIGN (TKINTER) ---
class UrduApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Urdu Character Recognizer: CNN vs Random Forest")
        self.root.geometry("450x550")
        
        # Title Label
        self.title_label = tk.Label(root, text="Model Comparison Predictor", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=15)
        
        # Image Display Label
        self.img_label = tk.Label(root, text="No Image Selected", width=30, height=12, bg="lightgray")
        self.img_label.pack(pady=10)
        
        # CNN Prediction Output Label
        self.cnn_label = tk.Label(root, text="CNN Prediction: --", font=("Arial", 14, "bold"), fg="blue")
        self.cnn_label.pack(pady=5)
        
        # Random Forest Prediction Output Label
        self.rf_label = tk.Label(root, text="Random Forest Prediction: --", font=("Arial", 14, "bold"), fg="red")
        self.rf_label.pack(pady=5)
        
        # Upload Button
        self.upload_btn = tk.Button(root, text="Upload Urdu Letter Image", command=self.upload_and_predict, font=("Arial", 11), bg="green", fg="white", padx=10, pady=5)
        self.upload_btn.pack(pady=20)

    def upload_and_predict(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
        if not file_path:
            return
            
        # Display the uploaded image in the UI
        img = Image.open(file_path)
        img_display = img.resize((200, 200), Image.Resampling.LANCZOS)
        img_tk = ImageTk.PhotoImage(img_display)
        self.img_label.config(image=img_tk, width=200, height=200)
        self.img_label.image = img_tk
        
        # --- PREPROCESS IMAGE ---
        tensor_img = transform(img).unsqueeze(0).to(device)
        
        # --- 1. CNN PREDICTION ---
        with torch.no_grad():
            output = cnn_model(tensor_img)
            _, predicted_idx = torch.max(output, 1)
            predicted_class_cnn = class_names[predicted_idx.item()]
            clean_name_cnn = predicted_class_cnn.replace("_augmented", "")
            self.cnn_label.config(text=f"CNN Prediction: {clean_name_cnn}")
            
        # --- 2. RANDOM FOREST PREDICTION ---
        if rf_model is not None:
            # Random Forest expects a 1D flat array (4096 elements), not a 2D image grid!
            flattened_img = tensor_img.view(1, -1).cpu().numpy()
            rf_pred_idx = rf_model.predict(flattened_img)[0]
            predicted_class_rf = class_names[rf_pred_idx]
            clean_name_rf = predicted_class_rf.replace("_augmented", "")
            self.rf_label.config(text=f"Random Forest Prediction: {clean_name_rf}")
        else:
            self.rf_label.config(text="Random Forest model file missing!")

# Run Application
if __name__ == "__main__":
    root = tk.Tk()
    app = UrduApp(root)
    root.mainloop()