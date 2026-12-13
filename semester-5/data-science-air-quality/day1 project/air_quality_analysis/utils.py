import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder

def create_output_folders():
    """Create organized output folder structure"""
    output_folder = "Project_Outputs"
    subfolders = ['EDA_Plots', 'Model_Plots', 'Confusion_Matrices', 'Results', 'Cleaned_Data']
    
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    for subfolder in subfolders:
        folder_path = os.path.join(output_folder, subfolder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
    
    return output_folder

def categorize_aqi(pm25):
    """Categorize PM2.5 values into AQI categories"""
    if pm25 <= 35: 
        return 'Good'
    elif pm25 <= 75: 
        return 'Moderate'
    elif pm25 <= 115: 
        return 'Unhealthy'
    else: 
        return 'Hazardous'

def handle_outliers_iqr(data, columns):
    """Handle outliers using IQR method"""
    outlier_report = {}
    for col in columns:
        Q1 = data[col].quantile(0.25)
        Q3 = data[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        outliers = ((data[col] < lower_bound) | (data[col] > upper_bound)).sum()
        outlier_report[col] = outliers
        data[col] = np.clip(data[col], lower_bound, upper_bound)
    return data, outlier_report

def save_plot_with_path(plt, folder, filename, dpi=300):
    """Save plot with proper path handling"""
    plot_path = os.path.join(folder, filename)
    plt.savefig(plot_path, dpi=dpi, bbox_inches='tight')
    return plot_path