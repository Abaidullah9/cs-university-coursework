import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os
from utils import save_plot_with_path

def interpret_models_and_recommend(preprocessing_info, model_results, eda_results, output_folder):
    """Deliverable 4: Model Interpretation and Recommendations"""
    print("\n" + "=" * 60)
    print("4. MODEL INTERPRETATION AND RECOMMENDATIONS")
    print("=" * 60)
    
    model_plots_folder = os.path.join(output_folder, 'Model_Plots')
    df = preprocessing_info['df']
    
    # AQI Distribution Pie Chart
    print("\nGenerating AQI Distribution Visualization...")
    plt.figure(figsize=(10, 8))
    aqi_counts = df['AQI_Category'].value_counts()
    colors = ['#4CAF50', '#FFC107', '#FF9800', '#F44336']  # Green, Yellow, Orange, Red
    explode = (0.05, 0.05, 0.05, 0.05)
    plt.pie(aqi_counts.values, labels=aqi_counts.index, autopct='%1.1f%%', 
            colors=colors, explode=explode, startangle=90, shadow=True)
    plt.title('AQI Category Distribution', fontsize=16)
    save_plot_with_path(plt, model_plots_folder, 'aqi_distribution_pie.png')
    plt.show()
    
    # Health impact analysis
    print("\n" + "-" * 60)
    print("HEALTH IMPACT ANALYSIS")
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
        print(f"\n{category} ({info['PM2.5_range']}):")
        print(f"  Frequency: {count} samples ({percentage:.1f}%)")
        print(f"  Health Impact: {info['health_impact']}")
        print(f"  Recommendation: {info['recommendation']}")
    
    # Environmental Recommendations
    print("\n" + "-" * 60)
    print("ENVIRONMENTAL IMPROVEMENT STRATEGIES")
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
    
    for i, (strategy, description) in enumerate(strategies, 1):
        print(f"\n{i}. {strategy}:")
        print(f"   {description}")
    
    # Create comprehensive summary
    summary = {
        'data_overview': {
            'total_samples': len(df),
            'features_processed': len(preprocessing_info['feature_names']),
            'aqi_distribution': preprocessing_info['aqi_distribution']
        },
        'model_performance': {
            'best_model': model_results['best_model'],
            'best_accuracy': model_results['best_accuracy'],
            'kmeans_silhouette': model_results['silhouette_avg']
        },
        'key_findings': {
            'top_pollutant_correlation': eda_results['correlation_matrix'].loc['PM2.5', 'PM10'] if 'PM10' in eda_results['correlation_matrix'].columns else 0,
            'country_highest_aqi': eda_results['country_highest_aqi'],
            'highest_aqi_value': eda_results['highest_aqi_value'],
            'worst_season': eda_results['worst_season']
        },
        'health_impact': health_data,
        'strategies': strategies
    }
    
    # Save summary report
    summary_path = os.path.join(output_folder, 'Results', 'project_summary.txt')
    with open(summary_path, 'w') as f:
        f.write("=" * 60 + "\n")
        f.write("AIR QUALITY ANALYSIS PROJECT SUMMARY\n")
        f.write("=" * 60 + "\n\n")
        
        f.write("1. DATA OVERVIEW:\n")
        f.write(f"   • Total samples: {len(df)}\n")
        f.write(f"   • Features processed: {len(preprocessing_info['feature_names'])}\n")
        f.write(f"   • AQI Distribution:\n")
        for category, count in preprocessing_info['aqi_distribution'].items():
            f.write(f"     - {category}: {count} samples\n")
        
        f.write("\n2. MODEL PERFORMANCE:\n")
        f.write(f"   • Best model: {model_results['best_model']}\n")
        f.write(f"   • Best accuracy: {model_results['best_accuracy']:.4f}\n")
        f.write(f"   • K-Means silhouette score: {model_results['silhouette_avg']:.4f}\n")
        
        f.write("\n3. KEY FINDINGS:\n")
        f.write(f"   • Country with highest AQI: {eda_results['country_highest_aqi']}\n")
        f.write(f"   • Highest PM2.5 level: {eda_results['highest_aqi_value']:.1f} µg/m³\n")
        f.write(f"   • Worst season: {eda_results['worst_season']}\n")
        
        f.write("\n4. RECOMMENDATIONS:\n")
        for i, (strategy, description) in enumerate(strategies, 1):
            f.write(f"   {i}. {strategy}\n")
    
    print(f"\n✓ Project summary saved to: {summary_path}")
    
    return summary