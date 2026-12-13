"""
Complete and precise project pipeline for Global Air Quality CCP.

Outputs:
 - air_quality_complete_outputs/
    - plots/
    - models/
    - tables/ (CSV metrics, feature importances)
    - report.md (auto-generated summary)
    - preprocessed_data.csv

Notes:
 - Expects dataset at global_air_quality_data_10000.csv
 - Requires: pandas, numpy, matplotlib, seaborn, scikit-learn, joblib
"""

import os
import warnings
warnings.filterwarnings("ignore")
RANDOM_STATE = 42

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.model_selection import train_test_split, cross_val_score, RandomizedSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.feature_selection import mutual_info_regression
from sklearn.inspection import permutation_importance
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, classification_report, accuracy_score
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, RandomForestClassifier
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR, SVC
from sklearn.linear_model import LogisticRegression
import joblib

# ---------- Paths ----------
DATA_PATH = "global_air_quality_data_10000.csv"  # Update this path as needed
OUT_DIR = "air_quality_complete_outputs"
PLOTS_DIR = os.path.join(OUT_DIR, "plots")
MODELS_DIR = os.path.join(OUT_DIR, "models")
TABLES_DIR = os.path.join(OUT_DIR, "tables")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(TABLES_DIR, exist_ok=True)

# ---------- Helpers ----------
def load_data(path=DATA_PATH):
    """Load dataset with error handling"""
    try:
        df = pd.read_csv(path)
        print(f"Loaded {path} with shape {df.shape}")
        return df
    except FileNotFoundError:
        print(f"File {path} not found. Creating sample data for testing...")
        # Create sample data for testing
        return create_sample_data()

def create_sample_data():
    """Create sample data if file not found"""
    np.random.seed(RANDOM_STATE)
    n_samples = 1000
    
    cities = ['New York', 'London', 'Tokyo', 'Paris', 'Beijing', 'Delhi', 'Mumbai', 'Sydney']
    countries = ['USA', 'UK', 'Japan', 'France', 'China', 'India', 'India', 'Australia']
    
    data = {
        'City': np.random.choice(cities, n_samples),
        'Country': np.random.choice(countries, n_samples),
        'Date': pd.date_range('2023-01-01', periods=n_samples, freq='D').strftime('%Y-%m-%d'),
        'PM2.5': np.random.lognormal(3, 1, n_samples),
        'PM10': np.random.lognormal(4, 1, n_samples),
        'NO2': np.random.lognormal(2.5, 0.8, n_samples),
        'SO2': np.random.lognormal(1.5, 0.7, n_samples),
        'CO': np.random.lognormal(0.5, 0.5, n_samples),
        'O3': np.random.lognormal(3.5, 0.8, n_samples),
        'Temperature': np.random.normal(20, 10, n_samples),
        'Humidity': np.random.normal(60, 20, n_samples),
        'Wind Speed': np.random.lognormal(1.5, 0.5, n_samples)
    }
    
    # Add some missing values
    for col in ['PM2.5', 'PM10', 'NO2']:
        mask = np.random.random(n_samples) < 0.05
        data[col][mask] = np.nan
    
    return pd.DataFrame(data)

def standardize_column_names(df):
    """Standardize column names to canonical format"""
    column_mapping = {}
    
    for col in df.columns:
        col_lower = col.strip().lower().replace(' ', '_').replace('-', '_').replace('.', '_')
        
        if 'pm2' in col_lower:
            column_mapping[col] = 'PM2.5'
        elif 'pm10' in col_lower:
            column_mapping[col] = 'PM10'
        elif 'no2' in col_lower:
            column_mapping[col] = 'NO2'
        elif 'so2' in col_lower:
            column_mapping[col] = 'SO2'
        elif col_lower == 'co':
            column_mapping[col] = 'CO'
        elif 'o3' in col_lower or 'ozone' in col_lower:
            column_mapping[col] = 'O3'
        elif 'temp' in col_lower:
            column_mapping[col] = 'Temperature'
        elif 'humid' in col_lower:
            column_mapping[col] = 'Humidity'
        elif 'wind' in col_lower:
            column_mapping[col] = 'Wind_Speed'
        elif 'city' in col_lower:
            column_mapping[col] = 'City'
        elif 'country' in col_lower:
            column_mapping[col] = 'Country'
        elif 'date' in col_lower:
            column_mapping[col] = 'Date'
    
    return df.rename(columns=column_mapping)

def parse_and_engineer_dates(df, date_col="Date"):
    """Parse dates and create temporal features"""
    if date_col in df.columns:
        df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        df["year"] = df[date_col].dt.year
        df["month"] = df[date_col].dt.month
        df["day"] = df[date_col].dt.day
        df["dayofweek"] = df[date_col].dt.dayofweek
        df["is_weekend"] = df["dayofweek"].isin([5, 6]).astype(int)
    return df

