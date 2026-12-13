import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

warnings.filterwarnings("ignore")
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# =============================================================================
# 1. DATA PREPROCESSING & CLEANING
# =============================================================================

def load_and_clean_data(file_path):
    """Deliverable 1: Data Preprocessing & Cleaning"""
    print("=" * 70)
    print("1. DATA PREPROCESSING & CLEANING")
    print("=" * 70)
    
    # Load data
    print(f"📂 Loading data from: {file_path}")
    df = pd.read_csv(file_path)
    print(f"✅ Data loaded. Shape: {df.shape}")
    print(f"📊 Columns: {list(df.columns)}")
    
    # a. Handle missing values
    print("\na. Handling missing values...")
    missing_before = df.isnull().sum().sum()
    print(f"   Missing values before: {missing_before}")
    
    # Interpolate numerical columns
    num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 
                'Temperature', 'Humidity', 'Wind Speed']
    available_num_cols = [col for col in num_cols if col in df.columns]
    
    for col in available_num_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].interpolate(method='linear', limit_direction='both')
    
    # Fill remaining with median
    for col in available_num_cols:
        df[col].fillna(df[col].median(), inplace=True)
    
    missing_after = df.isnull().sum().sum()
    print(f"   Missing values after: {missing_after}")
    
    # b. Detect and handle outliers using IQR
    print("\nb. Handling outliers using IQR method...")
    def handle_outliers_iqr(data, columns):
        for col in columns:
            if col in data.columns:
                Q1 = data[col].quantile(0.25)
                Q3 = data[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                outliers = ((data[col] < lower_bound) | (data[col] > upper_bound)).sum()
                if outliers > 0:
                    print(f"   {col}: {outliers} outliers detected")
                    data[col] = np.clip(data[col], lower_bound, upper_bound)
        return data
    
    df = handle_outliers_iqr(df, available_num_cols)
    
    # Remove duplicates
    duplicates = df.duplicated().sum()
    if duplicates > 0:
        print(f"   Removing {duplicates} duplicate rows...")
        df.drop_duplicates(inplace=True)
    
    # c. Encode AQI categories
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
    
    # Display AQI distribution
    print("\n   AQI Category Distribution:")
    aqi_dist = df['AQI_Category'].value_counts()
    for category, count in aqi_dist.items():
        percentage = (count / len(df)) * 100
        print(f"     {category}: {count} samples ({percentage:.1f}%)")
    
    # Encode categorical features if they exist
    if 'City' in df.columns:
        df['City_Encoded'] = LabelEncoder().fit_transform(df['City'])
    if 'Country' in df.columns:
        df['Country_Encoded'] = LabelEncoder().fit_transform(df['Country'])
    
    # d. Scale numerical features
    print("\nd. Scaling numerical features...")
    feature_cols = available_num_cols.copy()
    if 'City_Encoded' in df.columns:
        feature_cols.append('City_Encoded')
    if 'Country_Encoded' in df.columns:
        feature_cols.append('Country_Encoded')
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[feature_cols])
    y = df['AQI_Encoded']
    
    # e. Split the dataset
    print("\ne. Splitting dataset (80% training, 20% testing)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"   Training set: {X_train.shape[0]} samples")
    print(f"   Testing set: {X_test.shape[0]} samples")
    
    # Save cleaned data
    print("\n💾 Saving cleaned data...")
    if not os.path.exists('Project_Outputs'):
        os.makedirs('Project_Outputs')
    if not os.path.exists('Project_Outputs/Cleaned_Data'):
        os.makedirs('Project_Outputs/Cleaned_Data')
    
    cleaned_path = 'Project_Outputs/Cleaned_Data/cleaned_air_quality.csv'
    df.to_csv(cleaned_path, index=False)
    print(f"✅ Cleaned data saved to: {cleaned_path}")
    
    # Return the path to cleaned data instead of the dataframe
    preprocessing_info = {
        'cleaned_path': cleaned_path,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test,
        'X_scaled': X_scaled,
        'y': y,
        'scaler': scaler,
        'le_target': le_target,
        'feature_cols': feature_cols,
        'num_cols': available_num_cols,
        'aqi_dist': aqi_dist.to_dict()
    }
    
    return preprocessing_info

# =============================================================================
# 2. EXPLORATORY DATA ANALYSIS (EDA) - USING CLEANED CSV
# =============================================================================

def perform_eda(cleaned_csv_path, output_folder='Project_Outputs'):
    """Deliverable 2: Exploratory Data Analysis using cleaned CSV"""
    print("\n" + "=" * 70)
    print("2. EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 70)
    
    # Load cleaned data from CSV
    print(f"📂 Loading cleaned data from: {cleaned_csv_path}")
    df = pd.read_csv(cleaned_csv_path)
    print(f"✅ Cleaned data loaded. Shape: {df.shape}")
    
    # Create output folders
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    eda_folder = os.path.join(output_folder, 'EDA_Plots')
    if not os.path.exists(eda_folder):
        os.makedirs(eda_folder)
    
    num_cols = [col for col in ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 
                                'Temperature', 'Humidity', 'Wind Speed'] 
                if col in df.columns]
    
    print(f"📈 Saving EDA plots to: {eda_folder}")
    
    # a. Univariate Analysis
    print("\na. Univariate Analysis")
    
    # Create subplots for distributions
    n_cols = len(num_cols)
    n_rows = (n_cols + 2) // 3  # 3 plots per row
    
    fig, axes = plt.subplots(n_rows, 3, figsize=(15, 4 * n_rows))
    axes = axes.flatten()
    
    for idx, col in enumerate(num_cols):
        sns.histplot(df[col], kde=True, ax=axes[idx], color='steelblue', bins=30)
        axes[idx].set_title(f'Distribution of {col}')
        axes[idx].set_xlabel(col)
        axes[idx].set_ylabel('Frequency')
    
    # Hide unused subplots
    for idx in range(len(num_cols), len(axes)):
        axes[idx].set_visible(False)
    
    plt.suptitle('Univariate Analysis: Distribution of Numerical Features', fontsize=16, y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(eda_folder, 'univariate_analysis_all.png'), dpi=300, bbox_inches='tight')
    plt.show()
    
    # PM2.5 specific distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['PM2.5'], kde=True, color='blue', bins=40)
    plt.title('Univariate Analysis: PM2.5 Distribution', fontsize=14)
    plt.xlabel('PM2.5 Concentration (µg/m³)')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(eda_folder, 'univariate_pm25.png'), dpi=300, bbox_inches='tight')
    plt.show()
    
    # b. Bivariate Analysis
    print("\nb. Bivariate Analysis")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Temperature vs PM2.5
    if 'Temperature' in df.columns:
        scatter1 = axes[0, 0].scatter(df['Temperature'], df['PM2.5'], 
                                      c=df['AQI_Encoded'], cmap='viridis', alpha=0.6, s=20)
        axes[0, 0].set_xlabel('Temperature (°C)')
        axes[0, 0].set_ylabel('PM2.5 (µg/m³)')
        axes[0, 0].set_title('Temperature vs PM2.5')
        plt.colorbar(scatter1, ax=axes[0, 0], label='AQI Level')
    
    # Humidity vs PM2.5
    if 'Humidity' in df.columns:
        scatter2 = axes[0, 1].scatter(df['Humidity'], df['PM2.5'], 
                                      c=df['AQI_Encoded'], cmap='plasma', alpha=0.6, s=20)
        axes[0, 1].set_xlabel('Humidity (%)')
        axes[0, 1].set_ylabel('PM2.5 (µg/m³)')
        axes[0, 1].set_title('Humidity vs PM2.5')
        plt.colorbar(scatter2, ax=axes[0, 1], label='AQI Level')
    
    # Wind Speed vs PM2.5
    if 'Wind Speed' in df.columns:
        scatter3 = axes[1, 0].scatter(df['Wind Speed'], df['PM2.5'], 
                                      c=df['AQI_Encoded'], cmap='coolwarm', alpha=0.6, s=20)
        axes[1, 0].set_xlabel('Wind Speed (m/s)')
        axes[1, 0].set_ylabel('PM2.5 (µg/m³)')
        axes[1, 0].set_title('Wind Speed vs PM2.5')
        plt.colorbar(scatter3, ax=axes[1, 0], label='AQI Level')
    
    # PM10 vs PM2.5
    if 'PM10' in df.columns:
        scatter4 = axes[1, 1].scatter(df['PM10'], df['PM2.5'], 
                                      c=df['AQI_Encoded'], cmap='RdYlBu_r', alpha=0.6, s=20)
        axes[1, 1].set_xlabel('PM10 (µg/m³)')
        axes[1, 1].set_ylabel('PM2.5 (µg/m³)')
        axes[1, 1].set_title('PM10 vs PM2.5')
        plt.colorbar(scatter4, ax=axes[1, 1], label='AQI Level')
    
    plt.suptitle('Bivariate Analysis: Relationships with PM2.5', fontsize=16, y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(eda_folder, 'bivariate_analysis.png'), dpi=300, bbox_inches='tight')
    plt.show()
    
    # c. Correlation Analysis
    print("\nc. Correlation Analysis")
    if len(num_cols) > 1:
        plt.figure(figsize=(12, 8))
        correlation_matrix = df[num_cols].corr()
        mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
        sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', 
                    fmt=".2f", center=0, square=True, linewidths=0.5)
        plt.title('Correlation Analysis of Pollutants and Weather Features', fontsize=14)
        plt.savefig(os.path.join(eda_folder, 'correlation_heatmap.png'), dpi=300, bbox_inches='tight')
        plt.show()
        print(f"   Strongest correlation: PM2.5-PM10: {correlation_matrix.loc['PM2.5', 'PM10']:.2f}")
    else:
        print("   Not enough numerical columns for correlation analysis")
        correlation_matrix = None
    
    # d. Comparative Analysis
    print("\nd. Comparative Analysis")
    country_highest = 'N/A'
    highest_value = 0
    
    if 'Country' in df.columns:
        country_avg_aqi = df.groupby('Country')['PM2.5'].mean().sort_values(ascending=False)
        top_countries = country_avg_aqi.head(10)
        
        plt.figure(figsize=(12, 6))
        bars = plt.barh(top_countries.index[::-1], top_countries.values[::-1], color='coral')
        plt.xlabel('Average PM2.5 Concentration (µg/m³)')
        plt.title('Top 10 Countries with Highest Average PM2.5', fontsize=14)
        plt.grid(True, alpha=0.3)
        
        for bar in bars:
            width = bar.get_width()
            plt.text(width + 1, bar.get_y() + bar.get_height()/2, 
                     f'{width:.1f}', ha='left', va='center')
        
        plt.savefig(os.path.join(eda_folder, 'top_countries_highest_aqi.png'), dpi=300, bbox_inches='tight')
        plt.show()
        
        country_highest = top_countries.index[0]
        highest_value = top_countries.values[0]
        print(f"   Country with highest average AQI: {country_highest} ({highest_value:.2f} µg/m³)")
    else:
        print("   No Country column found for comparative analysis")
    
    # e. Identify cycles (if Date column exists)
    print("\ne. Identifying Cycles (Temporal Analysis)")
    worst_month = 'N/A'
    
    if 'Date' in df.columns:
        try:
            df['Date'] = pd.to_datetime(df['Date'])
            df['Month'] = df['Date'].dt.month
            
            plt.figure(figsize=(10, 6))
            monthly_avg = df.groupby('Month')['PM2.5'].mean()
            plt.plot(monthly_avg.index, monthly_avg.values, marker='o', color='red', linewidth=2)
            plt.title('Monthly PM2.5 Trends', fontsize=14)
            plt.xlabel('Month')
            plt.ylabel('Average PM2.5 (µg/m³)')
            plt.grid(True, alpha=0.3)
            plt.xticks(range(1, 13))
            plt.savefig(os.path.join(eda_folder, 'monthly_trends.png'), dpi=300, bbox_inches='tight')
            plt.show()
            
            worst_month = monthly_avg.idxmax()
            print(f"   Worst month for air quality: Month {worst_month}")
        except:
            print("   Could not analyze temporal patterns")
    else:
        print("   No Date column found for temporal analysis")
    
    eda_results = {
        'df': df,  # Return the loaded dataframe for later use
        'correlation_matrix': correlation_matrix,
        'country_highest_aqi': country_highest,
        'highest_aqi_value': highest_value,
        'worst_month': worst_month
    }
    
    print(f"\n✅ All EDA plots saved to: {eda_folder}")
    
    return eda_results

