from fpdf import FPDF
import pandas as pd
import os
from datetime import datetime
import unicodedata

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'Air Quality Analysis Technical Report', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, f'Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 0, 1, 'C')
        self.ln(5)
    
    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)
    
    def chapter_body(self, body):
        # Replace bullet points with asterisks for Latin-1 compatibility
        body = body.replace('•', '*')
        body = body.replace('–', '-')
        
        self.set_font('Arial', '', 12)
        self.multi_cell(0, 8, body)
        self.ln()
    
    def add_table(self, headers, data):
        self.set_font('Arial', 'B', 11)
        col_width = 190 / len(headers)
        
        # Headers
        for header in headers:
            self.cell(col_width, 10, header, border=1, align='C')
        self.ln()
        
        # Data
        self.set_font('Arial', '', 10)
        for row in data:
            for item in row:
                # Ensure text is Latin-1 compatible
                if isinstance(item, str):
                    item = item.replace('•', '*').replace('–', '-')
                self.cell(col_width, 8, str(item), border=1, align='C')
            self.ln()
        self.ln(5)
    
    def add_image(self, image_path, x=None, w=180):
        if os.path.exists(image_path):
            if x is None:
                x = (210 - w) / 2
            self.image(image_path, x=x, y=self.get_y(), w=w)
            self.ln(h=w * 0.75)

