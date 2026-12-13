import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from utils import handle_outliers_iqr, categorize_aqi

def load_and_preprocess_data(file_path='global_air_quality_data_10000.csv'):
    """Deliverable 1: Data Preprocessing & Cleaning"""
    print("=" * 60)
    print("1. DATA PREPROCESSING & CLEANING")
    print("=" * 60)
    
    # Load dataset
    df = pd.read_csv(file_path)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # a. Handle missing values
    print("\na. Handling missing values...")
    missing_before = df.isnull().sum().sum()
    df = df.interpolate(method='linear', limit_direction='both')
    missing_after = df.isnull().sum().sum()
    print(f"  Missing values before: {missing_before}")
    print(f"  Missing values after: {missing_after}")
    
    # b. Detect and handle outliers
    print("\nb. Handling outliers using IQR method...")
    num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 
                'Temperature', 'Humidity', 'Wind Speed']
    df = handle_outliers_iqr(df, num_cols)
    
    # c. Encode AQI categories
    print("\nc. Encoding AQI into categories...")
    df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)
    le_target = LabelEncoder()
    df['AQI_Encoded'] = le_target.fit_transform(df['AQI_Category'])
    
    # Encode categorical features
    df['City_Encoded'] = LabelEncoder().fit_transform(df['City'])
    df['Country_Encoded'] = LabelEncoder().fit_transform(df['Country'])
    
    # Display AQI distribution
    print("\nAQI Category Distribution:")
    print(df['AQI_Category'].value_counts())
    
    # d. Scale numerical features
    print("\nd. Scaling numerical features using Standardization...")
    scaler = StandardScaler()
    X_features = df[num_cols + ['City_Encoded', 'Country_Encoded']]
    X_scaled = scaler.fit_transform(X_features)
    y = df['AQI_Encoded']
    
    # e. Split the dataset
    print("\ne. Splitting dataset (80% training, 20% testing)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"  Training set: {X_train.shape[0]} samples")
    print(f"  Testing set: {X_test.shape[0]} samples")
    
    preprocessing_info = {
        'df': df,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test,
        'X_scaled': X_scaled,
        'y': y,
        'scaler': scaler,
        'le_target': le_target,
        'num_cols': num_cols,
        'feature_names': num_cols + ['City_Encoded', 'Country_Encoded']
    }
    
    return preprocessing_info