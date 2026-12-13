import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans
from sklearn.naive_bayes import GaussianNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.decomposition import PCA
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, silhouette_score

# =============================================================================
# 1. DATA LOADING & PREPROCESSING
# =============================================================================
# Load the dataset (Ensure the CSV is in the same folder)
file_path = 'global_air_quality_data_10000.csv'
df = pd.read_csv(file_path)

# a. Handle missing values using interpolation
df = df.interpolate(method='linear', limit_direction='both')

# b. Detect and handle outliers using IQR
def handle_outliers(data, columns):
    for col in columns:
        Q1 = data[col].quantile(0.25)
        Q3 = data[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        data[col] = np.clip(data[col], lower_bound, upper_bound)
    return data

num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind Speed']
df = handle_outliers(df, num_cols)

# c. Encode AQI (Target Variable Creation)
def categorize_aqi(pm25):
    if pm25 <= 35: return 'Good'
    elif pm25 <= 75: return 'Moderate'
    elif pm25 <= 115: return 'Unhealthy'
    else: return 'Hazardous'

df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)

# Label Encoding for targets and locations
le_target = LabelEncoder()
df['AQI_Encoded'] = le_target.fit_transform(df['AQI_Category'])
df['City_Encoded'] = LabelEncoder().fit_transform(df['City'])
df['Country_Encoded'] = LabelEncoder().fit_transform(df['Country'])

# d. Scale numerical features (Standardization)
scaler = StandardScaler()
X_features = df[num_cols + ['City_Encoded', 'Country_Encoded']]
X_scaled = scaler.fit_transform(X_features)
y = df['AQI_Encoded']

# e. Split the dataset (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# =============================================================================
# 2. EXPLORATORY DATA ANALYSIS (EDA)
# =============================================================================
# Univariate Analysis: PM2.5 Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df['PM2.5'], kde=True, color='blue')
plt.title('Univariate Analysis: PM2.5 Distribution')
plt.savefig('eda_pm25_distribution.png')
plt.show()

# Bivariate Analysis: Temperature vs PM2.5
plt.figure(figsize=(8, 5))
sns.scatterplot(x='Temperature', y='PM2.5', hue='AQI_Category', data=df, palette='viridis')
plt.title('Bivariate Analysis: Temperature vs PM2.5')
plt.savefig('eda_temp_vs_pm25.png')
plt.show()

# Correlation Analysis
plt.figure(figsize=(12, 10))
sns.heatmap(df[num_cols].corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Analysis of Pollutants')
plt.savefig('eda_correlation_heatmap.png')
plt.show()

# Comparative Analysis: Top 10 Countries by Avg PM10
plt.figure(figsize=(10, 6))
df.groupby('Country')['PM10'].mean().sort_values(ascending=False).head(10).plot(kind='bar', color='teal')
plt.title('Comparative Analysis: Top 10 Countries by Avg PM10')
plt.ylabel('Concentration (µg/m3)')
plt.savefig('eda_country_comparison.png')
plt.show()

# Identify Cycles (Monthly Trends)
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
plt.figure(figsize=(10, 5))
df.groupby('Month')['PM2.5'].mean().plot(marker='o', color='red')
plt.title('Cycle Identification: Monthly PM2.5 Trends')
plt.xlabel('Month')
plt.ylabel('Avg PM2.5')
plt.grid(True)
plt.savefig('eda_monthly_cycles.png')
plt.show()

# =============================================================================
# 3. MODEL BUILDING & EVALUATION
# =============================================================================
# List of models for classification
supervised_models = {
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "Naive Bayes": GaussianNB(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000)
}

accuracies = {}

# Train, Predict, and Visualize Supervised Models
for name, model in supervised_models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    accuracies[name] = acc
    
    # Generate Confusion Matrix for each model
    plt.figure(figsize=(6, 5))
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Greens', 
                xticklabels=le_target.classes_, yticklabels=le_target.classes_)
    plt.title(f'Confusion Matrix: {name}')
    plt.savefig(f'model_cm_{name.lower().replace(" ", "_")}.png')
    plt.show()

# 5th Model: Unsupervised K-Means Clustering
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_clusters = kmeans.fit_predict(X_scaled)

# K-Means Visualization using PCA (Dimensionality Reduction)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
plt.figure(figsize=(8, 6))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans_clusters, cmap='plasma', alpha=0.6)
plt.title('K-Means Clustering Visualization (2D PCA)')
plt.colorbar(label='Cluster ID')
plt.savefig('model_kmeans_clusters.png')
plt.show()

# Final Accuracy Comparison Plot
plt.figure(figsize=(10, 6))
plt.bar(accuracies.keys(), accuracies.values(), color=['skyblue', 'salmon', 'lightgreen', 'gold'])
plt.title('Supervised Model Accuracies Comparison')
plt.ylabel('Accuracy')
plt.ylim(0, 1.1)
for i, v in enumerate(accuracies.values()):
    plt.text(i, v + 0.01, f"{v:.2f}", ha='center', fontweight='bold')
plt.savefig('model_accuracy_comparison.png')
plt.show()

# Summary Printout for technical report
print("--- Model Performance Summary ---")
for name, acc in accuracies.items():
    print(f"{name} Accuracy: {acc:.4f}")
print(f"K-Means Silhouette Score: {silhouette_score(X_scaled, kmeans_clusters):.4f}")