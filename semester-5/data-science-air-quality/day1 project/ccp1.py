"""
Complete and precise project pipeline for Global Air Quality CCP with training, interactive, and batch prediction modes.

Modes:
1. Training mode: Trains models and saves them
2. Interactive prediction: User inputs values manually
3. Batch prediction: Predict from Excel/CSV files
4. Export predictions: Save predictions to Excel

Outputs:
 - air_quality_complete_outputs/
    - plots/
    - models/
    - tables/ (CSV metrics, feature importances)
    - predictions/ (batch prediction outputs)
    - report.md (auto-generated summary)
    - preprocessed_data.csv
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
import json
from pathlib import Path

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, RobustScaler, LabelEncoder
from sklearn.model_selection import train_test_split, cross_val_score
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
PREDICTIONS_DIR = os.path.join(OUT_DIR, "predictions")
METADATA_FILE = os.path.join(OUT_DIR, "model_metadata.json")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(TABLES_DIR, exist_ok=True)
os.makedirs(PREDICTIONS_DIR, exist_ok=True)

# ---------- Global Variables ----------
selected_features = None
le = None  # Label encoder for classification
model_metadata = {}

# ---------- Helper Functions ----------
def load_data(path=DATA_PATH):
    """Load dataset with error handling"""
    try:
        # Try to load based on file extension
        if path.endswith('.csv'):
            df = pd.read_csv(path)
        elif path.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(path)
        else:
            # Try CSV first, then Excel
            try:
                df = pd.read_csv(path)
            except:
                df = pd.read_excel(path)
        
        print(f"Loaded {path} with shape {df.shape}")
        return df
    except FileNotFoundError:
        print(f"File {path} not found. Creating sample data for testing...")
        # Create sample data for testing
        return create_sample_data()
    except Exception as e:
        print(f"Error loading {path}: {e}")
        print("Creating sample data for testing...")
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
        'Wind_Speed': np.random.lognormal(1.5, 0.5, n_samples)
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


# ---------- Plotting helper functions ----------
def save_plot(fig, filename):
    """Save matplotlib figure to the plots directory."""
    path = os.path.join(PLOTS_DIR, filename)
    try:
        fig.tight_layout()
    except Exception:
        pass
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"  Saved plot: {path}")


def plot_feature_distributions(df, features=None, bins=30):
    """Plot histograms for numeric features (grid) and save to file."""
    if features is None:
        features = df.select_dtypes(include=[np.number]).columns.tolist()
    if not features:
        print("No numeric features to plot.")
        return None

    n = len(features)
    cols = 3
    rows = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(cols*4, rows*3))
    axes = axes.flatten()

    for i, feat in enumerate(features):
        sns.histplot(df[feat].dropna(), bins=bins, ax=axes[i], kde=True)
        axes[i].set_title(feat)

    # Remove unused axes
    for j in range(i+1, len(axes)):
        fig.delaxes(axes[j])

    filename = f"feature_distributions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    save_plot(fig, filename)
    return filename


def plot_correlation_matrix(df, features=None):
    """Plot correlation heatmap for numeric features."""
    if features is None:
        features = df.select_dtypes(include=[np.number]).columns.tolist()
    if not features:
        print("No numeric features for correlation matrix.")
        return None

    corr = df[features].corr()
    fig, ax = plt.subplots(figsize=(max(6, len(features)*0.4), max(6, len(features)*0.4)))
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax)
    ax.set_title('Correlation matrix')

    filename = f"correlation_matrix_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    save_plot(fig, filename)
    return filename


def plot_feature_importances_from_model(pipeline, feature_names, top_n=20, model_name='model'):
    """Plot feature importances for a trained pipeline if available."""
    try:
        model = None
        if hasattr(pipeline, 'named_steps'):
            model = pipeline.named_steps.get('model')
        else:
            model = pipeline

        importances = None
        if hasattr(model, 'feature_importances_'):
            importances = np.array(model.feature_importances_)
        elif hasattr(model, 'coef_'):
            coef = np.array(model.coef_)
            # For multioutput/ multiclass, sum absolute coefficients
            if coef.ndim > 1:
                importances = np.sum(np.abs(coef), axis=0)
            else:
                importances = np.abs(coef)

        if importances is None:
            print("Model does not expose feature importances or coefficients.")
            return None

        # Map to feature names
        fi = pd.Series(importances, index=feature_names)
        fi = fi.sort_values(ascending=False).head(top_n)

        fig, ax = plt.subplots(figsize=(8, max(4, len(fi)*0.3)))
        sns.barplot(x=fi.values, y=fi.index, ax=ax)
        ax.set_title(f'Feature importances: {model_name}')

        filename = f"feature_importances_{model_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        save_plot(fig, filename)
        return filename
    except Exception as e:
        print(f"Error plotting feature importances: {e}")
        return None


def plot_predictions_vs_actual(y_true, y_pred, model_name='model'):
    """Scatter plot of predicted vs actual values with identity line."""
    try:
        fig, ax = plt.subplots(figsize=(6,6))
        ax.scatter(y_true, y_pred, alpha=0.6)
        lims = [min(min(y_true), min(y_pred)), max(max(y_true), max(y_pred))]
        ax.plot(lims, lims, '--', color='gray')
        ax.set_xlabel('Actual')
        ax.set_ylabel('Predicted')
        ax.set_title(f'Predicted vs Actual: {model_name}')

        filename = f"predicted_vs_actual_{model_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        save_plot(fig, filename)
        return filename
    except Exception as e:
        print(f"Error plotting predicted vs actual: {e}")
        return None

def train_regression_models(X, y, outdir=OUT_DIR):
    """Train and save regression models"""
    global selected_features, model_metadata
    
    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=RANDOM_STATE
    )
    
    # Define models
    models = {
        'RandomForest': RandomForestRegressor(n_estimators=100, random_state=RANDOM_STATE, n_jobs=-1),
        'LinearRegression': LinearRegression(),
        'Ridge': Ridge(alpha=1.0, random_state=RANDOM_STATE),
        'GradientBoosting': GradientBoostingRegressor(n_estimators=100, random_state=RANDOM_STATE),
    }
    
    results = []
    best_model_name = None
    best_rmse = float('inf')
    
    for name, model in models.items():
        print(f"Training {name}...")
        
        # Create pipeline
        pipeline = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('model', model)
        ])
        
        # Train model
        pipeline.fit(X_train, y_train)
        
        # Evaluate
        y_pred = pipeline.predict(X_test)
        test_mae = mean_absolute_error(y_test, y_pred)
        test_rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        test_r2 = r2_score(y_test, y_pred)
        
        # Store results
        model_results = {
            'model': name,
            'test_mae': test_mae,
            'test_rmse': test_rmse,
            'test_r2': test_r2
        }
        
        results.append(model_results)
        
        # Save model
        model_path = os.path.join(MODELS_DIR, f"{name}_regressor.joblib")
        joblib.dump(pipeline, model_path)
        print(f"  Saved model to {model_path}")
        
        # Update best model
        if test_rmse < best_rmse:
            best_rmse = test_rmse
            best_model_name = name
        
        # Save predictions
        pred_df = pd.DataFrame({
            'actual': y_test,
            'predicted': y_pred
        })
        pred_df.to_csv(os.path.join(TABLES_DIR, f"{name}_predictions.csv"), index=False)
        # Save prediction plot (predicted vs actual)
        try:
            plot_predictions_vs_actual(y_test.values, y_pred, model_name=name)
        except Exception as e:
            print(f"Could not create predicted vs actual plot for {name}: {e}")

        # Save feature importances if available
        try:
            plot_feature_importances_from_model(pipeline, numeric_features, model_name=name)
        except Exception as e:
            print(f"Could not create feature importances plot for {name}: {e}")
    
    # Create results dataframe
    results_df = pd.DataFrame(results).sort_values('test_rmse')
    results_df.to_csv(os.path.join(TABLES_DIR, "regression_results.csv"), index=False)
    
    # Save best model info to metadata
    model_metadata['best_regressor'] = best_model_name
    model_metadata['regression_features'] = selected_features
    model_metadata['regression_performance'] = results_df.to_dict('records')
    
    print(f"\nBest regression model: {best_model_name} (RMSE: {best_rmse:.2f})")
    
    return results_df, best_model_name

def train_classification_models(X, y_clf, outdir=OUT_DIR):
    """Train and save classification models"""
    global le, model_metadata
    
    # Encode target variable
    le = LabelEncoder()
    y_encoded = le.fit_transform(y_clf)
    class_names = le.classes_.tolist()
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded, test_size=0.2, random_state=RANDOM_STATE, stratify=y_encoded
    )
    
    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)
    
    # Define classifiers
    classifiers = {
        'RandomForest': RandomForestClassifier(n_estimators=100, random_state=RANDOM_STATE, n_jobs=-1),
        'LogisticRegression': LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
        'SVC': SVC(random_state=RANDOM_STATE, probability=True)
    }
    
    results = []
    best_model_name = None
    best_accuracy = 0
    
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
        model_path = os.path.join(MODELS_DIR, f"{name}_classifier.joblib")
        joblib.dump(pipeline, model_path)
        print(f"  Saved model to {model_path}")
        
        # Update best model
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_model_name = name
        
        # Save classification report
        report = classification_report(y_test, y_pred, target_names=class_names, output_dict=True)
        report_df = pd.DataFrame(report).transpose()
        report_df.to_csv(os.path.join(TABLES_DIR, f"{name}_classification_report.csv"))
        # Plot confusion matrix
        try:
            fig, ax = plt.subplots(figsize=(6,6))
            ConfusionMatrixDisplay.from_predictions(y_test, y_pred, display_labels=class_names, ax=ax, cmap='Blues')
            ax.set_title(f'Confusion Matrix: {name}')
            filename = f"confusion_matrix_{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            save_plot(fig, filename)
        except Exception as e:
            print(f"Could not create confusion matrix for {name}: {e}")

        # Save feature importances if available
        try:
            plot_feature_importances_from_model(pipeline, numeric_features, model_name=name)
        except Exception as e:
            print(f"Could not create feature importances plot for {name}: {e}")
    
    # Save results
    results_df = pd.DataFrame(results).sort_values('accuracy', ascending=False)
    results_df.to_csv(os.path.join(TABLES_DIR, "classification_results.csv"), index=False)
    
    # Save metadata
    model_metadata['best_classifier'] = best_model_name
    model_metadata['classification_features'] = selected_features
    model_metadata['class_names'] = class_names
    model_metadata['classification_performance'] = results_df.to_dict('records')
    
    print(f"\nBest classification model: {best_model_name} (Accuracy: {best_accuracy:.2%})")
    
    return results_df, best_model_name

def save_metadata():
    """Save model metadata to JSON file"""
    with open(METADATA_FILE, 'w') as f:
        json.dump(model_metadata, f, indent=2)
    print(f"Metadata saved to {METADATA_FILE}")

def load_metadata():
    """Load model metadata"""
    global model_metadata
    if os.path.exists(METADATA_FILE):
        with open(METADATA_FILE, 'r') as f:
            model_metadata = json.load(f)
        return True
    return False

def load_trained_model(model_type='regressor', model_name=None):
    """Load a trained model"""
    if model_name is None:
        # Load best model from metadata
        if model_type == 'regressor':
            model_name = model_metadata.get('best_regressor', 'RandomForest')
        else:
            model_name = model_metadata.get('best_classifier', 'RandomForest')
    
    model_path = os.path.join(MODELS_DIR, f"{model_name}_{'regressor' if model_type == 'regressor' else 'classifier'}.joblib")
    
    if not os.path.exists(model_path):
        print(f"Model not found: {model_path}")
        return None
    
    try:
        model = joblib.load(model_path)
        print(f"Loaded {model_name} model from {model_path}")
        return model
    except Exception as e:
        print(f"Error loading model: {e}")
        return None

def get_user_input(features):
    """Get input values from user for prediction"""
    print("\n" + "="*50)
    print("Enter values for prediction (press Enter for default):")
    print("="*50)
    
    input_values = {}
    default_values = {
        'PM10': 50.0, 'NO2': 20.0, 'SO2': 5.0, 'CO': 1.0, 'O3': 50.0,
        'Temperature': 25.0, 'Humidity': 60.0, 'Wind_Speed': 10.0,
        'year': 2024, 'month': 1, 'day': 15, 'dayofweek': 1, 'is_weekend': 0
    }
    
    for feature in features:
        default = default_values.get(feature, 0.0)
        while True:
            try:
                value = input(f"{feature} (default: {default}): ").strip()
                if value == "":
                    input_values[feature] = default
                    break
                else:
                    input_values[feature] = float(value)
                    break
            except ValueError:
                print("Please enter a valid number")
    
    return pd.DataFrame([input_values])

def predict_pm25():
    """Predict PM2.5 value from user input"""
    global model_metadata
    
    # Load model
    model = load_trained_model('regressor')
    if model is None:
        print("No trained regression model found. Please train the model first.")
        return
    
    # Get features
    features = model_metadata.get('regression_features', [])
    if not features:
        print("No feature information found in metadata.")
        return
    
    # Get user input
    user_data = get_user_input(features)
    
    # Make prediction
    try:
        prediction = model.predict(user_data)[0]
        print(f"\n{'='*50}")
        print(f"PREDICTED PM2.5: {prediction:.2f} μg/m³")
        
        # Convert to AQI category
        category = aqi_category_from_pm25(prediction)
        print(f"AQI CATEGORY: {category}")
        print(f"{'='*50}")
        
        # Provide interpretation
        print("\nInterpretation:")
        if category == "Good":
            print("✅ Air quality is satisfactory, and air pollution poses little or no risk.")
        elif category == "Moderate":
            print("⚠️ Air quality is acceptable. However, there may be a risk for some people.")
        elif category == "Unhealthy for Sensitive":
            print("⚠️ Members of sensitive groups may experience health effects.")
        elif category == "Unhealthy":
            print("❌ Everyone may begin to experience health effects.")
        else:  # Hazardous
            print("🚨 Health warning of emergency conditions.")
        
        return prediction, category
    except Exception as e:
        print(f"Error making prediction: {e}")
        return None

def predict_aqi_category():
    """Predict AQI category directly from user input"""
    global model_metadata, le
    
    # Load model
    model = load_trained_model('classifier')
    if model is None:
        print("No trained classification model found. Please train the model first.")
        return
    
    # Get features
    features = model_metadata.get('classification_features', [])
    if not features:
        print("No feature information found in metadata.")
        return
    
    # Get user input
    user_data = get_user_input(features)
    
    # Make prediction
    try:
        # Get class names
        class_names = model_metadata.get('class_names', [])
        
        # Predict
        prediction_encoded = model.predict(user_data)[0]
        probabilities = model.predict_proba(user_data)[0]
        
        # Decode prediction
        if le is not None:
            prediction = le.inverse_transform([prediction_encoded])[0]
        elif class_names and prediction_encoded < len(class_names):
            prediction = class_names[prediction_encoded]
        else:
            prediction = f"Class_{prediction_encoded}"
        
        print(f"\n{'='*50}")
        print(f"PREDICTED AQI CATEGORY: {prediction}")
        print(f"{'='*50}")
        
        # Show probabilities
        print("\nPrediction probabilities:")
        for i, prob in enumerate(probabilities):
            class_name = class_names[i] if i < len(class_names) else f"Class_{i}"
            print(f"  {class_name}: {prob:.2%}")
        
        return prediction
    except Exception as e:
        print(f"Error making prediction: {e}")
        return None

def batch_predict_from_file():
    """Batch predict from Excel/CSV file"""
    global model_metadata
    
    print("\n" + "="*50)
    print("BATCH PREDICTION FROM FILE")
    print("="*50)
    
    # Ask for file path
    file_path = input("Enter path to Excel/CSV file (or press Enter for sample): ").strip()
    
    if not file_path:
        # Create a sample input file
        sample_data = {
            'PM10': [45.2, 68.7, 32.1, 89.5, 55.0],
            'NO2': [18.3, 27.4, 15.2, 35.6, 22.8],
            'SO2': [4.2, 8.1, 3.5, 12.3, 6.7],
            'CO': [0.9, 1.4, 0.7, 2.1, 1.2],
            'O3': [48.5, 62.3, 41.2, 75.8, 55.6],
            'Temperature': [22.5, 29.8, 18.3, 32.1, 25.4],
            'Humidity': [58.7, 72.3, 45.6, 82.1, 65.4],
            'Wind_Speed': [8.2, 5.1, 12.3, 3.8, 9.6],
            'year': [2024, 2024, 2024, 2024, 2024],
            'month': [1, 6, 3, 8, 12],
            'day': [15, 22, 5, 30, 10],
            'dayofweek': [1, 5, 3, 0, 6],
            'is_weekend': [0, 1, 0, 0, 1]
        }
        file_path = os.path.join(PREDICTIONS_DIR, "sample_input.xlsx")
        pd.DataFrame(sample_data).to_excel(file_path, index=False)
        print(f"\nCreated sample input file: {file_path}")
    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return
    
    # Load the input file
    try:
        if file_path.endswith('.csv'):
            input_df = pd.read_csv(file_path)
        elif file_path.endswith(('.xlsx', '.xls')):
            input_df = pd.read_excel(file_path)
        else:
            # Try both
            try:
                input_df = pd.read_csv(file_path)
            except:
                input_df = pd.read_excel(file_path)
        
        print(f"\nLoaded input file with {len(input_df)} rows")
        print(f"Columns: {list(input_df.columns)}")
    except Exception as e:
        print(f"Error loading file: {e}")
        return
    
    # Ask which type of prediction
    print("\nSelect prediction type:")
    print("1. Predict PM2.5 values (Regression)")
    print("2. Predict AQI categories (Classification)")
    print("3. Both")
    
    pred_type = input("Enter choice (1-3): ").strip()
    
    # Get required features
    features = model_metadata.get('regression_features', [])
    if not features:
        print("No feature information found in metadata. Please train models first.")
        return
    
    # Check if all required features are present
    missing_features = [f for f in features if f not in input_df.columns]
    if missing_features:
        print(f"\n⚠️ Warning: Missing features in input file:")
        for f in missing_features:
            print(f"  - {f}")
        
        print("\nAvailable features will be used. Missing features will be set to default values.")
        
        # Add missing features with default values
        default_values = {
            'PM10': 50.0, 'NO2': 20.0, 'SO2': 5.0, 'CO': 1.0, 'O3': 50.0,
            'Temperature': 25.0, 'Humidity': 60.0, 'Wind_Speed': 10.0,
            'year': 2024, 'month': 1, 'day': 15, 'dayofweek': 1, 'is_weekend': 0
        }
        
        for f in missing_features:
            input_df[f] = default_values.get(f, 0.0)
            print(f"  Added {f} with default value: {input_df[f].iloc[0]}")
    
    # Prepare data for prediction
    X_input = input_df[features].copy()
    
    # Create results dataframe
    results_df = input_df.copy()
    
    # Regression predictions
    if pred_type in ['1', '3']:
        print("\nMaking regression predictions...")
        reg_model = load_trained_model('regressor')
        if reg_model:
            try:
                pm25_predictions = reg_model.predict(X_input)
                results_df['Predicted_PM2.5'] = pm25_predictions
                results_df['AQI_Category'] = results_df['Predicted_PM2.5'].apply(aqi_category_from_pm25)
                print(f"  ✓ Added PM2.5 predictions")
            except Exception as e:
                print(f"  ✗ Error in regression prediction: {e}")
    
    # Classification predictions
    if pred_type in ['2', '3']:
        print("Making classification predictions...")
        clf_model = load_trained_model('classifier')
        if clf_model:
            try:
                # Get class names
                class_names = model_metadata.get('class_names', [])
                
                # Predict
                clf_predictions_encoded = clf_model.predict(X_input)
                clf_probabilities = clf_model.predict_proba(X_input)
                
                # Decode predictions
                if le is not None:
                    clf_predictions = le.inverse_transform(clf_predictions_encoded)
                elif class_names:
                    clf_predictions = [class_names[i] if i < len(class_names) else f"Class_{i}" 
                                     for i in clf_predictions_encoded]
                else:
                    clf_predictions = [f"Class_{i}" for i in clf_predictions_encoded]
                
                results_df['Predicted_AQI_Category'] = clf_predictions
                
                # Add probabilities for each class
                for i, class_name in enumerate(class_names):
                    if i < clf_probabilities.shape[1]:
                        results_df[f'Prob_{class_name}'] = clf_probabilities[:, i]
                
                print(f"  ✓ Added AQI category predictions")
            except Exception as e:
                print(f"  ✗ Error in classification prediction: {e}")
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    input_filename = os.path.basename(file_path)
    output_filename = f"predictions_{Path(input_filename).stem}_{timestamp}.xlsx"
    output_path = os.path.join(PREDICTIONS_DIR, output_filename)
    
    try:
        # Attempt to save to Excel. If the engine (openpyxl) is missing, handle gracefully.
        excel_saved = False
        try:
            results_df.to_excel(output_path, index=False)
            excel_saved = True
        except ModuleNotFoundError as e:
            excel_saved = False
            if 'openpyxl' in str(e) or getattr(e, 'name', '') == 'openpyxl':
                print("\nExcel writer requires the 'openpyxl' package which is not installed.")
                print("Install it with: python -m pip install openpyxl")
            else:
                print(f"\nExcel save failed: {e}")
        except Exception as e:
            excel_saved = False
            print(f"\nExcel save failed: {e}")

        # Always save CSV for compatibility (CSV writer does not need openpyxl)
        csv_path = output_path.replace('.xlsx', '.csv')
        try:
            results_df.to_csv(csv_path, index=False)
        except Exception as e:
            print(f"CSV save failed: {e}")

        print(f"\n{'='*50}")
        print("PREDICTIONS SAVED")
        if excel_saved:
            print(f"Excel file: {output_path}")
        else:
            print("Excel file: not saved (missing dependency or error). See message above.")
        print(f"CSV file: {csv_path}")
        print(f"{'='*50}")

        # Show preview
        print("\nPreview of predictions (first 5 rows):")
        preview_cols = [col for col in results_df.columns if 'Predicted' in col or 'Prob_' in col or 'AQI' in col]
        if preview_cols:
            preview_df = results_df[preview_cols].head()
            print(preview_df.to_string())

        # Show summary statistics
        if 'Predicted_PM2.5' in results_df.columns:
            print(f"\nPM2.5 Prediction Summary:")
            print(f"  Mean: {results_df['Predicted_PM2.5'].mean():.2f}")
            print(f"  Min: {results_df['Predicted_PM2.5'].min():.2f}")
            print(f"  Max: {results_df['Predicted_PM2.5'].max():.2f}")
            print(f"  Std: {results_df['Predicted_PM2.5'].std():.2f}")

        if 'Predicted_AQI_Category' in results_df.columns:
            print(f"\nAQI Category Distribution:")
            category_counts = results_df['Predicted_AQI_Category'].value_counts()
            for category, count in category_counts.items():
                percentage = (count / len(results_df)) * 100
                print(f"  {category}: {count} rows ({percentage:.1f}%)")

        return output_path if excel_saved else csv_path
    except Exception as e:
        print(f"Error saving results: {e}")
        return None

def show_available_models():
    """Show available trained models"""
    print("\n" + "="*50)
    print("AVAILABLE TRAINED MODELS")
    print("="*50)
    
    if 'best_regressor' in model_metadata:
        print(f"\nBest Regression Model: {model_metadata['best_regressor']}")
        print("All Regression Models:")
        for perf in model_metadata.get('regression_performance', []):
            print(f"  - {perf['model']}: RMSE={perf['test_rmse']:.2f}, R²={perf['test_r2']:.3f}")
    
    if 'best_classifier' in model_metadata:
        print(f"\nBest Classification Model: {model_metadata['best_classifier']}")
        print("All Classification Models:")
        for perf in model_metadata.get('classification_performance', []):
            print(f"  - {perf['model']}: Accuracy={float(perf['accuracy']):.2%}")
    
    # Show actual files
    print("\nModel files in models/ directory:")
    model_files = [f for f in os.listdir(MODELS_DIR) if f.endswith('.joblib')]
    for model_file in model_files:
        print(f"  - {model_file}")
    
    # Show prediction files
    print("\nRecent prediction files:")
    prediction_files = [f for f in os.listdir(PREDICTIONS_DIR) if f.startswith('predictions_')]
    for pred_file in sorted(prediction_files[-5:]):  # Show last 5
        file_path = os.path.join(PREDICTIONS_DIR, pred_file)
        file_size = os.path.getsize(file_path) / 1024  # KB
        print(f"  - {pred_file} ({file_size:.1f} KB)")

def create_sample_input_template():
    """Create a sample input template Excel file"""
    global model_metadata
    
    if not load_metadata():
        print("Please train models first to get required features.")
        return
    
    features = model_metadata.get('regression_features', [])
    if not features:
        print("No feature information found.")
        return
    
    # Create template with sample data
    template_data = {}
    sample_values = {
        'PM10': [50.0, 65.0, 35.0, 80.0],
        'NO2': [20.0, 30.0, 15.0, 25.0],
        'SO2': [5.0, 8.0, 3.0, 10.0],
        'CO': [1.0, 1.5, 0.8, 2.0],
        'O3': [50.0, 60.0, 40.0, 70.0],
        'Temperature': [25.0, 30.0, 20.0, 28.0],
        'Humidity': [60.0, 75.0, 50.0, 80.0],
        'Wind_Speed': [10.0, 5.0, 15.0, 8.0],
        'year': [2024, 2024, 2024, 2024],
        'month': [1, 6, 3, 12],
        'day': [15, 22, 5, 25],
        'dayofweek': [1, 5, 3, 0],
        'is_weekend': [0, 1, 0, 0]
    }
    
    for feature in features:
        if feature in sample_values:
            template_data[feature] = sample_values[feature]
        else:
            template_data[feature] = [0.0] * 4
    
    template_df = pd.DataFrame(template_data)
    
    # Add instructions as a separate sheet
    instructions = {
        'Feature': features,
        'Description': [
            'Particulate Matter 10 (μg/m³)',
            'Nitrogen Dioxide (ppb)',
            'Sulfur Dioxide (ppb)',
            'Carbon Monoxide (ppm)',
            'Ozone (ppb)',
            'Temperature (°C)',
            'Humidity (%)',
            'Wind Speed (km/h)',
            'Year',
            'Month (1-12)',
            'Day of month (1-31)',
            'Day of week (0=Monday, 6=Sunday)',
            'Is weekend (0=No, 1=Yes)'
        ],
        'Example_Value': sample_values.get(features[0], [50.0])[0] if features else 'N/A'
    }
    
    # Save template
    template_path = os.path.join(PREDICTIONS_DIR, "input_template.xlsx")
    with pd.ExcelWriter(template_path, engine='openpyxl') as writer:
        template_df.to_excel(writer, sheet_name='Input_Data', index=False)
        pd.DataFrame(instructions).to_excel(writer, sheet_name='Instructions', index=False)
    
    print(f"\nTemplate created: {template_path}")
    print("This template contains:")
    print("1. Input_Data sheet: Fill with your data (add more rows as needed)")
    print("2. Instructions sheet: Feature descriptions and examples")
    
    return template_path

def interactive_prediction_mode():
    """Interactive mode for making predictions"""
    print("\n" + "="*50)
    print("AIR QUALITY PREDICTION SYSTEM")
    print("="*50)
    
    # Load metadata
    if not load_metadata():
        print("No trained models found. Please run training mode first.")
        return
    
    while True:
        print("\nPrediction Options:")
        print("1. Interactive - Predict PM2.5 (manual input)")
        print("2. Interactive - Predict AQI category (manual input)")
        print("3. Batch - Predict from Excel/CSV file")
        print("4. Create input template (Excel)")
        print("5. Show available models and predictions")
        print("6. Back to main menu")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            predict_pm25()
        elif choice == '2':
            predict_aqi_category()
        elif choice == '3':
            batch_predict_from_file()
        elif choice == '4':
            create_sample_input_template()
        elif choice == '5':
            show_available_models()
        elif choice == '6':
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")

def training_mode():
    """Complete training pipeline"""
    print("Starting Global Air Quality Model Training...")
    
    # Step 1: Load and prepare data
    print("\n1. Loading and preparing data...")
    df = load_data()
    df = standardize_column_names(df)
    df = parse_and_engineer_dates(df)
    df = clean_numeric_columns(df)
    df = handle_missing_values(df)
    
    # Step 2: Prepare modeling data
    print("\n2. Preparing data for modeling...")
    X, y_reg, y_clf = prepare_model_data(df)
    
    # Step 3: Feature selection
    print("\n3. Performing feature selection...")
    global selected_features
    selected_features, mi_scores = feature_selection_mutual_info(X, y_reg)
    X_selected = X[selected_features]
    
    # Step 4: Train regression models
    print("\n4. Training regression models...")
    reg_results, best_reg = train_regression_models(X_selected, y_reg)
    
    # Step 5: Train classification models
    print("\n5. Training classification models...")
    clf_results, best_clf = train_classification_models(X_selected, y_clf)
    
    # Step 6: Save metadata
    save_metadata()
    
    # Step 7: Save processed data
    df.to_csv(os.path.join(OUT_DIR, "preprocessed_data.csv"), index=False)
    
    print("\n" + "="*50)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print(f"Best regression model: {best_reg}")
    print(f"Best classification model: {best_clf}")
    print(f"All outputs saved in: {OUT_DIR}")
    print("="*50)
    
    # Ask if user wants to enter prediction mode
    choice = input("\nEnter prediction mode now? (y/n): ").strip().lower()
    if choice == 'y':
        interactive_prediction_mode()

# ---------- Main Function ----------
def main():
    """Main entry point"""
    print("="*60)
    print("GLOBAL AIR QUALITY ANALYSIS & PREDICTION SYSTEM")
    print("="*60)
    
    while True:
        print("\nMAIN MENU:")
        print("1. Training Mode - Train new models from scratch")
        print("2. Prediction Mode - Make predictions (interactive or batch)")
        print("3. Quick Start - Train then predict (full pipeline)")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            training_mode()
        elif choice == '2':
            interactive_prediction_mode()
        elif choice == '3':
            print("\n" + "="*50)
            print("QUICK START - TRAINING THEN PREDICTION")
            print("="*50)
            training_mode()
            # After training, automatically go to prediction
            if load_metadata():
                interactive_prediction_mode()
        elif choice == '4':
            print("\nThank you for using the Air Quality Prediction System!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()