def clean_numeric_columns(df):
    """Clean and convert numeric columns"""
    numeric_columns = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind_Speed']
    
    for col in numeric_columns:
        if col in df.columns:
            # Convert to string first to handle any non-numeric values
            df[col] = pd.to_numeric(df[col], errors='coerce')
    
    return df

def handle_missing_values(df):
    """Handle missing values in the dataset"""
    # Separate numeric and categorical columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    # Impute numeric columns with median
    if numeric_cols:
        numeric_imputer = SimpleImputer(strategy='median')
        df[numeric_cols] = numeric_imputer.fit_transform(df[numeric_cols])
    
    # Impute categorical columns with mode
    for col in categorical_cols:
        if col in df.columns and df[col].isnull().any():
            df[col].fillna(df[col].mode()[0] if not df[col].mode().empty else 'Unknown', inplace=True)
    
    return df

def summarize_missingness(df):
    """Summarize missing values in dataset"""
    missing_info = pd.DataFrame({
        'column': df.columns,
        'dtype': df.dtypes.astype(str),
        'missing_count': df.isnull().sum(),
        'missing_pct': (df.isnull().mean() * 100).round(2)
    }).sort_values('missing_pct', ascending=False)
    
    missing_info.to_csv(os.path.join(TABLES_DIR, "missingness_summary.csv"), index=False)
    return missing_info

def detect_outliers_iqr(df, column):
    """Detect outliers using IQR method"""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return lower_bound, upper_bound

def winsorize_outliers(df, columns):
    """Winsorize outliers in specified columns"""
    df_clean = df.copy()
    for col in columns:
        if col in df_clean.columns:
            lower, upper = detect_outliers_iqr(df_clean, col)
            df_clean[col] = np.clip(df_clean[col], lower, upper)
    return df_clean

def aqi_category_from_pm25(pm25):
    """Convert PM2.5 to AQI category"""
    if pm25 <= 12.0:
        return "Good"
    elif pm25 <= 35.4:
        return "Moderate"
    elif pm25 <= 55.4:
        return "Unhealthy for Sensitive"
    elif pm25 <= 150.4:
        return "Unhealthy"
    else:
        return "Hazardous"

def basic_eda_plots(df, numeric_cols, outdir=PLOTS_DIR):
    """Create basic EDA plots"""
    # Distribution plots for numeric columns
    for col in numeric_cols[:8]:  # Limit to first 8 columns to avoid too many plots
        plt.figure(figsize=(12, 4))
        
        plt.subplot(1, 2, 1)
        sns.histplot(df[col].dropna(), kde=True)
        plt.title(f'Distribution of {col}')
        
        plt.subplot(1, 2, 2)
        sns.boxplot(y=df[col].dropna())
        plt.title(f'Boxplot of {col}')
        
        plt.tight_layout()
        plt.savefig(os.path.join(outdir, f"{col}_distribution.png"), dpi=300, bbox_inches='tight')
        plt.close()
    
    # Correlation heatmap
    plt.figure(figsize=(12, 10))
    correlation_matrix = df[numeric_cols].corr()
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, mask=mask, annot=True, fmt=".2f", cmap="coolwarm", center=0,
                square=True, cbar_kws={"shrink": .8})
    plt.title("Correlation Matrix of Numerical Features")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "correlation_heatmap.png"), dpi=300, bbox_inches='tight')
    plt.close()

def prepare_model_data(df):
    """Prepare features and targets for modeling"""
    # Feature candidates
    feature_candidates = [
        'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 
        'Humidity', 'Wind_Speed', 'year', 'month', 'day', 
        'dayofweek', 'is_weekend'
    ]
    
    # Select available features
    available_features = [col for col in feature_candidates if col in df.columns]
    X = df[available_features].copy()
    
    # Regression target
    y_reg = df['PM2.5'].copy()
    
    # Classification target
    y_clf = df['PM2.5'].apply(aqi_category_from_pm25)
    
    print(f"Features for modeling: {available_features}")
    print(f"Regression target shape: {y_reg.shape}")
    print(f"Classification target distribution:\n{y_clf.value_counts()}")
    
    return X, y_reg, y_clf

