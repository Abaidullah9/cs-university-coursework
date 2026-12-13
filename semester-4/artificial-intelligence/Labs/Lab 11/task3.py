
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score
import matplotlib.pyplot as plt
from task4 import df
import pandas as pd
# Step 1: Generate Synthetic Dataset


# Step 2: Preprocessing
features = ['Age', 'Contract_Type', 'Tenure', 'Monthly_Charges', 'Total_Charges', 'Tech_Support', 'Internet_Service']
X = df[features]
y = df['Churn']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X[['Age', 'Tenure', 'Monthly_Charges', 'Total_Charges']])

# Replace normalized values into X
X[['Age', 'Tenure', 'Monthly_Charges', 'Total_Charges']] = X_scaled

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 3: KNN Training and Evaluation Function
def evaluate_knn(k):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    y_pred = knn.predict(X_test)
    return {
        'k': k,
        'Accuracy': accuracy_score(y_test, y_pred),
        'Precision': precision_score(y_test, y_pred),
        'Recall': recall_score(y_test, y_pred),
        'F1 Score': f1_score(y_test, y_pred)
    }

# Step 4: Hyperparameter Tuning
results = [evaluate_knn(k) for k in range(1, 21)]
results_df = pd.DataFrame(results)

# Step 5: Plot Accuracy vs K
plt.figure(figsize=(10, 6))
plt.title('KNN Accuracy vs. Number of Neighbors (k)')
plt.xlabel('Number of Neighbors (k)')
plt.ylabel('Accuracy')
plt.grid(True)
plt.show()

# Best performing k
best_result = results_df.loc[results_df['Accuracy'].idxmax()]
print("\nBest KNN Result:")
print(best_result)
