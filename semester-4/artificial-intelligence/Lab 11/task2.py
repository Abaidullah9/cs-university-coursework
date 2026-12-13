import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import cross_val_score
from task1 import data  

# Step 2: Preprocess the data
# Separate features and target
X = data[['Area', 'Bedrooms', 'Location']]
y = data['Price_Category']

# Convert location to categorical (though it's already 0/1, this ensures proper handling)
X['Location'] = X['Location'].astype('category')

# Normalize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Step 3: Train the KNN model with optimal k
# First, let's find the optimal k using cross-validation
k_values = list(range(1, 30))
cv_scores = []

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    scores = cross_val_score(knn, X_train, y_train, cv=5, scoring='accuracy')
    cv_scores.append(scores.mean())

# Find optimal k with highest cross-validation accuracy
optimal_k = k_values[np.argmax(cv_scores)]
print(f"Optimal k value: {optimal_k}")

# Train final model with optimal k
final_knn = KNeighborsClassifier(n_neighbors=optimal_k)
final_knn.fit(X_train, y_train)

# Step 4: Evaluate the model
y_pred = final_knn.predict(X_test)

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Accuracy score
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy:.2f}")

# Step 5: Visualize the results
# Plot k values vs accuracy
plt.figure(figsize=(12, 6))
plt.plot(k_values, cv_scores, marker='o', linestyle='dashed')
plt.xlabel('Number of Neighbors (k)')
plt.ylabel('Cross-Validated Accuracy')
plt.title('KNN Performance for Different k Values')
plt.axvline(x=optimal_k, color='red', linestyle='--', label=f'Optimal k = {optimal_k}')
plt.legend()
plt.grid()
plt.show()

# Feature importance analysis (permutation importance)
from sklearn.inspection import permutation_importance

result = permutation_importance(final_knn, X_test, y_test, n_repeats=10, random_state=42)
sorted_idx = result.importances_mean.argsort()

plt.figure(figsize=(10, 5))
plt.boxplot(result.importances[sorted_idx].T, vert=False, labels=X.columns[sorted_idx])
plt.title("Permutation Importance (test set)")
plt.tight_layout()
plt.show()

# Additional visualization - Decision boundary for two main features
# Since we can't visualize 3D easily, we'll pick two most important features
from matplotlib.colors import ListedColormap

# Get the two most important features (based on permutation importance)
top_features = np.argsort(-result.importances_mean)[:2]
feature_names = X.columns[top_features]

# Create a grid of values
x_min, x_max = X_scaled[:, top_features[0]].min() - 1, X_scaled[:, top_features[0]].max() + 1
y_min, y_max = X_scaled[:, top_features[1]].min() - 1, X_scaled[:, top_features[1]].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.1),
                     np.arange(y_min, y_max, 0.1))

# Predict for each point in the grid
Z = final_knn.predict(np.c_[xx.ravel(), yy.ravel(), np.zeros(xx.ravel().shape)])
Z = np.where(Z == 'Low', 0, np.where(Z == 'Medium', 1, 2))
Z = Z.reshape(xx.shape)

# Plot
plt.figure(figsize=(10, 8))
cmap = ListedColormap(['#FFAAAA', '#AAFFAA', '#AAAAFF'])
plt.contourf(xx, yy, Z, alpha=0.4, cmap=cmap)
scatter = plt.scatter(X_scaled[:, top_features[0]], X_scaled[:, top_features[1]], 
                     c=np.where(y == 'Low', 0, np.where(y == 'Medium', 1, 2)), 
                     cmap=cmap, edgecolor='k', s=20)
plt.xlabel(feature_names[0])
plt.ylabel(feature_names[1])
plt.title("Decision Boundary of KNN (Top 2 Features)")
plt.colorbar(scatter, ticks=[0, 1, 2], label='Price Category')
plt.show()