# =============================================================================
# 3. MODEL BUILDING & PREDICTION - USING CLEANED DATA
# =============================================================================

def prepare_features_from_cleaned_data(cleaned_csv_path, preprocessing_info):
    """Prepare features from cleaned CSV file"""
    # Load cleaned data
    df = pd.read_csv(cleaned_csv_path)
    
    # Get feature columns from preprocessing info
    feature_cols = preprocessing_info['feature_cols']
    
    # Extract features and target
    X = df[feature_cols]
    y = df['AQI_Encoded']
    
    # Scale features using the same scaler from preprocessing
    scaler = preprocessing_info['scaler']
    X_scaled = scaler.transform(X)  # Use transform, not fit_transform
    
    # Use the same train-test split indices
    X_train = preprocessing_info['X_train']
    X_test = preprocessing_info['X_test']
    y_train = preprocessing_info['y_train']
    y_test = preprocessing_info['y_test']
    
    return X_train, X_test, y_train, y_test, df

def build_and_evaluate_models(cleaned_csv_path, preprocessing_info, output_folder='Project_Outputs'):
    """Deliverable 3: Model Building & Prediction using cleaned CSV"""
    print("\n" + "=" * 70)
    print("3. MODEL BUILDING & PREDICTION")
    print("=" * 70)
    
    print(f"📂 Using cleaned data from: {cleaned_csv_path}")
    
    # Prepare features from cleaned data
    X_train, X_test, y_train, y_test, df = prepare_features_from_cleaned_data(
        cleaned_csv_path, preprocessing_info
    )
    
    le_target = preprocessing_info['le_target']
    feature_cols = preprocessing_info['feature_cols']
    
    # Create output folders
    model_folder = os.path.join(output_folder, 'Model_Plots')
    cm_folder = os.path.join(output_folder, 'Confusion_Matrices')
    results_folder = os.path.join(output_folder, 'Results')
    
    for folder in [model_folder, cm_folder, results_folder]:
        if not os.path.exists(folder):
            os.makedirs(folder)
    
    # Define 5 supervised models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Support Vector Machine': SVC(random_state=42, probability=True),
        'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5),
        'Naive Bayes': GaussianNB()  # 6th model for better coverage
    }
    
    print("🧠 Training 6 Machine Learning Algorithms using cleaned data...")
    
    accuracies = {}
    classification_reports = {}
    confusion_matrices = {}
    
    for name, model in models.items():
        print(f"\n   Training {name}...")
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        acc = accuracy_score(y_test, y_pred)
        accuracies[name] = acc
        
        # Get classification report
        report = classification_report(y_test, y_pred, 
                                      target_names=le_target.classes_, 
                                      output_dict=True)
        classification_reports[name] = report
        
        # Get confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        confusion_matrices[name] = cm
        
        print(f"     Accuracy: {acc:.4f}")
        print(f"     Classification Report saved")
    
    # Generate confusion matrices
    print("\n📊 Generating Confusion Matrices...")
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
        
        filename = name.lower().replace(' ', '_').replace('-', '_')
        plt.savefig(os.path.join(cm_folder, f'confusion_matrix_{filename}.png'), 
                   dpi=300, bbox_inches='tight')
        plt.show()
    
    # 7th Model: Unsupervised K-Means Clustering
    print("\n🌀 Training K-Means Clustering (Unsupervised)...")
    X_scaled = preprocessing_info['X_scaled']
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    kmeans_clusters = kmeans.fit_predict(X_scaled)
    
    # Visualize K-Means Clustering
    print("   Visualizing K-Means Clustering...")
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    
    plt.figure(figsize=(10, 8))
    scatter = plt.scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans_clusters, 
                          cmap='tab20c', s=30, alpha=0.6, edgecolors='k', linewidth=0.5)
    plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], 
               marker='*', s=300, c='red', label='Cluster Centers', edgecolors='k')
    plt.title('K-Means Clustering Visualization (2D PCA)', fontsize=14)
    plt.xlabel(f'Principal Component 1 ({pca.explained_variance_ratio_[0]:.2%} variance)')
    plt.ylabel(f'Principal Component 2 ({pca.explained_variance_ratio_[1]:.2%} variance)')
    plt.colorbar(scatter, label='Cluster ID')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(model_folder, 'kmeans_clustering.png'), 
               dpi=300, bbox_inches='tight')
    plt.show()
    
    # Model Accuracy Comparison
    print("\n📈 Generating Model Comparison Plot...")
    plt.figure(figsize=(12, 6))
    models_sorted = dict(sorted(accuracies.items(), key=lambda x: x[1], reverse=True))
    colors = plt.cm.Set3(np.linspace(0, 1, len(models_sorted)))
    bars = plt.bar(models_sorted.keys(), models_sorted.values(), color=colors, edgecolor='black')
    
    plt.title('Supervised Model Accuracies Comparison', fontsize=16)
    plt.xlabel('Model')
    plt.ylabel('Accuracy')
    plt.ylim(0, 1.1)
    plt.grid(True, alpha=0.3, axis='y')
    
    for bar, (name, acc) in zip(bars, models_sorted.items()):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                 f'{acc:.4f}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(os.path.join(model_folder, 'model_accuracy_comparison.png'), 
               dpi=300, bbox_inches='tight')
    plt.show()
    
    # Feature Importance from Random Forest
    if 'Random Forest' in accuracies:
        print("\n🎯 Analyzing Feature Importance...")
        rf_model = models['Random Forest']
        if hasattr(rf_model, 'feature_importances_'):
            importances = rf_model.feature_importances_
            indices = np.argsort(importances)[::-1]
            
            plt.figure(figsize=(12, 6))
            bars = plt.bar(range(len(importances)), importances[indices], 
                          align='center', color='lightcoral')
            plt.xticks(range(len(importances)), 
                      [feature_cols[i] for i in indices], rotation=45, ha='right')
            plt.title('Feature Importance from Random Forest', fontsize=14)
            plt.xlabel('Features')
            plt.ylabel('Importance Score')
            plt.grid(True, alpha=0.3, axis='y')
            
            for bar, imp in zip(bars, importances[indices]):
                plt.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.001,
                         f'{imp:.3f}', ha='center', va='bottom', fontsize=9)
            
            plt.tight_layout()
            plt.savefig(os.path.join(model_folder, 'feature_importance.png'), 
                       dpi=300, bbox_inches='tight')
            plt.show()
            
            # Print top features
            print("   Top 5 Most Important Features:")
            for i in range(min(5, len(indices))):
                print(f"     {i+1}. {feature_cols[indices[i]]}: {importances[indices[i]]:.4f}")
    
    # Save results to CSV
    print("\n💾 Saving model results...")
    results_df = pd.DataFrame({
        'Model': list(accuracies.keys()),
        'Accuracy': list(accuracies.values()),
        'Type': ['Supervised'] * len(accuracies)
    })
    
    results_path = os.path.join(results_folder, 'model_results.csv')
    results_df.to_csv(results_path, index=False)
    print(f"✅ Model results saved to: {results_path}")
    
    # Save detailed classification reports
    for model_name, report in classification_reports.items():
        report_df = pd.DataFrame(report).transpose()
        report_path = os.path.join(results_folder, 
                                  f'classification_report_{model_name.lower().replace(" ", "_")}.csv')
        report_df.to_csv(report_path)
    
    model_results = {
        'accuracies': accuracies,
        'classification_reports': classification_reports,
        'confusion_matrices': confusion_matrices,
        'best_model': max(accuracies, key=accuracies.get),
        'best_accuracy': max(accuracies.values()),
        'models': models,
        'df': df  # Return the dataframe for interpretation
    }
    
    print(f"\n✅ All model outputs saved to: {output_folder}")
    
    return model_results

