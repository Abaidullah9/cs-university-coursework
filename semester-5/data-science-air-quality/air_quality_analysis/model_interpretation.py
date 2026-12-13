import matplotlib.pyplot as plt
import pandas as pd
import os
from utils import save_plot_with_path

def interpret_models_and_recommend(preprocessing_info, model_results, eda_results, output_folder):
    """Deliverable 4: Model Interpretation and Recommendations"""
    print("\n" + "=" * 60)
    print("4. MODEL INTERPRETATION AND RECOMMENDATIONS")
    print("=" * 60)
    
    model_plots_folder = os.path.join(output_folder, 'Model_Plots')
    df = preprocessing_info['df']
    feature_names = preprocessing_info['feature_names']
    rf_model = model_results['accuracies']['Random Forest']
    
    # Feature Importance Analysis
    print("\nFeature Importance Analysis (Random Forest):")
    
    # AQI Distribution Pie Chart
    plt.figure(figsize=(10, 8))
    aqi_counts = df['AQI_Category'].value_counts()
    colors = ['#4CAF50', '#FFC107', '#FF9800', '#F44336']
    explode = (0.05, 0.05, 0.05, 0.05)
    plt.pie(aqi_counts.values, labels=aqi_counts.index, autopct='%1.1f%%', 
            colors=colors, explode=explode, startangle=90, shadow=True)
    plt.title('AQI Category Distribution', fontsize=16)
    save_plot_with_path(plt, model_plots_folder, 'aqi_distribution_pie.png')
    plt.show()
    
    # Health Impact Analysis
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
    
    health_data = []
    for category, info in aqi_health_impacts.items():
        count = (df['AQI_Category'] == category).sum()
        percentage = (count / len(df)) * 100
        health_data.append({
            'Category': category,
            'PM2.5_Range': info['PM2.5_range'],
            'Count': count,
            'Percentage': percentage,
            'Health_Impact': info['health_impact'],
            'Recommendation': info['recommendation']
        })
    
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
    ]
    
    # Create comprehensive summary
    summary = {
        'data_overview': {
            'total_samples': len(df),
            'features_processed': len(feature_names),
            'aqi_distribution': dict(df['AQI_Category'].value_counts())
        },
        'model_performance': {
            'best_model': model_results['best_model'],
            'best_accuracy': model_results['best_accuracy'],
            'kmeans_silhouette': model_results['silhouette_avg']
        },
        'key_findings': {
            'top_pollutant_correlation': eda_results['correlation_matrix'].loc['PM2.5', 'PM10'],
            'country_highest_aqi': eda_results['top_countries'].index[0],
            'highest_aqi_value': eda_results['top_countries'].values[0],
            'worst_season': eda_results['seasonal_avg'].idxmax()
        },
        'health_impact': health_data,
        'strategies': strategies
    }
    
    return summary