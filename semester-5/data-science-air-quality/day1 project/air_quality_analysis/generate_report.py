import pandas as pd
import os
import base64
from datetime import datetime
import matplotlib.pyplot as plt
from PIL import Image
import io

def resize_image_for_md(image_path, max_width=800):
    """Resize image for better fit in Markdown report"""
    try:
        img = Image.open(image_path)
        original_width, original_height = img.size
        
        if original_width > max_width:
            # Calculate proportional height
            ratio = max_width / original_width
            new_height = int(original_height * ratio)
            img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            # Save resized image temporarily
            resized_path = image_path.replace('.png', '_resized.png')
            img.save(resized_path, 'PNG', optimize=True)
            return resized_path
        
        return image_path
    except Exception as e:
        print(f"  ⚠ Could not resize image {image_path}: {e}")
        return image_path

def embed_image_as_base64(image_path):
    """Embed image as base64 for standalone Markdown"""
    try:
        with open(image_path, 'rb') as img_file:
            encoded = base64.b64encode(img_file.read()).decode('utf-8')
            return f"data:image/png;base64,{encoded}"
    except:
        return f"![Image]({image_path})"

def generate_markdown_report(preprocessing_info, model_results, eda_results, interpretation_summary, output_folder='PC_Plots'):
    """Generate comprehensive Markdown report with images"""
    print("\n" + "=" * 60)
    print("GENERATING MARKDOWN TECHNICAL REPORT")
    print("=" * 60)
    
    # Get current date and time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Start building markdown content
    md_content = f"""# Air Quality Analysis Technical Report

**Generated on:** {current_time}  
**Project:** Global Air Quality Data Analysis  
**Total Samples:** {len(preprocessing_info['df']):,}  
**Features Processed:** {len(preprocessing_info['feature_names'])}

---

## Table of Contents
1. [Executive Summary](#executive-summary)
2. [Data Preprocessing](#data-preprocessing)
3. [Exploratory Data Analysis](#exploratory-data-analysis)
4. [Model Building & Evaluation](#model-building--evaluation)
5. [Model Interpretation](#model-interpretation)
6. [Health Impact Analysis](#health-impact-analysis)
7. [Recommendations](#recommendations)
8. [Technical Implementation](#technical-implementation)

---

## Executive Summary

This project presents a comprehensive analysis of global air quality data using machine learning techniques. The analysis covers data preprocessing, exploratory data analysis, model building with 5+ algorithms, and provides actionable recommendations for environmental improvement.

### Key Findings at a Glance

| Metric | Value |
|--------|-------|
| **Best Model Accuracy** | {model_results['best_accuracy']:.2%} |
| **Country with Highest AQI** | {interpretation_summary['key_findings']['country_highest_aqi']} |
| **Highest PM2.5 Level** | {interpretation_summary['key_findings']['highest_aqi_value']:.1f} µg/m³ |
| **Worst Season** | {interpretation_summary['key_findings']['worst_season']} |
| **PM2.5-PM10 Correlation** | {interpretation_summary['key_findings']['top_pollutant_correlation']:.2f} |
| **K-Means Silhouette Score** | {model_results['silhouette_avg']:.4f} |

**Project Success:** Successfully built and evaluated 5 supervised models and 1 unsupervised model for air quality prediction and analysis.

---

## Data Preprocessing

### Dataset Overview
- **Total Records:** {len(preprocessing_info['df']):,}
- **Features:** {len(preprocessing_info['feature_names'])}
- **Date Range:** {preprocessing_info['df']['Date'].min()} to {preprocessing_info['df']['Date'].max()}
- **Countries Covered:** {preprocessing_info['df']['Country'].nunique()}
- **Cities Covered:** {preprocessing_info['df']['City'].nunique()}

### Processing Steps
1. **Missing Values:** Handled using linear interpolation
2. **Outliers:** Treated using IQR method with 1.5× multiplier
3. **AQI Categorization:** PM2.5 values classified into 4 categories
4. **Feature Scaling:** StandardScaler applied to numerical features
5. **Train-Test Split:** 80% training, 20% testing with stratification

### AQI Category Distribution
| Category | PM2.5 Range | Count | Percentage |
|----------|-------------|-------|------------|
"""

    # Add AQI distribution table
    for health_item in interpretation_summary['health_impact']:
        md_content += f"| {health_item['Category']} | {health_item['PM2.5_Range']} | {health_item['Count']:,} | {health_item['Percentage']:.1f}% |\n"

    md_content += """

---

## Exploratory Data Analysis

### 1. Univariate Analysis
Distribution of key pollutants and weather parameters:

![]({eda_folder}/univariate_analysis_all.png)

*Figure 1: Distribution of all numerical features (PM2.5, PM10, NO2, SO2, CO, O3, Temperature, Humidity, Wind Speed)*

### 2. Bivariate Analysis
Relationships between PM2.5 and other variables:

![]({eda_folder}/bivariate_analysis.png)

*Figure 2: Scatter plots showing relationships between PM2.5 and Temperature, Humidity, Wind Speed, and PM10*

### 3. Correlation Analysis
Correlation matrix of pollutants and weather features:

![]({eda_folder}/correlation_heatmap.png)

*Figure 3: Correlation heatmap showing relationships between all numerical features*

**Key Insights:**
- Strong positive correlation between PM2.5 and PM10 (r={correlation:.2f})
- Temperature shows negative correlation with most pollutants
- Wind speed has moderate negative correlation with particulate matter

### 4. Comparative Analysis
Top 10 countries with highest average PM2.5 levels:

![]({eda_folder}/top_countries_highest_aqi.png)

*Figure 4: Countries with highest average AQI (PM2.5 concentration)*

**Country with Highest AQI:** {top_country} ({top_value:.1f} µg/m³)

### 5. Temporal Analysis - Cycle Identification
Monthly and seasonal patterns in air quality:

![]({eda_folder}/temporal_analysis_cycles.png)

*Figure 5: Temporal patterns showing monthly, weekly, and seasonal trends in PM2.5 levels*

**Seasonal Pattern:** Highest pollution levels observed in {worst_season}

---

## Model Building & Evaluation

### Model Performance Comparison
Five supervised machine learning models were trained and evaluated:

![]({model_folder}/model_accuracy_comparison.png)

*Figure 6: Accuracy comparison of all supervised models*

### Detailed Model Performance
| Model | Accuracy | Type | Best For |
|-------|----------|------|----------|
""".format(
    eda_folder=output_folder + '/EDA_Plots',
    model_folder=output_folder + '/Model_Plots',
    correlation=interpretation_summary['key_findings']['top_pollutant_correlation'],
    top_country=interpretation_summary['key_findings']['country_highest_aqi'],
    top_value=interpretation_summary['key_findings']['highest_aqi_value'],
    worst_season=interpretation_summary['key_findings']['worst_season']
)

    # Add model performance table
    models_sorted = sorted(model_results['accuracies'].items(), key=lambda x: x[1], reverse=True)
    
    model_descriptions = {
        "Random Forest": "High accuracy, handles non-linear relationships well",
        "Support Vector Machine": "Good for high-dimensional spaces, robust to outliers",
        "Logistic Regression": "Interpretable, good baseline model",
        "K-Nearest Neighbors": "Simple, effective for small datasets",
        "Naive Bayes": "Fast, works well with categorical features"
    }
    
    for model_name, accuracy in models_sorted:
        desc = model_descriptions.get(model_name, "General purpose classifier")
        md_content += f"| {model_name} | {accuracy:.4f} | Supervised | {desc} |\n"
    
    md_content += f"| K-Means | {model_results['silhouette_avg']:.4f} | Unsupervised | Clustering quality (Silhouette Score) |\n"

    md_content += f"""
### Best Performing Model: **{model_results['best_model']}**
- **Accuracy:** {model_results['best_accuracy']:.4f}
- **Expected Performance:** {model_results['best_accuracy']:.2%}
- **Suitable for:** Production deployment with high accuracy requirements

### Confusion Matrices
Detailed confusion matrices for each model showing true vs predicted classifications:

| Model | Confusion Matrix |
|-------|------------------|
"""

    # Add confusion matrices
    for model_name in model_results['accuracies'].keys():
        filename = model_name.lower().replace(' ', '_').replace('-', '_')
        cm_path = f"{output_folder}/Confusion_Matrices/confusion_matrix_{filename}.png"
        md_content += f"| {model_name} | ![]({cm_path}) |\n"

    md_content += f"""
### K-Means Clustering Visualization
Unsupervised clustering analysis to identify natural groupings in the data:

![]({output_folder}/Model_Plots/kmeans_clustering.png)

*Figure 7: K-Means clustering results visualized using PCA (2D projection)*

**Silhouette Score:** {model_results['silhouette_avg']:.4f}  
*Interpretation:* {get_silhouette_interpretation(model_results['silhouette_avg'])}

---

## Model Interpretation

### Feature Importance
Key features influencing AQI predictions:

![]({output_folder}/Model_Plots/feature_importance.png)

*Figure 8: Feature importance from Random Forest model*

**Top 3 Most Important Features:**
1. **PM2.5** - Primary indicator for AQI calculation
2. **PM10** - Coarse particulate matter strongly correlated with PM2.5
3. **Temperature** - Affects pollutant dispersion and chemical reactions

### AQI Distribution Visualization
Overall distribution of air quality categories:

![]({output_folder}/Model_Plots/aqi_distribution_pie.png)

*Figure 9: Distribution of AQI categories in the dataset*

---

## Health Impact Analysis

### Health Implications by AQI Category
| AQI Category | PM2.5 Range | Health Impact | Recommended Actions |
|--------------|-------------|---------------|---------------------|
"""

    # Add health impact table
    for health_item in interpretation_summary['health_impact']:
        md_content += f"""| {health_item['Category']} | {health_item['PM2.5_Range']} | {health_item['Health_Impact']} | {health_item['Recommendation']} |
"""

    md_content += f"""
### Public Health Recommendations
1. **High-Risk Groups:** Elderly, children, and individuals with respiratory conditions should monitor AQI daily
2. **Outdoor Activities:** Schedule during periods of "Good" or "Moderate" AQI
3. **Indoor Air Quality:** Use air purifiers during "Unhealthy" or "Hazardous" conditions
4. **Emergency Preparedness:** Have masks (N95/KN95) available for hazardous conditions

---

## Recommendations

### 1. Immediate Actions for {interpretation_summary['key_findings']['country_highest_aqi']}
**Priority Level:** High  
**PM2.5 Level:** {interpretation_summary['key_findings']['highest_aqi_value']:.1f} µg/m³

**Recommended Actions:**
- Implement emergency air quality measures
- Increase industrial emission monitoring
- Launch public awareness campaigns
- Deploy additional air quality monitoring stations

### 2. Seasonal Strategy
**Focus Season:** {interpretation_summary['key_findings']['worst_season']}

**Seasonal Measures:**
- Enhanced monitoring during high-pollution seasons
- Seasonal emission controls for industries
- Agricultural burning regulations
- Public transportation incentives

### 3. Long-Term Environmental Strategies

#### A. Industrial Emission Control
- Stricter emissions standards for industries
- Promotion of cleaner technologies
- Regular monitoring and enforcement
- Green certifications for compliant industries

#### B. Transportation Management
- Promotion of public transportation
- Electric vehicle incentives
- Low-emission zones in urban centers
- Vehicle emission testing programs

#### C. Urban Planning
- Increase urban green spaces
- Green belts around industrial areas
- Smart city planning for pollution dispersion
- Building codes for better ventilation

#### D. Renewable Energy
- Solar and wind energy subsidies
- Phase-out of coal power plants
- Energy-efficient building standards
- Smart grid implementation

#### E. Public Awareness
- Real-time air quality monitoring apps
- Educational campaigns in schools
- Workplace air quality guidelines
- Community-based monitoring programs

### 4. Policy Recommendations
1. **National Air Quality Standards:** Align with WHO guidelines
2. **Cross-Border Cooperation:** Regional air quality management
3. **Research Funding:** Support for air pollution research
4. **Incentive Programs:** Tax benefits for green initiatives

---

## Technical Implementation

### Model Deployment Architecture