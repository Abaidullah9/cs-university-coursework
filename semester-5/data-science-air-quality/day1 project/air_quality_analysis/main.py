"""
Main execution file for Air Quality Analysis Project
"""

import warnings
warnings.filterwarnings("ignore")

def main():
    """Main execution function"""
    print("=" * 70)
    print("AIR QUALITY ANALYSIS PROJECT")
    print("Organized by Deliverables")
    print("=" * 70)
    
    try:
        # Import modules
        from utils import create_output_folders
        from data_preprocessing import load_and_preprocess_data
        from exploratory_data_analysis import perform_eda
        from model_building import build_and_evaluate_models
        from model_interpretation import interpret_models_and_recommend
        
        # Step 1: Create output folders
        print("\n📁 Creating output directory structure...")
        output_folder = create_output_folders()
        print(f"✓ Output folder created: {output_folder}")
        
        # DELIVERABLE 1: Data Preprocessing & Cleaning
        print("\n" + "=" * 70)
        print("DELIVERABLE 1: DATA PREPROCESSING & CLEANING")
        print("=" * 70)
        preprocessing_info = load_and_preprocess_data(output_folder=output_folder)
        
        # DELIVERABLE 2: Exploratory Data Analysis
        print("\n" + "=" * 70)
        print("DELIVERABLE 2: EXPLORATORY DATA ANALYSIS")
        print("=" * 70)
        eda_results = perform_eda(preprocessing_info["df"], output_folder)
        
        # DELIVERABLE 3: Model Building & Prediction
        print("\n" + "=" * 70)
        print("DELIVERABLE 3: MODEL BUILDING & PREDICTION")
        print("=" * 70)
        model_results = build_and_evaluate_models(preprocessing_info, output_folder)
        
        # DELIVERABLE 4: Model Interpretation & Recommendations
        print("\n" + "=" * 70)
        print("DELIVERABLE 4: MODEL INTERPRETATION & RECOMMENDATIONS")
        print("=" * 70)
        interpretation_summary = interpret_models_and_recommend(
            preprocessing_info,
            model_results,
            eda_results,
            output_folder
        )
        
        # Final Summary
        print("\n" + "=" * 70)
        print("PROJECT EXECUTION COMPLETE!")
        print("=" * 70)
        
        print("\n✅ ALL DELIVERABLES COMPLETED:")
        print("1. ✓ Data Preprocessing & Cleaning")
        print("   a. ✓ Handle missing values (interpolation)")
        print("   b. ✓ Detect and handle outliers (IQR method)")
        print("   c. ✓ Encode AQI into categories: Good, Moderate, Unhealthy, Hazardous")
        print("   d. ✓ Scale numerical features (Standardization)")
        print("   e. ✓ Split dataset into 80% training and 20% testing")
        
        print("\n2. ✓ Exploratory Data Analysis (EDA)")
        print("   a. ✓ Univariate Analysis")
        print("   b. ✓ Bivariate Analysis")
        print("   c. ✓ Correlation Analysis")
        print("   d. ✓ Comparative Analysis")
        print("   e. ✓ Identify cycles (Temporal Analysis)")
        
        print("\n3. ✓ Model Building & Prediction")
        print("   a. ✓ Applied 5 machine learning algorithms:")
        print("      - K-Nearest Neighbors")
        print("      - Naive Bayes")
        print("      - Random Forest")
        print("      - Logistic Regression")
        print("      - Support Vector Machine")
        print("   b. ✓ Evaluated each model with appropriate metrics")
        print("   c. ✓ Applied K-Means Clustering (6th algorithm)")
        
        print("\n4. ✓ Model Interpretation and Recommendations")
        print("   a. ✓ Prepared technical findings")
        print("   b. ✓ Described impact of pollutants on health")
        print("   c. ✓ Suggested strategies for environmental improvement")
        
        print(f"\n📁 OUTPUT FILES GENERATED in '{output_folder}':")
        print("   • EDA_Plots/ - All exploratory data analysis visualizations")
        print("   • Model_Plots/ - Model performance and feature importance plots")
        print("   • Confusion_Matrices/ - Confusion matrices for all models")
        print("   • Results/ - Model metrics and classification reports")
        print("   • Cleaned_Data/ - Cleaned dataset (cleaned_air_quality_data.csv)")
        
        print(f"\n📈 MODEL PERFORMANCE SUMMARY:")
        print(f"   • Best Model: {model_results['best_model']}")
        print(f"   • Best Accuracy: {model_results['best_accuracy']:.4f}")
        print(f"   • K-Means Silhouette Score: {model_results['silhouette_avg']:.4f}")
        
        print("\n🌍 KEY FINDINGS:")
        print(f"   • Country with highest AQI: {interpretation_summary['key_findings']['country_highest_aqi']}")
        print(f"   • Highest AQI value: {interpretation_summary['key_findings']['highest_aqi_value']:.1f} µg/m³")
        print(f"   • Worst season: {interpretation_summary['key_findings']['worst_season']}")
        
        print("\n✅ Project completed successfully!")
        
    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}")
        print("Please ensure 'global_air_quality_data_10000.csv' is in the current directory.")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()