def sanitize_text(text):
    """Remove or replace non-Latin-1 characters"""
    if not isinstance(text, str):
        return text
    
    # Replace common problematic characters
    replacements = {
        '•': '*',
        '–': '-',
        '—': '-',
        '°': ' deg',
        'µ': 'u',
        '³': '3',
        '²': '2',
        '≥': '>=',
        '≤': '<=',
        '±': '+/-'
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    # Remove any remaining non-Latin-1 characters
    text = ''.join(c for c in text if ord(c) < 256)
    
    return text

def generate_technical_report(preprocessing_info, model_results, eda_results, interpretation_summary, output_folder='PC_Plots'):
    """Generate comprehensive PDF report"""
    print("\n" + "=" * 60)
    print("GENERATING TECHNICAL REPORT")
    print("=" * 60)
    
    pdf = PDFReport()
    pdf.add_page()
    
    # Title Page
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 40, 'AIR QUALITY ANALYSIS', 0, 1, 'C')
    pdf.set_font('Arial', '', 14)
    pdf.cell(0, 10, 'Technical Report on Global Air Quality Data', 0, 1, 'C')
    pdf.ln(20)
    
    pdf.set_font('Arial', '', 12)
    intro_text = sanitize_text(
        "This report presents a comprehensive analysis of global air quality data using machine learning techniques. "
        "The analysis covers data preprocessing, exploratory data analysis, model building, and recommendations for environmental improvement."
    )
    pdf.multi_cell(0, 10, intro_text)
    
    # 1. Executive Summary
    pdf.add_page()
    pdf.chapter_title('1. EXECUTIVE SUMMARY')
    
    summary_text = sanitize_text(f"""
    This project analyzes global air quality data with {len(preprocessing_info['df'])} samples across multiple countries.
    The analysis reveals critical insights into air pollution patterns, identifies high-risk regions, and provides
    predictive models for AQI classification with up to {model_results['best_accuracy']:.2%} accuracy.
    
    Key Findings:
    * Country with highest AQI: {interpretation_summary['key_findings']['country_highest_aqi']}
    * Most accurate model: {model_results['best_model']} ({model_results['best_accuracy']:.2%})
    * Worst season for air quality: {interpretation_summary['key_findings']['worst_season']}
    * Strongest correlation: PM2.5 vs PM10 (r={interpretation_summary['key_findings']['top_pollutant_correlation']:.2f})
    """)
    
    pdf.chapter_body(summary_text)
    
    # 2. Data Preprocessing
    pdf.add_page()
    pdf.chapter_title('2. DATA PREPROCESSING & CLEANING')
    
    preprocessing_text = sanitize_text(f"""
    Dataset Overview:
    * Total samples: {len(preprocessing_info['df']):,}
    * Features: {len(preprocessing_info['feature_names'])}
    * Date range: {preprocessing_info['df']['Date'].min()} to {preprocessing_info['df']['Date'].max()}
    
    Processing Steps:
    1. Missing values handled using linear interpolation
    2. Outliers treated using IQR method
    3. AQI categories encoded: Good, Moderate, Unhealthy, Hazardous
    4. Features scaled using StandardScaler
    5. Dataset split: 80% training, 20% testing
    
    AQI Distribution:
    * Good: {interpretation_summary['data_overview']['aqi_distribution'].get('Good', 0)} samples
    * Moderate: {interpretation_summary['data_overview']['aqi_distribution'].get('Moderate', 0)} samples
    * Unhealthy: {interpretation_summary['data_overview']['aqi_distribution'].get('Unhealthy', 0)} samples
    * Hazardous: {interpretation_summary['data_overview']['aqi_distribution'].get('Hazardous', 0)} samples
    """)
    
    pdf.chapter_body(preprocessing_text)
    
    # 3. EDA Results
    pdf.add_page()
    pdf.chapter_title('3. EXPLORATORY DATA ANALYSIS')
    
    eda_text = sanitize_text("""
    Exploratory Data Analysis revealed important patterns and relationships in the air quality data:
    
    * Strong correlation between PM2.5 and PM10 pollutants
    * Clear seasonal patterns in air pollution levels
    * Significant variations in air quality across different countries
    * Relationships between weather conditions and pollutant concentrations
    """)
    
    pdf.chapter_body(eda_text)
    
    # Try to add plots if they exist
    try:
        # Add correlation heatmap
        correlation_plot = os.path.join(output_folder, 'EDA_Plots', 'correlation_heatmap.png')
        if os.path.exists(correlation_plot):
            pdf.add_image(correlation_plot)
        
        # Add top countries plot
        top_countries_plot = os.path.join(output_folder, 'EDA_Plots', 'top_countries_highest_aqi.png')
        if os.path.exists(top_countries_plot):
            pdf.add_image(top_countries_plot)
    except Exception as e:
        print(f"  ⚠ Could not add EDA plots: {e}")
    
    # 4. Model Performance
    pdf.add_page()
    pdf.chapter_title('4. MODEL PERFORMANCE')
    
    # Model accuracy table
    headers = ['Model', 'Accuracy', 'Type']
    data = []
    for model_name, accuracy in model_results['accuracies'].items():
        data.append([model_name, f"{accuracy:.4f}", "Supervised"])
    data.append(['K-Means', f"{model_results['silhouette_avg']:.4f}", "Unsupervised (Silhouette)"])
    
    pdf.add_table(headers, data)
    
    model_perf_text = sanitize_text(f"""
    Model Performance Summary:
    
    * Total Models Evaluated: 6 (5 supervised, 1 unsupervised)
    * Best Performing Model: {model_results['best_model']}
    * Highest Accuracy Achieved: {model_results['best_accuracy']:.2%}
    * K-Means Clustering Quality: {model_results['silhouette_avg']:.4f} (Silhouette Score)
    
    All supervised models were evaluated using standard metrics including accuracy, precision, recall, and F1-score.
    Confusion matrices for each model are available in the output folder.
    """)
    
    pdf.chapter_body(model_perf_text)
    
    try:
        # Add accuracy comparison plot
        accuracy_plot = os.path.join(output_folder, 'Model_Plots', 'model_accuracy_comparison.png')
        if os.path.exists(accuracy_plot):
            pdf.add_image(accuracy_plot)
    except Exception as e:
        print(f"  ⚠ Could not add accuracy plot: {e}")
    
    # 5. Health Impact Analysis
    pdf.add_page()
    pdf.chapter_title('5. HEALTH IMPACT ANALYSIS')
    
    health_headers = ['AQI Category', 'PM2.5 Range', 'Percentage', 'Health Impact']
    health_data = []
    for health_item in interpretation_summary['health_impact']:
        health_data.append([
            health_item['Category'],
            health_item['PM2.5_Range'],
            f"{health_item['Percentage']:.1f}%",
            sanitize_text(health_item['Health_Impact'][:50]) + "..."
        ])
    
    pdf.add_table(health_headers, health_data)
    
    health_text = sanitize_text("""
    Health Impact Analysis:
    
    Based on the AQI categories and their corresponding PM2.5 concentrations, the following health impacts were identified:
    
    * Good (0-35 ug/m3): Minimal health risk, ideal for outdoor activities
    * Moderate (36-75 ug/m3): Mild risk for sensitive groups
    * Unhealthy (76-115 ug/m3): Significant risk for sensitive groups
    * Hazardous (>115 ug/m3): Severe risk for entire population
    
    These categories help in understanding the public health implications of air pollution levels.
    """)
    
    pdf.chapter_body(health_text)
    
    try:
        # Add AQI distribution pie chart
        aqi_pie_plot = os.path.join(output_folder, 'Model_Plots', 'aqi_distribution_pie.png')
        if os.path.exists(aqi_pie_plot):
            pdf.add_image(aqi_pie_plot)
    except Exception as e:
        print(f"  ⚠ Could not add AQI pie chart: {e}")
    
    # 6. Recommendations
    pdf.add_page()
    pdf.chapter_title('6. ENVIRONMENTAL IMPROVEMENT STRATEGIES')
    
    recommendations_text = sanitize_text("""
    Based on the analysis, the following strategies are recommended:
    
    1. Industrial Emission Control:
       Implement stricter emissions standards for industries, promote cleaner technologies, 
       and enforce regular monitoring.
    
    2. Transportation Management:
       Promote public transportation, implement vehicle emission testing, 
       encourage electric vehicles, and create low-emission zones.
    
    3. Urban Green Spaces:
       Increase urban forestry, create green belts, and maintain parks 
       to naturally filter air pollutants.
    
    4. Renewable Energy Promotion:
       Subsidize solar and wind energy, phase out coal power plants, 
       and promote energy-efficient buildings.
    
    5. Public Awareness & Monitoring:
       Implement real-time air quality monitoring systems, 
       public alerts, and educational campaigns.
    """)
    
    pdf.chapter_body(recommendations_text)
    
    # 7. Technical Recommendations
    pdf.add_page()
    pdf.chapter_title('7. TECHNICAL RECOMMENDATIONS')
    
    tech_recommendations = sanitize_text(f"""
    For Deployment:
    * Recommended model: {model_results['best_model']}
    * Expected accuracy: {model_results['best_accuracy']:.2%}
    * Critical features to monitor: PM2.5, PM10, Temperature
    
    For {interpretation_summary['key_findings']['country_highest_aqi']}:
    * Immediate intervention required
    * PM2.5 levels: {interpretation_summary['key_findings']['highest_aqi_value']:.1f} ug/m3
    * Implement emergency air quality measures
    
    Seasonal Strategy:
    * Increase monitoring during {interpretation_summary['key_findings']['worst_season']}
    * Implement seasonal emission controls
    
    Data Collection Improvements:
    * Increase monitoring station density in high-pollution areas
    * Implement real-time data collection systems
    * Standardize measurement protocols across regions
    """)
    
    pdf.chapter_body(tech_recommendations)
    
    # 8. Conclusion
    pdf.add_page()
    pdf.chapter_title('8. CONCLUSION')
    
    conclusion_text = sanitize_text("""
    This project successfully demonstrated the application of machine learning techniques 
    to analyze and predict air quality levels. The analysis provides valuable insights 
    for policymakers, environmental agencies, and public health officials.
    
    Key contributions:
    * Comprehensive analysis of global air quality data
    * Development of accurate predictive models
    * Identification of high-risk regions and seasons
    * Practical recommendations for air quality improvement
    
    The findings can be used to develop targeted interventions and improve 
    air quality monitoring systems worldwide.
    """)
    
    pdf.chapter_body(conclusion_text)
    
    # Save the PDF
    report_path = 'technical_report.pdf'
    try:
        pdf.output(report_path)
        print(f"\n✓ Technical report generated: {report_path}")
        
        # Generate detailed CSV report
        csv_path = generate_detailed_csv_report(preprocessing_info, model_results, interpretation_summary)
        print(f"✓ Detailed CSV report generated: {csv_path}")
        
    except Exception as e:
        print(f"\n⚠ Warning: Could not generate PDF report: {e}")
        print("  Generating simplified text report instead...")
        generate_text_report(preprocessing_info, model_results, interpretation_summary)
        report_path = None
    
    return report_path

