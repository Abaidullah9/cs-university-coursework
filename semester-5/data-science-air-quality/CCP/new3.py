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
from sklearn.svm import SVC
from sklearn.decomposition import PCA
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix, silhouette_score
from scipy import stats
import warnings
import os
warnings.filterwarnings('ignore')

# =============================================================================
# CREATE OUTPUT FOLDER ON PC
# =============================================================================
# Define the main output folder on your PC
output_folder = "PC_Plots"
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print(f"Created output folder: {os.path.abspath(output_folder)}")

# Create subfolders for organized storage
subfolders = ['EDA_Plots', 'Model_Plots', 'Confusion_Matrices', 'Results']
for subfolder in subfolders:
    folder_path = os.path.join(output_folder, subfolder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

print(f"All plots will be saved to: {os.path.abspath(output_folder)}")

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# =============================================================================
# 1. DATA LOADING & PREPROCESSING
# =============================================================================
print("=" * 60)
print("1. DATA PREPROCESSING & CLEANING")
print("=" * 60)

# Load the dataset
file_path = 'global_air_quality_data_10000.csv'
df = pd.read_csv(file_path)
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Initial columns: {list(df.columns)}")

# a. Handle missing values using interpolation
print("\na. Handling missing values...")
missing_before = df.isnull().sum().sum()
df = df.interpolate(method='linear', limit_direction='both')
missing_after = df.isnull().sum().sum()
print(f"Missing values before: {missing_before}")
print(f"Missing values after: {missing_after}")

# b. Detect and handle outliers using IQR
print("\nb. Handling outliers using IQR method...")
def handle_outliers(data, columns):
    for col in columns:
        Q1 = data[col].quantile(0.25)
        Q3 = data[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = ((data[col] < lower_bound) | (data[col] > upper_bound)).sum()
        print(f"  {col}: {outliers} outliers detected")
        data[col] = np.clip(data[col], lower_bound, upper_bound)
    return data

num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind Speed']
df = handle_outliers(df, num_cols)

# c. Encode AQI (Target Variable Creation)
print("\nc. Encoding AQI into categories...")
def categorize_aqi(pm25):
    if pm25 <= 35: 
        return 'Good'
    elif pm25 <= 75: 
        return 'Moderate'
    elif pm25 <= 115: 
        return 'Unhealthy'
    else: 
        return 'Hazardous'

df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)
le_target = LabelEncoder()
df['AQI_Encoded'] = le_target.fit_transform(df['AQI_Category'])

# Encode categorical features
df['City_Encoded'] = LabelEncoder().fit_transform(df['City'])
df['Country_Encoded'] = LabelEncoder().fit_transform(df['Country'])

# Display AQI distribution
print("AQI Category Distribution:")
print(df['AQI_Category'].value_counts())
print(f"\nEncoding: {dict(zip(le_target.classes_, le_target.transform(le_target.classes_)))}")

# d. Scale numerical features
print("\nd. Scaling numerical features using Standardization...")
scaler = StandardScaler()
X_features = df[num_cols + ['City_Encoded', 'Country_Encoded']]
X_scaled = scaler.fit_transform(X_features)
y = df['AQI_Encoded']

# e. Split the dataset
print("\ne. Splitting dataset into 80% training and 20% testing...")
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)
print(f"Training set: {X_train.shape[0]} samples")
print(f"Testing set: {X_test.shape[0]} samples")