def feature_selection_mutual_info(X, y, k=10):
    """Select features using mutual information"""
    # Remove constant columns
    X_clean = X.loc[:, X.nunique() > 1]
    
    # Handle remaining missing values if any
    X_filled = X_clean.fillna(X_clean.median())
    y_filled = y.fillna(y.median())
    
    # Calculate mutual information
    mi_scores = mutual_info_regression(X_filled, y_filled, random_state=RANDOM_STATE)
    mi_series = pd.Series(mi_scores, index=X_clean.columns).sort_values(ascending=False)
    
    # Save results
    mi_series.to_csv(os.path.join(TABLES_DIR, "mutual_info_scores.csv"))
    
    # Select top k features
    selected_features = mi_series.head(k).index.tolist()
    
    print(f"Selected {len(selected_features)} features based on mutual information")
    print("Top features:", selected_features)
    
    return selected_features, mi_series

def build_preprocessor(numeric_features):
    """Build preprocessing pipeline for numeric features"""
    numeric_pipeline = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', RobustScaler())
    ])
    
    preprocessor = ColumnTransformer(transformers=[
        ('num', numeric_pipeline, numeric_features)
    ])
    
    return preprocessor

def evaluate_regression_model(model, X, y, cv=5):
    """Evaluate regression model using cross-validation"""
    scoring_metrics = {
        'neg_mean_absolute_error': 'neg_mean_absolute_error',
        'neg_mean_squared_error': 'neg_mean_squared_error', 
        'r2': 'r2'
    }
    
    cv_results = {}
    for metric_name, scorer in scoring_metrics.items():
        scores = cross_val_score(model, X, y, cv=cv, scoring=scorer, n_jobs=-1)
        if 'neg' in metric_name:
            scores = -scores  # Convert back to positive
            cv_results[metric_name.replace('neg_', '')] = scores.mean()
        else:
            cv_results[metric_name] = scores.mean()
    
    cv_results['RMSE'] = np.sqrt(cv_results['mean_squared_error'])
    
    return cv_results

def run_regression_models(X, y, outdir=OUT_DIR):
    """Run and compare multiple regression models"""
    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )
    
    # Define models
    models = {
        'LinearRegression': LinearRegression(),
        'Ridge': Ridge(alpha=1.0, random_state=RANDOM_STATE),
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=RANDOM_STATE, n_jobs=-1),
        'GradientBoosting': GradientBoostingRegressor(n_estimators=100, random_state=RANDOM_STATE),
        'KNN': KNeighborsRegressor(n_neighbors=5),
        'SVR': SVR()
    }
    
    results = []
    
    for name, model in models.items():
        print(f"Training {name}...")
        
        # Create pipeline
        pipeline = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('model', model)
        ])
        
        # Cross-validation evaluation
        cv_metrics = evaluate_regression_model(pipeline, X_train, y_train, cv=5)
        
        # Train on full training set
        pipeline.fit(X_train, y_train)
        
        # Test set evaluation
        y_pred = pipeline.predict(X_test)
        test_mae = mean_absolute_error(y_test, y_pred)
        test_rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        test_r2 = r2_score(y_test, y_pred)
        
        # Store results
        model_results = {
            'model': name,
            'cv_mae': cv_metrics['mean_absolute_error'],
            'cv_rmse': cv_metrics['RMSE'],
            'cv_r2': cv_metrics['r2'],
            'test_mae': test_mae,
            'test_rmse': test_rmse,
            'test_r2': test_r2
        }
        
        results.append(model_results)
        
        # Save model
        joblib.dump(pipeline, os.path.join(MODELS_DIR, f"{name}_pipeline.joblib"))
        
        # Save predictions
        pred_df = pd.DataFrame({
            'actual': y_test,
            'predicted': y_pred
        })
        pred_df.to_csv(os.path.join(TABLES_DIR, f"{name}_predictions.csv"), index=False)
    
    # Create results dataframe
    results_df = pd.DataFrame(results).sort_values('test_rmse')
    results_df.to_csv(os.path.join(TABLES_DIR, "regression_results.csv"), index=False)
    
    return results_df, X_test, y_test