def generate_detailed_csv_report(preprocessing_info, model_results, interpretation_summary):
    """Generate detailed CSV report"""
    # Create comprehensive report data
    report_data = {
        'Project': ['Air Quality Analysis'],
        'Date': [datetime.now().strftime("%Y-%m-%d")],
        'Total_Samples': [len(preprocessing_info['df'])],
        'Features_Processed': [len(preprocessing_info['feature_names'])],
        'Country_Highest_AQI': [interpretation_summary['key_findings']['country_highest_aqi']],
        'Highest_AQI_Value': [interpretation_summary['key_findings']['highest_aqi_value']],
        'Best_Model': [model_results['best_model']],
        'Best_Accuracy': [model_results['best_accuracy']],
        'KMeans_Silhouette': [model_results['silhouette_avg']],
        'Worst_Season': [interpretation_summary['key_findings']['worst_season']],
        'Correlation_PM25_PM10': [interpretation_summary['key_findings']['top_pollutant_correlation']]
    }
    
    # Add model accuracies
    for model_name, accuracy in model_results['accuracies'].items():
        report_data[f'{model_name}_Accuracy'] = [accuracy]
    
    # Add AQI distribution
    for category, count in interpretation_summary['data_overview']['aqi_distribution'].items():
        report_data[f'AQI_{category}'] = [count]
    
    # Create DataFrame and save
    report_df = pd.DataFrame(report_data)
    csv_path = 'detailed_project_report.csv'
    report_df.to_csv(csv_path, index=False)
    
    return csv_path