# =============================================================================
# 2. EXPLORATORY DATA ANALYSIS (EDA)
# =============================================================================
print("\n" + "=" * 60)
print("2. EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 60)
print(f"Saving EDA plots to: {os.path.join(output_folder, 'EDA_Plots')}")

# a. Univariate Analysis
print("\na. Univariate Analysis")
fig, axes = plt.subplots(3, 3, figsize=(15, 12))
axes = axes.ravel()

for idx, col in enumerate(num_cols[:9]):
    sns.histplot(df[col], kde=True, ax=axes[idx], color='steelblue', bins=30)
    axes[idx].set_title(f'Distribution of {col}')
    axes[idx].set_xlabel(col)
    axes[idx].set_ylabel('Frequency')

plt.suptitle('Univariate Analysis: Distribution of Numerical Features', fontsize=16, y=1.02)
plt.tight_layout()
plot_path = os.path.join(output_folder, 'EDA_Plots', 'univariate_analysis_all.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# PM2.5 specific distribution
plt.figure(figsize=(10, 6))
sns.histplot(df['PM2.5'], kde=True, color='blue', bins=40)
plt.title('Univariate Analysis: PM2.5 Distribution', fontsize=14)
plt.xlabel('PM2.5 Concentration (µg/m³)')
plt.ylabel('Frequency')
plt.grid(True, alpha=0.3)
plot_path = os.path.join(output_folder, 'EDA_Plots', 'univariate_pm25.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# b. Bivariate Analysis
print("\nb. Bivariate Analysis")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Temperature vs PM2.5
scatter1 = axes[0, 0].scatter(df['Temperature'], df['PM2.5'], c=df['AQI_Encoded'], 
                              cmap='viridis', alpha=0.6, s=20)
axes[0, 0].set_xlabel('Temperature (°C)')
axes[0, 0].set_ylabel('PM2.5 (µg/m³)')
axes[0, 0].set_title('Temperature vs PM2.5')
plt.colorbar(scatter1, ax=axes[0, 0], label='AQI Level')

# Humidity vs PM2.5
scatter2 = axes[0, 1].scatter(df['Humidity'], df['PM2.5'], c=df['AQI_Encoded'], 
                              cmap='plasma', alpha=0.6, s=20)
axes[0, 1].set_xlabel('Humidity (%)')
axes[0, 1].set_ylabel('PM2.5 (µg/m³)')
axes[0, 1].set_title('Humidity vs PM2.5')
plt.colorbar(scatter2, ax=axes[0, 1], label='AQI Level')

# Wind Speed vs PM2.5
scatter3 = axes[1, 0].scatter(df['Wind Speed'], df['PM2.5'], c=df['AQI_Encoded'], 
                              cmap='coolwarm', alpha=0.6, s=20)
axes[1, 0].set_xlabel('Wind Speed (m/s)')
axes[1, 0].set_ylabel('PM2.5 (µg/m³)')
axes[1, 0].set_title('Wind Speed vs PM2.5')
plt.colorbar(scatter3, ax=axes[1, 0], label='AQI Level')

# PM10 vs PM2.5
scatter4 = axes[1, 1].scatter(df['PM10'], df['PM2.5'], c=df['AQI_Encoded'], 
                              cmap='RdYlBu_r', alpha=0.6, s=20)
axes[1, 1].set_xlabel('PM10 (µg/m³)')
axes[1, 1].set_ylabel('PM2.5 (µg/m³)')
axes[1, 1].set_title('PM10 vs PM2.5')
plt.colorbar(scatter4, ax=axes[1, 1], label='AQI Level')

plt.suptitle('Bivariate Analysis: Relationships with PM2.5', fontsize=16, y=1.02)
plt.tight_layout()
plot_path = os.path.join(output_folder, 'EDA_Plots', 'bivariate_analysis.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# c. Correlation Analysis
print("\nc. Correlation Analysis")
plt.figure(figsize=(12, 8))
correlation_matrix = df[num_cols].corr()
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', 
            fmt=".2f", center=0, square=True, linewidths=0.5)
plt.title('Correlation Analysis of Pollutants and Weather Features', fontsize=14)
plot_path = os.path.join(output_folder, 'EDA_Plots', 'correlation_heatmap.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# d. Comparative Analysis
print("\nd. Comparative Analysis")

# Top 10 countries with highest average AQI
country_avg_aqi = df.groupby('Country')['PM2.5'].mean().sort_values(ascending=False)
top_countries = country_avg_aqi.head(10)

plt.figure(figsize=(12, 6))
bars = plt.barh(top_countries.index[::-1], top_countries.values[::-1], color='coral')
plt.xlabel('Average PM2.5 Concentration (µg/m³)')
plt.title('Top 10 Countries with Highest Average PM2.5 (Highest AQI)', fontsize=14)
plt.grid(True, alpha=0.3)

# Add value labels
for bar in bars:
    width = bar.get_width()
    plt.text(width + 1, bar.get_y() + bar.get_height()/2, 
             f'{width:.1f}', ha='left', va='center')

plot_path = os.path.join(output_folder, 'EDA_Plots', 'top_countries_highest_aqi.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

print(f"\nCountry with highest average AQI (PM2.5): {top_countries.index[0]} ({top_countries.values[0]:.2f} µg/m³)")

# Bottom 10 countries with lowest average AQI
bottom_countries = country_avg_aqi.tail(10)

plt.figure(figsize=(12, 6))
bars = plt.barh(bottom_countries.index[::-1], bottom_countries.values[::-1], color='lightgreen')
plt.xlabel('Average PM2.5 Concentration (µg/m³)')
plt.title('Top 10 Countries with Lowest Average PM2.5 (Lowest AQI)', fontsize=14)
plt.grid(True, alpha=0.3)

# Add value labels
for bar in bars:
    width = bar.get_width()
    plt.text(width + 0.5, bar.get_y() + bar.get_height()/2, 
             f'{width:.1f}', ha='left', va='center')

plot_path = os.path.join(output_folder, 'EDA_Plots', 'top_countries_lowest_aqi.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# e. Identify cycles (Temporal Analysis)
print("\ne. Identifying Cycles (Temporal Analysis)")

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
df['DayOfWeek'] = df['Date'].dt.dayofweek
df['Hour'] = df['Date'].dt.hour

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Monthly trends
monthly_avg = df.groupby('Month')['PM2.5'].mean()
axes[0, 0].plot(monthly_avg.index, monthly_avg.values, marker='o', color='red', linewidth=2)
axes[0, 0].set_title('Monthly PM2.5 Trends', fontsize=12)
axes[0, 0].set_xlabel('Month')
axes[0, 0].set_ylabel('Average PM2.5 (µg/m³)')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].set_xticks(range(1, 13))
axes[0, 0].fill_between(monthly_avg.index, monthly_avg.values, alpha=0.3, color='red')

# Daily trends (if hourly data exists)
if 'Hour' in df.columns and df['Hour'].nunique() > 1:
    hourly_avg = df.groupby('Hour')['PM2.5'].mean()
    axes[0, 1].plot(hourly_avg.index, hourly_avg.values, marker='s', color='blue', linewidth=2)
    axes[0, 1].set_title('Diurnal PM2.5 Trends', fontsize=12)
    axes[0, 1].set_xlabel('Hour of Day')
    axes[0, 1].set_ylabel('Average PM2.5 (µg/m³)')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].set_xticks(range(0, 24, 3))
    axes[0, 1].fill_between(hourly_avg.index, hourly_avg.values, alpha=0.3, color='blue')

# Weekly trends
daily_avg = df.groupby('DayOfWeek')['PM2.5'].mean()
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
axes[1, 0].bar(days, daily_avg.values, color='purple', alpha=0.7)
axes[1, 0].set_title('Weekly PM2.5 Trends', fontsize=12)
axes[1, 0].set_xlabel('Day of Week')
axes[1, 0].set_ylabel('Average PM2.5 (µg/m³)')
axes[1, 0].grid(True, alpha=0.3)

# Seasonal analysis
seasons = {12: 'Winter', 1: 'Winter', 2: 'Winter',
           3: 'Spring', 4: 'Spring', 5: 'Spring',
           6: 'Summer', 7: 'Summer', 8: 'Summer',
           9: 'Fall', 10: 'Fall', 11: 'Fall'}
df['Season'] = df['Month'].map(seasons)
seasonal_avg = df.groupby('Season')['PM2.5'].mean()
season_order = ['Winter', 'Spring', 'Summer', 'Fall']
seasonal_avg = seasonal_avg.reindex(season_order)
axes[1, 1].bar(seasonal_avg.index, seasonal_avg.values, color='orange', alpha=0.7)
axes[1, 1].set_title('Seasonal PM2.5 Trends', fontsize=12)
axes[1, 1].set_xlabel('Season')
axes[1, 1].set_ylabel('Average PM2.5 (µg/m³)')
axes[1, 1].grid(True, alpha=0.3)

plt.suptitle('Cycle Identification: Temporal Analysis of PM2.5', fontsize=16, y=1.02)
plt.tight_layout()
plot_path = os.path.join(output_folder, 'EDA_Plots', 'temporal_analysis_cycles.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# =============================================================================
# 3. MODEL BUILDING & PREDICTION
# =============================================================================
print("\n" + "=" * 60)
print("3. MODEL BUILDING & PREDICTION")
print("=" * 60)
print(f"Saving model plots to: {os.path.join(output_folder, 'Model_Plots')}")
print(f"Saving confusion matrices to: {os.path.join(output_folder, 'Confusion_Matrices')}")

# Define 5 machine learning algorithms
print("\nTraining 5 Machine Learning Algorithms...")

models = {
    "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=5),
    "Naive Bayes": GaussianNB(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42, C=1.0),
    "Support Vector Machine": SVC(kernel='rbf', random_state=42, probability=True)
}

accuracies = {}
classification_reports = {}
confusion_matrices = {}

# Train and evaluate each model
for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    acc = accuracy_score(y_test, y_pred)
    accuracies[name] = acc
    classification_reports[name] = classification_report(y_test, y_pred, 
                                                         target_names=le_target.classes_, 
                                                         output_dict=True)
    confusion_matrices[name] = confusion_matrix(y_test, y_pred)
    
    print(f"  Accuracy: {acc:.4f}")

# 6th Model: Unsupervised K-Means Clustering
print("\nTraining K-Means Clustering (Unsupervised)...")
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_clusters = kmeans.fit_predict(X_scaled)
silhouette_avg = silhouette_score(X_scaled, kmeans_clusters)
print(f"  Silhouette Score: {silhouette_avg:.4f}")

# Create confusion matrix plots for all supervised models
print("\nGenerating Confusion Matrix Plots...")
for name, cm in confusion_matrices.items():
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=le_target.classes_, 
                yticklabels=le_target.classes_,
                cbar_kws={'label': 'Count'})
    plt.title(f'Confusion Matrix: {name}\nAccuracy: {accuracies[name]:.4f}', fontsize=14)
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.tight_layout()
    
    # Save confusion matrix
    filename = name.lower().replace(' ', '_').replace('-', '_')
    plot_path = os.path.join(output_folder, 'Confusion_Matrices', f'confusion_matrix_{filename}.png')
    plt.savefig(plot_path, dpi=300, bbox_inches='tight')
    print(f"  ✓ Saved: {plot_path}")
    plt.show()

# Visualize K-Means Clustering using PCA
print("\nVisualizing K-Means Clustering...")
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

plt.figure(figsize=(10, 8))
scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans_clusters, 
                      cmap='tab20c', s=30, alpha=0.6, edgecolors='k', linewidth=0.5)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], 
           marker='*', s=300, c='red', label='Cluster Centers', edgecolors='k')
plt.title(f'K-Means Clustering Visualization (2D PCA)\nSilhouette Score: {silhouette_avg:.4f}', fontsize=14)
plt.xlabel(f'Principal Component 1 ({pca.explained_variance_ratio_[0]:.2%} variance)')
plt.ylabel(f'Principal Component 2 ({pca.explained_variance_ratio_[1]:.2%} variance)')
plt.colorbar(scatter, label='Cluster ID')
plt.legend()
plt.grid(True, alpha=0.3)
plot_path = os.path.join(output_folder, 'Model_Plots', 'kmeans_clustering.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# Model Accuracy Comparison
print("\nGenerating Model Comparison Plot...")
plt.figure(figsize=(12, 6))
models_sorted = dict(sorted(accuracies.items(), key=lambda x: x[1], reverse=True))
colors = plt.cm.Set3(np.linspace(0, 1, len(models_sorted)))
bars = plt.bar(models_sorted.keys(), models_sorted.values(), color=colors, edgecolor='black')

plt.title('Supervised Model Accuracies Comparison', fontsize=16)
plt.xlabel('Model')
plt.ylabel('Accuracy')
plt.ylim(0, 1.1)
plt.grid(True, alpha=0.3, axis='y')

# Add value labels on bars
for bar, (name, acc) in zip(bars, models_sorted.items()):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.01,
             f'{acc:.4f}', ha='center', va='bottom', fontweight='bold')

# Add K-Means silhouette score as horizontal line
plt.axhline(y=silhouette_avg, color='red', linestyle='--', linewidth=2, 
            label=f'K-Means Silhouette Score: {silhouette_avg:.4f}')
plt.legend(loc='upper right')

plt.tight_layout()
plot_path = os.path.join(output_folder, 'Model_Plots', 'model_accuracy_comparison.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# =============================================================================
# 4. MODEL INTERPRETATION AND RECOMMENDATIONS
# =============================================================================
print("\n" + "=" * 60)
print("4. MODEL INTERPRETATION AND RECOMMENDATIONS")
print("=" * 60)

# Feature importance from Random Forest
print("\nFeature Importance Analysis (Random Forest):")
rf_model = models["Random Forest"]
feature_names = num_cols + ['City_Encoded', 'Country_Encoded']
importances = rf_model.feature_importances_
indices = np.argsort(importances)[::-1]

plt.figure(figsize=(12, 6))
bars = plt.bar(range(len(importances)), importances[indices], align='center', color='lightcoral')
plt.xticks(range(len(importances)), [feature_names[i] for i in indices], rotation=45, ha='right')
plt.title('Feature Importance from Random Forest', fontsize=14)
plt.xlabel('Features')
plt.ylabel('Importance Score')
plt.grid(True, alpha=0.3, axis='y')

# Add value labels
for bar, imp in zip(bars, importances[indices]):
    plt.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.001,
             f'{imp:.3f}', ha='center', va='bottom', fontsize=9)

plt.tight_layout()
plot_path = os.path.join(output_folder, 'Model_Plots', 'feature_importance.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# Print top features
print("\nTop 5 Most Important Features for AQI Prediction:")
for i in range(min(5, len(indices))):
    print(f"  {i+1}. {feature_names[indices[i]]}: {importances[indices[i]]:.4f}")

# Health impact analysis based on AQI categories
print("\n" + "-" * 60)
print("HEALTH IMPACT ANALYSIS BASED ON AQI CATEGORIES:")
print("-" * 60)

aqi_health_impacts = {
    'Good': {
        'PM2.5_range': '0-35 µg/m³',
        'health_impact': 'Air quality is satisfactory, and air pollution poses little or no risk.',
        'recommendation': 'Ideal for outdoor activities.'
    },
    'Moderate': {
        'PM2.5_range': '36-75 µg/m³',
        'health_impact': 'Air quality is acceptable; however, there may be a risk for some people who are unusually sensitive to air pollution.',
        'recommendation': 'Unusually sensitive individuals should consider reducing prolonged or heavy exertion.'
    },
    'Unhealthy': {
        'PM2.5_range': '76-115 µg/m³',
        'health_impact': 'Members of sensitive groups may experience health effects. The general public is less likely to be affected.',
        'recommendation': 'Sensitive groups should avoid prolonged outdoor exertion.'
    },
    'Hazardous': {
        'PM2.5_range': '>115 µg/m³',
        'health_impact': 'Health warning of emergency conditions. The entire population is more likely to be affected.',
        'recommendation': 'Everyone should avoid all physical activity outdoors.'
    }
}

for category, info in aqi_health_impacts.items():
    count = (df['AQI_Category'] == category).sum()
    percentage = (count / len(df)) * 100
    print(f"\n{category} ({info['PM2.5_range']}):")
    print(f"  Frequency: {count} samples ({percentage:.1f}%)")
    print(f"  Health Impact: {info['health_impact']}")
    print(f"  Recommendation: {info['recommendation']}")

# AQI Distribution Pie Chart
plt.figure(figsize=(10, 8))
aqi_counts = df['AQI_Category'].value_counts()
colors = ['#4CAF50', '#FFC107', '#FF9800', '#F44336']  # Green, Yellow, Orange, Red
explode = (0.05, 0.05, 0.05, 0.05)
plt.pie(aqi_counts.values, labels=aqi_counts.index, autopct='%1.1f%%', 
        colors=colors, explode=explode, startangle=90, shadow=True)
plt.title('AQI Category Distribution', fontsize=16)
plot_path = os.path.join(output_folder, 'Model_Plots', 'aqi_distribution_pie.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"  ✓ Saved: {plot_path}")
plt.show()

# Environmental Recommendations
print("\n" + "-" * 60)
print("ENVIRONMENTAL IMPROVEMENT STRATEGIES:")
print("-" * 60)

strategies = [
    ("Industrial Emission Control", 
     "Implement stricter emissions standards for industries, promote cleaner technologies, and enforce regular monitoring."),
    
    ("Transportation Management", 
     "Promote public transportation, implement vehicle emission testing, encourage electric vehicles, and create low-emission zones."),
    
    ("Urban Green Spaces", 
     "Increase urban forestry, create green belts, and maintain parks to naturally filter air pollutants."),
    
    ("Renewable Energy Promotion", 
     "Subsidize solar and wind energy, phase out coal power plants, and promote energy-efficient buildings."),
    
    ("Public Awareness & Monitoring", 
     "Implement real-time air quality monitoring systems, public alerts, and educational campaigns."),
    
    ("Agricultural Practices", 
     "Regulate agricultural burning, promote sustainable farming, and manage fertilizer use to reduce ammonia emissions."),
    
    ("Construction Regulation", 
     "Enforce dust control measures at construction sites and mandate covering of construction materials.")
]

for i, (strategy, description) in enumerate(strategies, 1):
    print(f"\n{i}. {strategy}:")
    print(f"   {description}")

# Final Technical Summary
print("\n" + "=" * 60)
print("TECHNICAL REPORT SUMMARY")
print("=" * 60)

print(f"\n1. DATA OVERVIEW:")
print(f"   - Total samples: {len(df)}")
print(f"   - Features processed: {len(feature_names)}")
print(f"   - AQI Distribution: {dict(df['AQI_Category'].value_counts())}")

print(f"\n2. MODEL PERFORMANCE SUMMARY:")
print(f"   - Best performing model: {max(accuracies, key=accuracies.get)} ({max(accuracies.values()):.4f})")
print(f"   - K-Means Silhouette Score: {silhouette_avg:.4f}")

print(f"\n3. KEY FINDINGS:")
print(f"   - Top pollutant correlation: PM2.5 and PM10 (r={correlation_matrix.loc['PM2.5', 'PM10']:.2f})")
print(f"   - Country with highest AQI: {top_countries.index[0]}")
print(f"   - Most influential feature: {feature_names[indices[0]]}")

print(f"\n4. RECOMMENDATIONS:")
print(f"   - Immediate focus: {top_countries.index[0]} needs urgent air quality intervention")
print(f"   - Primary target: Reduce emissions from {feature_names[indices[0]].split('_')[0] if '_' in feature_names[indices[0]] else feature_names[indices[0]]}")
print(f"   - Seasonal strategy: Increase monitoring during {seasonal_avg.idxmax()} season")

print(f"\n5. MODEL DEPLOYMENT:")
print(f"   - Recommended model for prediction: {max(accuracies, key=accuracies.get)}")
print(f"   - Expected accuracy: {max(accuracies.values()):.2%}")
print(f"   - Critical features to monitor: {', '.join([feature_names[i] for i in indices[:3]])}")

# Save all results to CSV in the Results folder
results_df = pd.DataFrame({
    'Model': list(accuracies.keys()) + ['K-Means'],
    'Score': list(accuracies.values()) + [silhouette_avg],
    'Score_Type': ['Accuracy']*5 + ['Silhouette_Score']
})

results_path = os.path.join(output_folder, 'Results', 'model_results_summary.csv')
results_df.to_csv(results_path, index=False)
print(f"\n✓ Results saved to: {results_path}")

# Save detailed classification reports
for model_name, report in classification_reports.items():
    report_df = pd.DataFrame(report).transpose()
    report_path = os.path.join(output_folder, 'Results', f'classification_report_{model_name.lower().replace(" ", "_")}.csv')
    report_df.to_csv(report_path)
    print(f"✓ Classification report saved: {report_path}")

# Print summary of saved files
print("\n" + "=" * 60)
print("FILE SAVING SUMMARY")
print("=" * 60)
print(f"\nMain output folder: {os.path.abspath(output_folder)}")

# Count files in each subfolder
for root, dirs, files in os.walk(output_folder):
    if files:  # Only show folders with files
        level = root.replace(output_folder, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}├── {os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        file_count = len(files)
        print(f"{subindent}└── Contains {file_count} file{'s' if file_count != 1 else ''}")

print("\n" + "=" * 60)
print("ALL PLOTS SUCCESSFULLY SAVED TO PC!")
print("=" * 60)
print(f"\n📁 Location: {os.path.abspath(output_folder)}")
print("📊 Total plots generated:")
print(f"   - EDA Plots: {len(os.listdir(os.path.join(output_folder, 'EDA_Plots')))} files")
print(f"   - Model Plots: {len(os.listdir(os.path.join(output_folder, 'Model_Plots')))} files")
print(f"   - Confusion Matrices: {len(os.listdir(os.path.join(output_folder, 'Confusion_Matrices')))} files")
print(f"   - Results: {len(os.listdir(os.path.join(output_folder, 'Results')))} files")