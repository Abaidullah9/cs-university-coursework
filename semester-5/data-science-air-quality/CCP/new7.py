import pandas as pd                                      # Load data handling library
import numpy as np                                       # Load numerical operations library
import matplotlib.pyplot as plt                          # Load plotting library
import seaborn as sns                                    # Load advanced visualization library
import os                                                # Load operating system interface (for folders/files)
from datetime import datetime                            # Not used directly here but kept for potential extensions

from sklearn.model_selection import train_test_split     # Split data into train/test
from sklearn.preprocessing import StandardScaler, LabelEncoder  # Scale features & encode labels
from sklearn.metrics import accuracy_score, confusion_matrix  # Evaluation metrics
from sklearn.linear_model import LogisticRegression      # Model 1
from sklearn.tree import DecisionTreeClassifier          # Model 2
from sklearn.ensemble import RandomForestClassifier      # Model 3 (usually best)
from sklearn.svm import SVC                              # Model 4
from sklearn.neighbors import KNeighborsClassifier        # Model 5
from sklearn.naive_bayes import GaussianNB               # Model 6
from sklearn.cluster import KMeans                        # Unsupervised clustering
from sklearn.decomposition import PCA                    # Dimensionality reduction for visualization

import warnings
warnings.filterwarnings("ignore")                        # Suppress unnecessary warnings
plt.style.use('seaborn-v0_8-darkgrid')                    # Set nice plot style
sns.set_palette("husl")                                  # Set colorful palette

# =============================================================================
# CONFIGURATION - Central place for constants
# =============================================================================
INPUT_FILE = 'global_air_quality_data_10000.csv'         # Name of raw input CSV file
OUTPUT_DIR = 'Project_Outputs'                            # Main folder for all results
NUM_COLS = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3',     # List of numerical pollutant/weather columns
            'Temperature', 'Humidity', 'Wind Speed']

# Dictionary of all supervised models to train
MODELS = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Decision Tree': DecisionTreeClassifier(random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'Support Vector Machine': SVC(random_state=42, probability=True),
    'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5),
    'Naive Bayes': GaussianNB()
}

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def ensure_dirs(*paths):                                 # Create folders if they don't exist
    for path in paths:
        os.makedirs(path, exist_ok=True)

def categorize_aqi(pm25):                                 # Convert PM2.5 value to AQI category
    if pm25 <= 35: return 'Good'
    elif pm25 <= 75: return 'Moderate'
    elif pm25 <= 115: return 'Unhealthy'
    else: return 'Hazardous'

# =============================================================================
# 1. DATA PREPROCESSING & CLEANING
# =============================================================================
def load_and_clean_data(file_path):
    print("=" * 70)
    print("1. DATA PREPROCESSING & CLEANING")
    print("=" * 70)

    df = pd.read_csv(file_path)                          # Load raw data into DataFrame
    print(f"✅ Loaded {file_path} | Shape: {df.shape}")   # Show file and size

    # Select only numerical columns that actually exist in the dataset
    available_num_cols = [col for col in NUM_COLS if col in df.columns]

    # Fill missing values: first interpolate linearly, then fill remaining with median
    for col in available_num_cols:
        df[col] = df[col].interpolate(method='linear', limit_direction='both')
        df[col].fillna(df[col].median(), inplace=True)

    # Outlier handling: clip values beyond 1.5*IQR to reduce extreme impacts
    for col in available_num_cols:
        Q1, Q3 = df[col].quantile([0.25, 0.75])           # 25th and 75th percentiles
        IQR = Q3 - Q1                                    # Interquartile range
        lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR      # Bounds for outliers
        outliers = ((df[col] < lower) | (df[col] > upper)).sum()
        if outliers > 0:
            print(f"   {col}: {outliers} outliers clipped")  # Report outliers found
        df[col] = df[col].clip(lower, upper)             # Clip values to bounds

    # Remove duplicate rows if any
    if df.duplicated().sum() > 0:
        df.drop_duplicates(inplace=True)

    # Create target column: AQI category based on PM2.5
    df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)
    le = LabelEncoder()                                  # Encoder for target classes
    df['AQI_Encoded'] = le.fit_transform(df['AQI_Category'])  # Numerical labels for ML

    # Show how many samples in each AQI category
    print("\n   AQI Category Distribution:")
    for cat, count in df['AQI_Category'].value_counts().items():
        pct = count / len(df) * 100
        print(f"     {cat}: {count} ({pct:.1f}%)")

    # Encode City and Country if they exist in data
    for col in ['City', 'Country']:
        if col in df.columns:
            df[f'{col}_Encoded'] = LabelEncoder().fit_transform(df[col])

    # Build feature list: all numerical + encoded categorical columns
    feature_cols = available_num_cols.copy()
    if 'City_Encoded' in df.columns: feature_cols.append('City_Encoded')
    if 'Country_Encoded' in df.columns: feature_cols.append('Country_Encoded')

    # Scale features to zero mean and unit variance (important for many ML models)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[feature_cols])
    y = df['AQI_Encoded']                                # Target variable

    # Split data: 80% train, 20% test, stratified to keep same class distribution
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )

    # Save cleaned full dataset for later use and reproducibility
    ensure_dirs(f'{OUTPUT_DIR}/Cleaned_Data')
    cleaned_path = f'{OUTPUT_DIR}/Cleaned_Data/cleaned_air_quality.csv'
    df.to_csv(cleaned_path, index=False)
    print(f"✅ Cleaned data saved: {cleaned_path}")

    # Return all important objects for use in later steps
    return {
        'cleaned_path': cleaned_path,
        'X_train': X_train, 'X_test': X_test,
        'y_train': y_train, 'y_test': y_test,
        'X_scaled': X_scaled, 'y': y,
        'scaler': scaler, 'le_target': le,
        'feature_cols': feature_cols,
        'num_cols': available_num_cols
    }