def run_classification_models(X, y_clf, outdir=OUT_DIR):
    """Run and compare classification models"""
    # Encode target variable
    from sklearn.preprocessing import LabelEncoder
    le = LabelEncoder()
    y_encoded = le.fit_transform(y_clf)
    class_names = le.classes_
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=RANDOM_STATE, stratify=y_encoded
    )
    
    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)
    
    # Define classifiers
    classifiers = {
        'LogisticRegression': LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=RANDOM_STATE, n_jobs=-1),
        'SVC': SVC(random_state=RANDOM_STATE, probability=True)
    }
    
    results = []
    
    for name, clf in classifiers.items():
        print(f"Training {name}...")
        
        # Create pipeline
        pipeline = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', clf)
        ])
        
        # Train model
        pipeline.fit(X_train, y_train)
        
        # Evaluate
        y_pred = pipeline.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Store results
        results.append({
            'model': name,
            'accuracy': accuracy
        })
        
        # Save model
        joblib.dump(pipeline, os.path.join(MODELS_DIR, f"{name}_classifier.joblib"))
        
        # Save classification report
        report = classification_report(y_test, y_pred, target_names=class_names, output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        report_df.to_csv(os.path.join(TABLES_DIR, f"{name}_classification_report.csv"))
        
        # Plot confusion matrix
        plt.figure(figsize=(8, 6))
        ConfusionMatrixDisplay.from_estimator(pipeline, X_test, y_test, display_labels=class_names, cmap='Blues')
        plt.title(f'Confusion Matrix - {name}')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, f"{name}_confusion_matrix.png"), dpi=300, bbox_inches='tight')
        plt.close()
    
    # Save results
    results_df = pd.DataFrame(results).sort_values('accuracy', ascending=False)
    results_df.to_csv(os.path.join(TABLES_DIR, "classification_results.csv"), index=False)
    
    return results_df

def generate_report(summary, outpath=os.path.join(OUT_DIR, "report.md")):
    """Generate markdown report"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    report_content = f"""# Global Air Quality Analysis - Project Report

**Generated:** {now}

## Project Overview
This report summarizes the analysis of global air quality data using machine learning models to predict PM2.5 levels and AQI categories.

## Dataset Summary
{summary.get('dataset_info', '')}

## Key Findings

### Regression Models (PM2.5 Prediction)
The following models were evaluated for predicting PM2.5 levels:

{summary.get('regression_summary', '')}

### Classification Models (AQI Category Prediction)
The following models were evaluated for predicting AQI categories:

{summary.get('classification_summary', '')}

## Feature Importance
Top features influencing PM2.5 predictions based on mutual information:
{summary.get('top_features', '')}

## Output Files
- **Models**: Saved in `models/` directory
- **Plots**: Visualizations in `plots/` directory  
- **Tables**: Results and metrics in `tables/` directory
- **Processed Data**: `preprocessed_data.csv`

## Recommendations
1. Monitor key pollutants (PM10, NO2, O3) for air quality management
2. Consider seasonal patterns in pollution levels
3. Implement the best-performing model for real-time AQI prediction

---
*This report was automatically generated by the Air Quality Analysis Pipeline*
"""
    
    with open(outpath, 'w') as f:
        f.write(report_content)
    
    print(f"Report generated: {outpath}")

# ---------- Main Pipeline ----------
def main():
    print("Starting Global Air Quality Analysis Pipeline...")
    
    # Step 1: Load and prepare data
    print("\n1. Loading and preparing data...")
    df = load_data()
    df = standardize_column_names(df)
    df = parse_and_engineer_dates(df)
    df = clean_numeric_columns(df)
    
    # Step 2: Handle missing values
    print("\n2. Handling missing values...")
    missing_summary = summarize_missingness(df)
    df = handle_missing_values(df)
    
    # Step 3: Handle outliers
    print("\n3. Handling outliers...")
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    df = winsorize_outliers(df, numeric_cols)
    
    # Step 4: EDA and visualization
    print("\n4. Performing exploratory data analysis...")
    basic_eda_plots(df, numeric_cols)
    
    # Step 5: Prepare modeling data
    print("\n5. Preparing data for modeling...")
    X, y_reg, y_clf = prepare_model_data(df)
    
    # Step 6: Feature selection
    print("\n6. Performing feature selection...")
    selected_features, mi_scores = feature_selection_mutual_info(X, y_reg)
    X_selected = X[selected_features]
    
    # Step 7: Regression modeling
    print("\n7. Training regression models...")
    reg_results, X_test, y_test = run_regression_models(X_selected, y_reg)
    
    # Step 8: Classification modeling
    print("\n8. Training classification models...")
    clf_results = run_classification_models(X_selected, y_clf)
    
    # Step 9: Save processed data
    df.to_csv(os.path.join(OUT_DIR, "preprocessed_data.csv"), index=False)
    
    # Step 10: Generate report
    print("\n9. Generating final report...")
    summary = {
        'dataset_info': f"- Original shape: {df.shape}\n- Features used: {len(selected_features)}",
        'regression_summary': reg_results.to_markdown(index=False),
        'classification_summary': clf_results.to_markdown(index=False),
        'top_features': "\n".join([f"- {feat}: {score:.3f}" for feat, score in mi_scores.head().items()])
    }
    generate_report(summary)
    
    print("\n" + "="*50)
    print("Pipeline completed successfully!")
    print(f"All outputs saved in: {OUT_DIR}")
    print("="*50)

if __name__ == "__main__":
    main()