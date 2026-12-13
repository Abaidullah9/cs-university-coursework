import pandas as pd                                      # Load data handling library
import numpy as np                                       # Load numerical operations library
import matplotlib.pyplot as plt                          # Load plotting library
import seaborn as sns                                    # Load advanced visualization library
import os                                                # Load operating system interface
from datetime import datetime                            # For timestamp in reports

from sklearn.model_selection import train_test_split     # Train-test split
from sklearn.preprocessing import StandardScaler, LabelEncoder  # Scaling & encoding
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report  # All metrics
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

import warnings
warnings.filterwarnings("ignore")
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# =============================================================================
# CONFIGURATION
# =============================================================================
INPUT_FILE = 'global_air_quality_data_10000.csv'
OUTPUT_DIR = 'Project_Outputs'
NUM_COLS = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3',
            'Temperature', 'Humidity', 'Wind Speed']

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
def ensure_dirs(*paths):
    for path in paths:
        os.makedirs(path, exist_ok=True)

def categorize_aqi(pm25):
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

    df = pd.read_csv(file_path)
    print(f"✅ Loaded {file_path} | Shape: {df.shape}")

    available_num_cols = [col for col in NUM_COLS if col in df.columns]

    # Handle missing values
    for col in available_num_cols:
        df[col] = df[col].interpolate(method='linear', limit_direction='both')
        df[col].fillna(df[col].median(), inplace=True)

    # Outlier clipping (IQR)
    for col in available_num_cols:
        Q1, Q3 = df[col].quantile([0.25, 0.75])
        IQR = Q3 - Q1
        lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
        outliers = ((df[col] < lower) | (df[col] > upper)).sum()
        if outliers > 0:
            print(f"   {col}: {outliers} outliers clipped")
        df[col] = df[col].clip(lower, upper)

    if df.duplicated().sum() > 0:
        df.drop_duplicates(inplace=True)

    # Create AQI category and encode
    df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)
    le = LabelEncoder()
    df['AQI_Encoded'] = le.fit_transform(df['AQI_Category'])

    print("\n   AQI Category Distribution:")
    for cat, count in df['AQI_Category'].value_counts().items():
        pct = count / len(df) * 100
        print(f"     {cat}: {count} ({pct:.1f}%)")

    # Encode categorical columns if present
    for col in ['City', 'Country']:
        if col in df.columns:
            df[f'{col}_Encoded'] = LabelEncoder().fit_transform(df[col])

    feature_cols = available_num_cols.copy()
    if 'City_Encoded' in df.columns: feature_cols.append('City_Encoded')
    if 'Country_Encoded' in df.columns: feature_cols.append('Country_Encoded')

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[feature_cols])
    y = df['AQI_Encoded']

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )

    ensure_dirs(f'{OUTPUT_DIR}/Cleaned_Data')
    cleaned_path = f'{OUTPUT_DIR}/Cleaned_Data/cleaned_air_quality.csv'
    df.to_csv(cleaned_path, index=False)
    print(f"✅ Cleaned data saved: {cleaned_path}")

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
# 2. EXPLORATORY DATA ANALYSIS
# =============================================================================
def perform_eda(cleaned_path):
    print("\n" + "=" * 70)
    print("2. EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)
    eda_dir = f'{OUTPUT_DIR}/EDA_Plots'
    ensure_dirs(eda_dir)
    num_cols = [c for c in NUM_COLS if c in df.columns]

    # Univariate analysis
    n_rows = (len(num_cols) + 2) // 3
    fig, axes = plt.subplots(n_rows, 3, figsize=(15, 4 * n_rows))
    axes = axes.flatten()
    for i, col in enumerate(num_cols):
        sns.histplot(df[col], kde=True, ax=axes[i], bins=30)
        axes[i].set_title(f'Distribution of {col}')
    for i in range(len(num_cols), len(axes)): axes[i].set_visible(False)
    plt.suptitle('Univariate Analysis', fontsize=16)
    plt.tight_layout()
    plt.savefig(f'{eda_dir}/univariate_analysis_all.png', dpi=300, bbox_inches='tight')
    plt.show()

    # PM2.5 specific
    plt.figure(figsize=(10, 6))
    sns.histplot(df['PM2.5'], kde=True, bins=40, color='blue')
    plt.title('PM2.5 Distribution')
    plt.xlabel('PM2.5 (µg/m³)')
    plt.savefig(f'{eda_dir}/univariate_pm25.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Bivariate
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

    # Correlation heatmap
    if len(num_cols) > 1:
        plt.figure(figsize=(12, 8))
        corr = df[num_cols].corr()
        sns.heatmap(corr, mask=np.triu(np.ones_like(corr)), annot=True, cmap='coolwarm', fmt=".2f")
        plt.title('Correlation Heatmap')
        plt.savefig(f'{eda_dir}/correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.show()

    # Top countries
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
        country_highest = top10.index[0]

    # Monthly trends
    worst_month = 'N/A'
    if 'Date' in df.columns:
        try:
            df['Date'] = pd.to_datetime(df['Date'])
            monthly = df.groupby(df['Date'].dt.month)['PM2.5'].mean()
            plt.figure(figsize=(10, 6))
            plt.plot(monthly.index, monthly.values, marker='o', color='red')
            plt.title('Monthly PM2.5 Trends'), plt.xlabel('Month'), plt.xticks(range(1,13))
            plt.savefig(f'{eda_dir}/monthly_trends.png', dpi=300, bbox_inches='tight')
            plt.show()
            worst_month = int(monthly.idxmax())
        except:
            pass

    return {
        'df': df,
        'country_highest_aqi': country_highest,
        'highest_aqi_value': df.groupby('Country')['PM2.5'].mean().max() if 'Country' in df.columns else 0,
        'worst_month': worst_month
    }

# =============================================================================
# 3. MODEL BUILDING & EVALUATION WITH FULL CLASSIFICATION REPORTS
# =============================================================================
def build_and_evaluate_models(cleaned_path, prep_info):
    print("\n" + "=" * 70)
    print("3. MODEL BUILDING & PREDICTION")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)
    X_train, X_test, y_train, y_test = prep_info['X_train'], prep_info['X_test'], prep_info['y_train'], prep_info['y_test']
    le = prep_info['le_target']
    feature_cols = prep_info['feature_cols']

    model_dir = f'{OUTPUT_DIR}/Model_Plots'
    cm_dir = f'{OUTPUT_DIR}/Confusion_Matrices'
    results_dir = f'{OUTPUT_DIR}/Results'
    ensure_dirs(model_dir, cm_dir, results_dir)

    results = {}
    classification_reports = {}  # Store full reports

    for name, model in MODELS.items():
        print(f"\n   Training {name}...")
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        acc = accuracy_score(y_test, pred)
        results[name] = acc

        # Full classification report
        report_dict = classification_report(y_test, pred, target_names=le.classes_, output_dict=True)
        classification_reports[name] = report_dict

        print(f"     Accuracy: {acc:.4f}")
        print("     Classification Report:")
        print(classification_report(y_test, pred, target_names=le.classes_, digits=4))

        # Save detailed report as CSV
        report_df = pd.DataFrame(report_dict).transpose()
        report_path = f'{results_dir}/classification_report_{name.lower().replace(" ", "_").replace("-", "_")}.csv'
        report_df.to_csv(report_path)
        print(f"     Saved detailed metrics: {report_path}")

        # Confusion matrix
        cm = confusion_matrix(y_test, pred)
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=le.classes_, yticklabels=le.classes_)
        plt.title(f'{name} (Acc: {acc:.4f})')
        plt.xlabel('Predicted'), plt.ylabel('True')
        plt.tight_layout()
        plt.savefig(f'{cm_dir}/confusion_matrix_{name.lower().replace(" ", "_")}.png', dpi=300, bbox_inches='tight')
        plt.show()

    # K-Means Clustering
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(prep_info['X_scaled'])
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10).fit(prep_info['X_scaled'])
    plt.figure(figsize=(10, 8))
    plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans.labels_, cmap='tab20c', s=30, alpha=0.6)
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], c='red', marker='*', s=300, label='Centers')
    plt.title('K-Means Clustering (PCA 2D)'), plt.legend()
    plt.savefig(f'{model_dir}/kmeans_clustering.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Model comparison
    sorted_models = dict(sorted(results.items(), key=lambda x: x[1], reverse=True))
    plt.figure(figsize=(12, 6))
    bars = plt.bar(sorted_models.keys(), sorted_models.values(), color=plt.cm.Set3(np.linspace(0, 1, len(sorted_models))))
    plt.title('Model Accuracy Comparison'), plt.ylabel('Accuracy'), plt.ylim(0, 1.1)
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01, f'{bar.get_height():.4f}', ha='center')
    plt.tight_layout()
    plt.savefig(f'{model_dir}/model_accuracy_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Feature importance
    rf = MODELS['Random Forest']
    importances = rf.feature_importances_
    indices = np.argsort(importances)[::-1]
    plt.figure(figsize=(12, 6))
    plt.bar(range(len(importances)), importances[indices], color='lightcoral')
    plt.xticks(range(len(importances)), [feature_cols[i] for i in indices], rotation=45, ha='right')
    plt.title('Feature Importance (Random Forest)')
    plt.tight_layout()
    plt.savefig(f'{model_dir}/feature_importance.png', dpi=300, bbox_inches='tight')
    plt.show()

    # Save overall results
    pd.DataFrame({'Model': list(results.keys()), 'Accuracy': list(results.values())}).to_csv(f'{results_dir}/model_results.csv', index=False)

    best_model = max(results, key=results.get)
    return {
        'best_model': best_model,
        'best_accuracy': results[best_model],
        'accuracies': results,
        'classification_reports': classification_reports,
        'df': df
    }

# =============================================================================
# 4. INTERPRETATION, RECOMMENDATIONS & COMPREHENSIVE REPORT
# =============================================================================
def save_comprehensive_report(prep_info, eda_results, model_results):
    ensure_dirs(f'{OUTPUT_DIR}/Results')
    report_path = f'{OUTPUT_DIR}/Results/comprehensive_project_report.txt'
    
    df = pd.read_csv(prep_info['cleaned_path'])
    reports = model_results.get('classification_reports', {})

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("GLOBAL AIR QUALITY ANALYSIS - COMPLETE PROJECT REPORT\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Samples: {len(df):,}\n\n")

        f.write("AQI CATEGORY DISTRIBUTION\n")
        f.write("-" * 40 + "\n")
        for cat, count in df['AQI_Category'].value_counts().items():
            pct = count / len(df) * 100
            f.write(f"{cat}: {count:,} ({pct:.1f}%)\n")
        f.write("\n")

        f.write("EDA INSIGHTS\n")
        f.write("-" * 40 + "\n")
        if eda_results['country_highest_aqi'] != 'N/A':
            f.write(f"Country with Highest PM2.5: {eda_results['country_highest_aqi']}\n")
        if eda_results['worst_month'] != 'N/A':
            f.write(f"Worst Month: {eda_results['worst_month']}\n")
        f.write("\n")

        f.write("MODEL PERFORMANCE - DETAILED METRICS\n")
        f.write("-" * 50 + "\n")
        f.write(f"Best Model: {model_results['best_model']} (Accuracy: {model_results['best_accuracy']:.4f})\n\n")

        for name, report in reports.items():
            f.write(f"{name.upper()}:\n")
            f.write("Class       Precision   Recall   F1-Score   Support\n")
            f.write("-" * 50 + "\n")
            for cls in prep_info['le_target'].classes_:
                p = report[cls]['precision']
                r = report[cls]['recall']
                f1 = report[cls]['f1-score']
                s = int(report[cls]['support'])
                f.write(f"{cls:<11} {p:.4f}     {r:.4f}    {f1:.4f}    {s:>6}\n")
            f.write(f"Accuracy: {report['accuracy']:.4f}\n\n")

        f.write("HEALTH IMPACTS BY AQI LEVEL\n")
        f.write("-" * 40 + "\n")
        impacts = {
            'Good': ('0–35 µg/m³', 'Little or no risk', 'Enjoy outdoor activities'),
            'Moderate': ('36–75 µg/m³', 'Acceptable; sensitive individuals cautious', 'Limit prolonged exertion if sensitive'),
            'Unhealthy': ('76–115 µg/m³', 'Sensitive groups affected', 'Reduce outdoor exposure'),
            'Hazardous': ('>115 µg/m³', 'Health emergency', 'Avoid all outdoor activity')
        }
        for cat, (rng, risk, advice) in impacts.items():
            f.write(f"{cat} ({rng}): {risk} → {advice}\n")

        f.write("\nRECOMMENDED ACTIONS\n")
        f.write("-" * 40 + "\n")
        f.write("1. Enforce strict industrial emission standards\n")
        f.write("2. Promote electric vehicles and public transit\n")
        f.write("3. Expand urban green spaces and tree planting\n")
        f.write("4. Deploy real-time air quality monitoring networks\n")
        f.write("5. Launch public awareness campaigns\n")

        f.write("\n" + "="*80 + "\n")
        f.write("All outputs saved in 'Project_Outputs/' folder\n")

    print(f"\nComprehensive report saved: {report_path}")

def interpret_and_recommend(cleaned_path, model_results, eda_results):
    print("\n" + "=" * 70)
    print("4. MODEL INTERPRETATION & RECOMMENDATIONS")
    print("=" * 70)

    df = pd.read_csv(cleaned_path)

    print("\n🏥 HEALTH IMPACT ANALYSIS")
    impacts = {
        'Good': ('0-35', 'Little or no risk', 'Ideal for outdoor activities'),
        'Moderate': ('36-75', 'Risk for sensitive individuals', 'Limit exertion if sensitive'),
        'Unhealthy': ('76-115', 'Sensitive groups affected', 'Avoid prolonged exertion'),
        'Hazardous': ('>115', 'Emergency conditions', 'Stay indoors')
    }
    for cat, (rng, impact, rec) in impacts.items():
        count = (df['AQI_Category'] == cat).sum()
        pct = count / len(df) * 100
        print(f"\n{cat} ({rng} µg/m³): {count:,} samples ({pct:.1f}%)")
        print(f"  • Health Impact: {impact}")
        print(f"  • Recommendation: {rec}")

    print("\n🌱 TOP ENVIRONMENTAL STRATEGIES")
    strategies = [
        "1. Industrial Emission Control",
        "2. Transportation Management (EVs, public transit)",
        "3. Urban Green Spaces Expansion",
        "4. Renewable Energy Transition",
        "5. Real-time Monitoring & Public Alerts",
        "6. Sustainable Agricultural Practices",
        "7. Construction Dust Regulation"
    ]
    for s in strategies:
        print(s)

    print("\nDetailed classification reports (Precision/Recall/F1/Support) saved in:")
    print(f"   {OUTPUT_DIR}/Results/classification_report_*.csv")

# =============================================================================
# MAIN EXECUTION
# =============================================================================
def main():
    print("=" * 70)
    print("🌍 GLOBAL AIR QUALITY ANALYSIS PROJECT")
    print("=" * 70)

    if not os.path.exists(INPUT_FILE):
        print(f"❌ ERROR: '{INPUT_FILE}' not found!")
        return

    prep_info = load_and_clean_data(INPUT_FILE)
    cleaned_path = prep_info['cleaned_path']

    eda_results = perform_eda(cleaned_path)
    model_results = build_and_evaluate_models(cleaned_path, prep_info)
    interpret_and_recommend(cleaned_path, model_results, eda_results)
    
    # Final comprehensive report
    save_comprehensive_report(prep_info, eda_results, model_results)

    print("\n" + "=" * 70)
    print("🎉 PROJECT COMPLETED SUCCESSFULLY!")
    print(f"   Best Model: {model_results['best_model']} (Accuracy: {model_results['best_accuracy']:.2%})")
    print(f"   All outputs saved in: {OUTPUT_DIR}/")
    print("=" * 70)

if __name__ == "__main__":
    main()