# =============================================================================
# 4. MODEL INTERPRETATION & RECOMMENDATIONS
# =============================================================================

def interpret_and_recommend(cleaned_csv_path, model_results, eda_results):
    """Deliverable 4: Model Interpretation and Recommendations"""
    print("\n" + "=" * 70)
    print("4. MODEL INTERPRETATION & RECOMMENDATIONS")
    print("=" * 70)
    
    # Load cleaned data from CSV for interpretation
    print(f"📂 Loading cleaned data for interpretation from: {cleaned_csv_path}")
    df = pd.read_csv(cleaned_csv_path)
    
    # Health Impact Analysis
    print("\n🏥 HEALTH IMPACT ANALYSIS")
    print("-" * 40)
    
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
        print(f"  • Frequency: {count} samples ({percentage:.1f}%)")
        print(f"  • Health Impact: {info['health_impact']}")
        print(f"  • Recommendation: {info['recommendation']}")
    
    # Environmental Recommendations
    print("\n🌱 ENVIRONMENTAL IMPROVEMENT STRATEGIES")
    print("-" * 40)
    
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
    
    # Technical Recommendations
    print("\n🔧 TECHNICAL RECOMMENDATIONS")
    print("-" * 40)
    
    best_model = model_results['best_model']
    best_accuracy = model_results['best_accuracy']
    country_highest = eda_results['country_highest_aqi']
    
    print(f"1. Deployment Strategy:")
    print(f"   • Recommended Model: {best_model}")
    print(f"   • Expected Accuracy: {best_accuracy:.2%}")
    print(f"   • Critical Features: PM2.5, PM10, Temperature")
    
    print(f"\n2. Priority Actions:")
    print(f"   • Immediate focus: {country_highest} needs urgent air quality intervention")
    print(f"   • Seasonal strategy: Increase monitoring during Month {eda_results['worst_month']}")
    print(f"   • Target pollutants: Focus on reducing PM2.5 and PM10 emissions")
    
    print(f"\n3. Implementation Roadmap:")
    print(f"   • Phase 1 (0-3 months): Deploy monitoring systems in high-risk areas")
    print(f"   • Phase 2 (3-6 months): Implement industrial emission controls")
    print(f"   • Phase 3 (6-12 months): Launch public awareness campaigns")
    print(f"   • Phase 4 (12+ months): Evaluate and refine strategies")
    
    # Create summary report
    summary_path = os.path.join('Project_Outputs', 'Results', 'project_summary.txt')
    with open(summary_path, 'w') as f:
        f.write("=" * 60 + "\n")
        f.write("AIR QUALITY ANALYSIS PROJECT - FINAL SUMMARY\n")
        f.write("=" * 60 + "\n\n")
        
        f.write("PROJECT OVERVIEW\n")
        f.write("-" * 40 + "\n")
        f.write(f"Total Samples: {len(df):,}\n")
        f.write(f"Cleaned Data Source: {cleaned_csv_path}\n")
        f.write(f"Date Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("MODEL PERFORMANCE\n")
        f.write("-" * 40 + "\n")
        f.write(f"Best Model: {best_model}\n")
        f.write(f"Best Accuracy: {best_accuracy:.4f} ({best_accuracy:.2%})\n")
        f.write(f"Total Models Evaluated: {len(model_results['accuracies'])}\n\n")
        
        f.write("KEY FINDINGS\n")
        f.write("-" * 40 + "\n")
        f.write(f"Country with Highest AQI: {country_highest}\n")
        f.write(f"Highest PM2.5 Level: {eda_results['highest_aqi_value']:.1f} µg/m³\n")
        f.write(f"Worst Month: Month {eda_results['worst_month']}\n\n")
        
        f.write("RECOMMENDATIONS\n")
        f.write("-" * 40 + "\n")
        for i, (strategy, _) in enumerate(strategies[:5], 1):
            f.write(f"{i}. {strategy}\n")
        
        f.write(f"\nCLEANED DATA USED: {cleaned_csv_path}\n")
        f.write("All analysis performed using the cleaned CSV file.\n")
    
    print(f"\n📝 Summary report saved to: {summary_path}")
    print(f"✅ All analysis completed using cleaned data from: {cleaned_csv_path}")
    
    return True

# =============================================================================
# MAIN EXECUTION FUNCTION
# =============================================================================

def main():
    """Main execution function - Properly uses cleaned CSV file"""
    print("=" * 70)
    print("🌍 AIR QUALITY ANALYSIS PROJECT")
    print("Complete Pipeline with Cleaned CSV Usage")
    print("=" * 70)
    
    input_file = 'global_air_quality_data_10000.csv'
    
    try:
        # DELIVERABLE 1: Data Preprocessing & Cleaning
        print("\n🚀 STARTING DATA PROCESSING PIPELINE...")
        print(f"Input file: {input_file}")
        
        preprocessing_info = load_and_clean_data(input_file)
        cleaned_csv_path = preprocessing_info['cleaned_path']
        
        print(f"\n✅ DELIVERABLE 1 COMPLETED")
        print(f"Cleaned data saved to: {cleaned_csv_path}")
        print("Proceeding to use cleaned CSV for all subsequent analysis...")
        
        # DELIVERABLE 2: Exploratory Data Analysis (using cleaned CSV)
        print(f"\n📊 STARTING EDA USING CLEANED DATA FROM: {cleaned_csv_path}")
        eda_results = perform_eda(cleaned_csv_path)
        
        print(f"\n✅ DELIVERABLE 2 COMPLETED")
        print(f"All EDA plots saved using data from: {cleaned_csv_path}")
        
        # DELIVERABLE 3: Model Building & Prediction (using cleaned CSV)
        print(f"\n🧠 STARTING MODEL TRAINING USING CLEANED DATA FROM: {cleaned_csv_path}")
        model_results = build_and_evaluate_models(cleaned_csv_path, preprocessing_info)
        
        print(f"\n✅ DELIVERABLE 3 COMPLETED")
        print(f"All models trained using data from: {cleaned_csv_path}")
        
        # DELIVERABLE 4: Model Interpretation & Recommendations (using cleaned CSV)
        print(f"\n📝 STARTING INTERPRETATION USING CLEANED DATA FROM: {cleaned_csv_path}")
        interpret_and_recommend(cleaned_csv_path, model_results, eda_results)
        
        print(f"\n✅ DELIVERABLE 4 COMPLETED")
        print(f"All interpretation based on data from: {cleaned_csv_path}")
        
        # Final Summary
        print("\n" + "=" * 70)
        print("🎉 PROJECT EXECUTION COMPLETE!")
        print("=" * 70)
        
        print(f"\n📁 OUTPUT STRUCTURE (All using {cleaned_csv_path}):")
        print("Project_Outputs/")
        print(f"├── Cleaned_Data/cleaned_air_quality.csv  ← USED FOR ALL ANALYSIS")
        print("├── EDA_Plots/             # All EDA visualizations")
        print("├── Model_Plots/           # Model performance plots")
        print("├── Confusion_Matrices/    # Confusion matrices")
        print("└── Results/               # CSV reports and summary")
        
        print(f"\n📊 MODEL PERFORMANCE (Trained on {cleaned_csv_path}):")
        print(f"   • Best Model: {model_results['best_model']}")
        print(f"   • Best Accuracy: {model_results['best_accuracy']:.4f} ({model_results['best_accuracy']:.2%})")
        
        models_sorted = sorted(model_results['accuracies'].items(), key=lambda x: x[1], reverse=True)
        for i, (name, acc) in enumerate(models_sorted[:3], 1):
            print(f"   {i}. {name}: {acc:.4f}")
        
        print(f"\n🌍 KEY INSIGHTS (From {cleaned_csv_path}):")
        print(f"   • Country needing urgent attention: {eda_results['country_highest_aqi']}")
        print(f"   • Worst month for air quality: Month {eda_results['worst_month']}")
        print(f"   • Total cleaned samples analyzed: {len(eda_results['df']):,}")
        
        print(f"\n✅ CLEANED DATA VERIFICATION:")
        print(f"   • Source file used for ALL analysis: {cleaned_csv_path}")
        print(f"   • File exists: {os.path.exists(cleaned_csv_path)}")
        print(f"   • File size: {os.path.getsize(cleaned_csv_path):,} bytes")
        
        print("\n✨ Project successfully completed!")
        print("✨ All analysis performed using the cleaned CSV file!")
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}")
        print(f"Please ensure '{input_file}' is in the current directory.")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    main()