import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os
from utils import save_plot_with_path

def perform_eda(df, output_folder):
    """Deliverable 2: Exploratory Data Analysis"""
    print("\n" + "=" * 60)
    print("2. EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 60)
    
    eda_folder = os.path.join(output_folder, 'EDA_Plots')
    num_cols = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 
                'Temperature', 'Humidity', 'Wind Speed']
    
    # Set style
    plt.style.use('seaborn-v0_8-darkgrid')
    sns.set_palette("husl")
    
    # a. Univariate Analysis
    print("\na. Univariate Analysis")
    
    # All numerical features distribution
    fig, axes = plt.subplots(3, 3, figsize=(15, 12))
    axes = axes.ravel()
    for idx, col in enumerate(num_cols[:9]):
        sns.histplot(df[col], kde=True, ax=axes[idx], color='steelblue', bins=30)
        axes[idx].set_title(f'Distribution of {col}')
        axes[idx].set_xlabel(col)
        axes[idx].set_ylabel('Frequency')
    plt.suptitle('Univariate Analysis: Distribution of Numerical Features', fontsize=16, y=1.02)
    plt.tight_layout()
    save_plot_with_path(plt, eda_folder, 'univariate_analysis_all.png')
    plt.show()
    
    # PM2.5 specific distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['PM2.5'], kde=True, color='blue', bins=40)
    plt.title('Univariate Analysis: PM2.5 Distribution', fontsize=14)
    plt.xlabel('PM2.5 Concentration (µg/m³)')
    plt.ylabel('Frequency')
    plt.grid(True, alpha=0.3)
    save_plot_with_path(plt, eda_folder, 'univariate_pm25.png')
    plt.show()
    
    # b. Bivariate Analysis
    print("\nb. Bivariate Analysis")
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Temperature vs PM2.5
    scatter1 = axes[0, 0].scatter(df['Temperature'], df['PM2.5'], 
                                  c=df['AQI_Encoded'], cmap='viridis', alpha=0.6, s=20)
    axes[0, 0].set_xlabel('Temperature (°C)')
    axes[0, 0].set_ylabel('PM2.5 (µg/m³)')
    axes[0, 0].set_title('Temperature vs PM2.5')
    plt.colorbar(scatter1, ax=axes[0, 0], label='AQI Level')
    
    # Humidity vs PM2.5
    scatter2 = axes[0, 1].scatter(df['Humidity'], df['PM2.5'], 
                                  c=df['AQI_Encoded'], cmap='plasma', alpha=0.6, s=20)
    axes[0, 1].set_xlabel('Humidity (%)')
    axes[0, 1].set_ylabel('PM2.5 (µg/m³)')
    axes[0, 1].set_title('Humidity vs PM2.5')
    plt.colorbar(scatter2, ax=axes[0, 1], label='AQI Level')
    
    # Wind Speed vs PM2.5
    scatter3 = axes[1, 0].scatter(df['Wind Speed'], df['PM2.5'], 
                                  c=df['AQI_Encoded'], cmap='coolwarm', alpha=0.6, s=20)
    axes[1, 0].set_xlabel('Wind Speed (m/s)')
    axes[1, 0].set_ylabel('PM2.5 (µg/m³)')
    axes[1, 0].set_title('Wind Speed vs PM2.5')
    plt.colorbar(scatter3, ax=axes[1, 0], label='AQI Level')
    
    # PM10 vs PM2.5
    scatter4 = axes[1, 1].scatter(df['PM10'], df['PM2.5'], 
                                  c=df['AQI_Encoded'], cmap='RdYlBu_r', alpha=0.6, s=20)
    axes[1, 1].set_xlabel('PM10 (µg/m³)')
    axes[1, 1].set_ylabel('PM2.5 (µg/m³)')
    axes[1, 1].set_title('PM10 vs PM2.5')
    plt.colorbar(scatter4, ax=axes[1, 1], label='AQI Level')
    
    plt.suptitle('Bivariate Analysis: Relationships with PM2.5', fontsize=16, y=1.02)
    plt.tight_layout()
    save_plot_with_path(plt, eda_folder, 'bivariate_analysis.png')
    plt.show()
    
    # c. Correlation Analysis
    print("\nc. Correlation Analysis")
    plt.figure(figsize=(12, 8))
    correlation_matrix = df[num_cols].corr()
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', 
                fmt=".2f", center=0, square=True, linewidths=0.5)
    plt.title('Correlation Analysis of Pollutants and Weather Features', fontsize=14)
    save_plot_with_path(plt, eda_folder, 'correlation_heatmap.png')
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
    
    for bar in bars:
        width = bar.get_width()
        plt.text(width + 1, bar.get_y() + bar.get_height()/2, 
                 f'{width:.1f}', ha='left', va='center')
    
    save_plot_with_path(plt, eda_folder, 'top_countries_highest_aqi.png')
    plt.show()
    
    country_highest_aqi = top_countries.index[0]
    highest_aqi_value = top_countries.values[0]
    print(f"\nCountry with highest average AQI: {country_highest_aqi} ({highest_aqi_value:.2f} µg/m³)")
    
    # e. Identify cycles (Temporal Analysis)
    print("\ne. Identifying Cycles (Temporal Analysis)")
    
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.month
        df['DayOfWeek'] = df['Date'].dt.dayofweek
        
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Monthly trends
        monthly_avg = df.groupby('Month')['PM2.5'].mean()
        axes[0, 0].plot(monthly_avg.index, monthly_avg.values, marker='o', color='red', linewidth=2)
        axes[0, 0].set_title('Monthly PM2.5 Trends')
        axes[0, 0].set_xlabel('Month')
        axes[0, 0].set_ylabel('Average PM2.5 (µg/m³)')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].set_xticks(range(1, 13))
        
        # Weekly trends
        daily_avg = df.groupby('DayOfWeek')['PM2.5'].mean()
        days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        axes[1, 0].bar(days, daily_avg.values, color='purple', alpha=0.7)
        axes[1, 0].set_title('Weekly PM2.5 Trends')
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
        axes[1, 1].set_title('Seasonal PM2.5 Trends')
        axes[1, 1].set_xlabel('Season')
        axes[1, 1].set_ylabel('Average PM2.5 (µg/m³)')
        axes[1, 1].grid(True, alpha=0.3)
        
        # Hide empty subplot
        axes[0, 1].axis('off')
        
        plt.suptitle('Cycle Identification: Temporal Analysis of PM2.5', fontsize=16, y=1.02)
        plt.tight_layout()
        save_plot_with_path(plt, eda_folder, 'temporal_analysis_cycles.png')
        plt.show()
        
        worst_season = seasonal_avg.idxmax()
        print(f"Worst season for air quality: {worst_season}")
    else:
        print("No Date column found for temporal analysis")
        worst_season = 'N/A'
    
    eda_results = {
        'top_countries': top_countries,
        'correlation_matrix': correlation_matrix,
        'monthly_avg': monthly_avg if 'Date' in df.columns else None,
        'seasonal_avg': seasonal_avg if 'Date' in df.columns else None,
        'country_highest_aqi': country_highest_aqi,
        'highest_aqi_value': highest_aqi_value,
        'worst_season': worst_season
    }
    
    print(f"\n✓ All EDA plots saved to: {eda_folder}")
    
    return eda_results