def generate_text_report(preprocessing_info, model_results, interpretation_summary):
    """Generate a simple text report as fallback"""
    text_report = f"""
    ============================================
    AIR QUALITY ANALYSIS - TECHNICAL REPORT
    Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    ============================================

    1. EXECUTIVE SUMMARY
    --------------------
    This project analyzed global air quality data with {len(preprocessing_info['df'])} samples.
    Best model accuracy: {model_results['best_accuracy']:.2%}
    Country with highest AQI: {interpretation_summary['key_findings']['country_highest_aqi']}
    Worst season: {interpretation_summary['key_findings']['worst_season']}

    2. MODEL PERFORMANCE
    --------------------
    """
    
    for model_name, accuracy in model_results['accuracies'].items():
        text_report += f"    {model_name}: {accuracy:.4f}\n"
    
    text_report += f"    K-Means Silhouette Score: {model_results['silhouette_avg']:.4f}\n\n"
    
    text_report += f"""
    3. AQI DISTRIBUTION
    -------------------
    """
    
    for category, count in interpretation_summary['data_overview']['aqi_distribution'].items():
        percentage = (count / len(preprocessing_info['df'])) * 100
        text_report += f"    {category}: {count} samples ({percentage:.1f}%)\n"
    
    text_report += f"""
    4. KEY FINDINGS
    ---------------
    * Highest PM2.5: {interpretation_summary['key_findings']['highest_aqi_value']:.1f} ug/m3
    * PM2.5-PM10 Correlation: {interpretation_summary['key_findings']['top_pollutant_correlation']:.2f}
    * Best Model: {model_results['best_model']}
    """
    
    # Save text report
    with open('technical_report.txt', 'w', encoding='utf-8') as f:
        f.write(text_report)
    
    print("✓ Text report generated: technical_report.txt")
    
    return 'technical_report.txt'