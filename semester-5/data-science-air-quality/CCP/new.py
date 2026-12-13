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
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, silhouette_score

# ==========================================
# 1. Data Preprocessing & Cleaning
# ==========================================
# Load the dataset
df = pd.read_csv('global_air_quality_data_10000.csv')

# Handle Missing Values (Interpolation)
df = df.interpolate()

# Handle Outliers using IQR method
def handle_outliers_iqr(df, columns):
    for col in columns:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR
        df[col] = np.clip(df[col], lower_limit, upper_limit)
    return df

num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind Speed']
df = handle_outliers_iqr(df, num_cols)

# Target Variable: Encode AQI into Categories
def categorize_aqi(pm25):
    if pm25 <= 35: return 'Good'
    elif pm25 <= 75: return 'Moderate'
    elif pm25 <= 115: return 'Unhealthy'
    else: return 'Hazardous'

df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)

# Encode target for classification
le_target = LabelEncoder()
df['AQI_Encoded'] = le_target.fit_transform(df['AQI_Category'])

# Scaling Numerical Features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[num_cols])

# ==========================================
# 2. Exploratory Data Analysis (EDA)
# ==========================================
# Univariate Analysis (Distribution)
sns.histplot(df['PM2.5'], color='skyblue', kde=True)
plt.title('PM2.5 Distribution')
plt.savefig('eda_univariate.png')
plt.close()

# Bivariate Analysis (Relationship)
sns.boxplot(x='AQI_Category', y='Temperature', data=df)
plt.title('Temperature vs AQI Category')
plt.savefig('eda_bivariate.png')
plt.close()

# Correlation Analysis
plt.figure(figsize=(10, 8))
sns.heatmap(df[num_cols].corr(), annot=True, cmap='RdYlGn')
plt.title('Feature Correlation Matrix')
plt.savefig('eda_correlation.png')
plt.close()

# ==========================================
# 3. Model Building & Prediction
# ==========================================
# Prepare features and labels for supervised models
y = df['AQI_Encoded']
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# List of Classifiers
models = {
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "Naive Bayes": GaussianNB(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000)
}

print("Classification Results:")
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"{name} Accuracy: {accuracy_score(y_test, y_pred):.4f}")

# Unsupervised Model: K-Means Clustering
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_labels = kmeans.fit_predict(X_scaled)
print(f"K-Means Silhouette Score: {silhouette_score(X_scaled, kmeans_labels):.4f}")

# ==========================================
# 4. Model Interpretation
# ==========================================
# Best Model Confusion Matrix
plt.figure(figsize=(6, 5))
best_y_pred = models["Random Forest"].predict(X_test)
sns.heatmap(confusion_matrix(y_test, best_y_pred), annot=True, fmt='d', cmap='Blues', 
            xticklabels=le_target.classes_, yticklabels=le_target.classes_)
plt.title('Confusion Matrix: Random Forest')
plt.savefig('best_model_cm.png')
plt.show()