# =============================================================================
# 2. EXPLORATORY DATA ANALYSIS (EDA)
# =============================================================================
def perform_eda(cleaned_path):
    print("\n" + "=" * 70)
    print("2. EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)                       # Load cleaned data
    eda_dir = f'{OUTPUT_DIR}/EDA_Plots'                  # Folder for EDA images
    ensure_dirs(eda_dir)

    num_cols = [c for c in NUM_COLS if c in df.columns]  # Available numerical columns

    # Univariate: distribution of each numerical feature
    n_rows = (len(num_cols) + 2) // 3                    # Calculate rows needed for grid
    fig, axes = plt.subplots(n_rows, 3, figsize=(15, 4 * n_rows))
    axes = axes.flatten()
    for i, col in enumerate(num_cols):
        sns.histplot(df[col], kde=True, ax=axes[i], bins=30)  # Histogram + density curve
        axes[i].set_title(f'Distribution of {col}')
    for i in range(len(num_cols), len(axes)): axes[i].set_visible(False)  # Hide empty plots
    plt.suptitle('Univariate Analysis', fontsize=16)
    plt.tight_layout()
    plt.savefig(f'{eda_dir}/univariate_analysis_all.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Focused PM2.5 distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['PM2.5'], kde=True, bins=40, color='blue')
    plt.title('PM2.5 Distribution')
    plt.xlabel('PM2.5 (µg/m³)')
    plt.savefig(f'{eda_dir}/univariate_pm25.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Bivariate: relationship of key variables with PM2.5, colored by AQI level
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    plots = [('Temperature', 'viridis'), ('Humidity', 'plasma'),
             ('Wind Speed', 'coolwarm'), ('PM10', 'RdYlBu_r')]
    for (col, cmap), ax in zip(plots, axes.flatten()):
        if col in df.columns:
            scatter = ax.scatter(df[col], df['PM2.5'], c=df['AQI_Encoded'], cmap=cmap, alpha=0.6, s=20)
            ax.set_xlabel(col), ax.set_ylabel('PM2.5'), ax.set_title(f'{col} vs PM2.5')
            plt.colorbar(scatter, ax=ax, label='AQI Level')
    plt.suptitle('Bivariate Analysis', fontsize=16)
    plt.tight_layout()
    plt.savefig(f'{eda_dir}/bivariate_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Correlation heatmap between all numerical features
    if len(num_cols) > 1:
        plt.figure(figsize=(12, 8))
        corr = df[num_cols].corr()                       # Compute correlation matrix
        sns.heatmap(corr, mask=np.triu(np.ones_like(corr)), annot=True, cmap='coolwarm', fmt=".2f")
        plt.title('Correlation Heatmap')
        plt.savefig(f'{eda_dir}/correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.show()

    # Top 10 countries with highest average PM2.5 (if Country column exists)
    country_highest = 'N/A'
    if 'Country' in df.columns:
        top10 = df.groupby('Country')['PM2.5'].mean().sort_values(ascending=False).head(10)
        plt.figure(figsize=(12, 6))
        bars = plt.barh(top10.index[::-1], top10.values[::-1], color='coral')
        plt.xlabel('Avg PM2.5'), plt.title('Top 10 Countries - Highest PM2.5')
        for bar in bars:
            plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, f'{bar.get_width():.1f}', va='center')
        plt.savefig(f'{eda_dir}/top_countries_highest_aqi.png', dpi=300, bbox_inches='tight')
        plt.show()
        country_highest = top10.index[0]                  # Save worst country

    # Monthly trend of PM2.5 (if Date column exists)
    worst_month = 'N/A'
    if 'Date' in df.columns:
        try:
            df['Date'] = pd.to_datetime(df['Date'])      # Convert to datetime
            monthly = df.groupby(df['Date'].dt.month)['PM2.5'].mean()
            plt.figure(figsize=(10, 6))
            plt.plot(monthly.index, monthly.values, marker='o', color='red')
            plt.title('Monthly PM2.5 Trends'), plt.xlabel('Month'), plt.xticks(range(1,13))
            plt.savefig(f'{eda_dir}/monthly_trends.png', dpi=300, bbox_inches='tight')
            plt.show()
            worst_month = int(monthly.idxmax())          # Save worst month
        except:
            pass                                         # Silent fail if date parsing fails

    # Return key findings for final report
    return {
        'df': df,
        'country_highest_aqi': country_highest,
        'highest_aqi_value': df.groupby('Country')['PM2.5'].mean().max() if 'Country' in df.columns else 0,
        'worst_month': worst_month
    }

# =============================================================================
# 3. MODEL BUILDING & EVALUATION
# =============================================================================
def build_and_evaluate_models(cleaned_path, prep_info):
    print("\n" + "=" * 70)
    print("3. MODEL BUILDING & PREDICTION")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)                       # Load cleaned data (for consistency)
    # Use preprocessed splits from earlier (no reprocessing!)
    X_train, X_test, y_train, y_test = prep_info['X_train'], prep_info['X_test'], prep_info['y_train'], prep_info['y_test']
    le = prep_info['le_target']                           # Label encoder for class names
    feature_cols = prep_info['feature_cols']

    # Create folders for model outputs
    model_dir = f'{OUTPUT_DIR}/Model_Plots'
    cm_dir = f'{OUTPUT_DIR}/Confusion_Matrices'
    results_dir = f'{OUTPUT_DIR}/Results'
    ensure_dirs(model_dir, cm_dir, results_dir)

    results = {}                                         # Store accuracy of each model
    for name, model in MODELS.items():                    # Train each model
        model.fit(X_train, y_train)                      # Train on training data
        pred = model.predict(X_test)                     # Predict on test data
        acc = accuracy_score(y_test, pred)               # Calculate accuracy
        results[name] = acc

        # Plot and save confusion matrix
        cm = confusion_matrix(y_test, pred)
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=le.classes_, yticklabels=le.classes_)
        plt.title(f'{name} (Acc: {acc:.4f})')
        plt.xlabel('Predicted'), plt.ylabel('True')
        plt.savefig(f'{cm_dir}/confusion_matrix_{name.lower().replace(" ", "_")}.png', dpi=300, bbox_inches='tight')
        plt.show()

    # Unsupervised: K-Means clustering on full scaled data
    pca = PCA(n_components=2)                            # Reduce to 2D for visualization
    X_pca = pca.fit_transform(prep_info['X_scaled'])
    kmeans = KMeans(n_clusters=5, random_state=42, n_init=10).fit(prep_info['X_scaled'])
    plt.figure(figsize=(10, 8))
    plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans.labels_, cmap='tab20c', s=30, alpha=0.6)
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], c='red', marker='*', s=300, label='Centers')
    plt.title('K-Means Clustering (PCA 2D)'), plt.legend()
    plt.savefig(f'{model_dir}/kmeans_clustering.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Compare all model accuracies in one bar chart
    sorted_models = dict(sorted(results.items(), key=lambda x: x[1], reverse=True))
    plt.figure(figsize=(12, 6))
    bars = plt.bar(sorted_models.keys(), sorted_models.values(), color=plt.cm.Set3(np.linspace(0, 1, len(sorted_models))))
    plt.title('Model Accuracy Comparison'), plt.ylabel('Accuracy'), plt.ylim(0, 1.1)
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, f'{bar.get_height():.4f}', ha='center')
    plt.tight_layout()
    plt.savefig(f'{model_dir}/model_accuracy_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Feature importance from Random Forest (most interpretable)
    rf = MODELS['Random Forest']
    importances = rf.feature_importances_                # Get importance scores
    indices = np.argsort(importances)[::-1]               # Sort descending
    plt.figure(figsize=(12, 6))
    plt.bar(range(len(importances)), importances[indices], color='lightcoral')
    plt.xticks(range(len(importances)), [feature_cols[i] for i in indices], rotation=45, ha='right')
    plt.title('Feature Importance (Random Forest)')
    plt.tight_layout()
    plt.savefig(f'{model_dir}/feature_importance.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Save accuracy results to CSV
    pd.DataFrame({'Model': list(results.keys()), 'Accuracy': list(results.values())}).to_csv(f'{results_dir}/model_results.csv', index=False)

    # Return best model info
    best_model = max(results, key=results.get)
    return {'best_model': best_model, 'best_accuracy': results[best_model], 'accuracies': results, 'df': df}

# =============================================================================
# 4. INTERPRETATION & RECOMMENDATIONS
# =============================================================================
def interpret_and_recommend(cleaned_path, model_results, eda_results):
    print("\n" + "=" * 70)
    print("4. MODEL INTERPRETATION & RECOMMENDATIONS")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)                       # Load cleaned data again

    # Health impact table by AQI category
    impacts = {
        'Good': ('0-35', 'Little or no risk', 'Ideal for outdoor activities'),
        'Moderate': ('36-75', 'Risk for sensitive individuals', 'Sensitive people limit exertion'),
        'Unhealthy': ('76-115', 'Sensitive groups affected', 'Avoid prolonged exertion'),
        'Hazardous': ('>115', 'Emergency conditions', 'Avoid all outdoor activity')
    }
    print("\n🏥 HEALTH IMPACT ANALYSIS")
    for cat, (rng, impact, rec) in impacts.items():
        count = (df['AQI_Category'] == cat).sum()
        pct = count / len(df) * 100
        print(f"\n{cat} ({rng} µg/m³): {count} samples ({pct:.1f}%)")
        print(f"  • {impact}")
        print(f"  • {rec}")

    # List of environmental strategies
    print("\n🌱 ENVIRONMENTAL STRATEGIES")
    strategies = [
        "Industrial Emission Control", "Transportation Management", "Urban Green Spaces",
        "Renewable Energy Promotion", "Public Awareness & Monitoring", "Agricultural Practices", "Construction Regulation"
    ]
    for i, s in enumerate(strategies, 1):
        print(f"{i}. {s}")

    # Write final text summary report
    summary_path = f'{OUTPUT_DIR}/Results/project_summary.txt'
    ensure_dirs(f'{OUTPUT_DIR}/Results')
    with open(summary_path, 'w') as f:
        f.write("AIR QUALITY ANALYSIS - FINAL SUMMARY\n" + "="*50 + "\n\n")
        f.write(f"Total Samples: {len(df):,}\n")
        f.write(f"Best Model: {model_results['best_model']} ({model_results['best_accuracy']:.2%})\n")
        f.write(f"Priority Country: {eda_results['country_highest_aqi']}\n")
        f.write(f"Worst Month: {eda_results['worst_month']}\n")
    print(f"\n📝 Summary saved: {summary_path}")

# =============================================================================
# MAIN EXECUTION
# =============================================================================
def main():
    print("=" * 70)
    print("🌍 AIR QUALITY ANALYSIS PROJECT")
    print("=" * 70)

    if not os.path.exists(INPUT_FILE):                   # Check if input file exists
        print(f"❌ File not found: {INPUT_FILE}")
        return

    prep_info = load_and_clean_data(INPUT_FILE)           # Step 1: Clean and preprocess
    cleaned_path = prep_info['cleaned_path']

    eda_results = perform_eda(cleaned_path)              # Step 2: Explore data
    model_results = build_and_evaluate_models(cleaned_path, prep_info)  # Step 3: Train models
    interpret_and_recommend(cleaned_path, model_results, eda_results)   # Step 4: Interpret

    print("\n🎉 PROJECT COMPLETED SUCCESSFULLY!")
    print(f"   Best Model: {model_results['best_model']} ({model_results['best_accuracy']:.2%})")
    print(f"   Cleaned data used: {cleaned_path}")

if __name__ == "__main__":
    main()                                               # Run the full pipeline