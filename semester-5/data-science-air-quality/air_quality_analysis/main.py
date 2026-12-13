#!/usr/bin/env python3
"""
Main execution file for Air Quality Analysis Project
Organized by deliverables with comprehensive reporting
"""

import warnings
warnings.filterwarnings("ignore")

# Import custom modules
from utils import create_output_folders
from data_preprocessing import load_and_preprocess_data
from exploratory_data_analysis import perform_eda
from model_building import build_and_evaluate_models
from model_interpretation import interpret_models_and_recommend
from generate_report import generate_technical_report, generate_text_report


def main():
    """Main execution function"""

    print("=" * 70)
    print("AIR QUALITY ANALYSIS PROJECT")
    print("Organized by Deliverables with Comprehensive Reporting")
    print("=" * 70)

    # Step 1: Create output folders
    print("\n📁 Creating output directory structure...")
    output_folder = create_output_folders()
    print(f"✓ Output folder created: {output_folder}")

    try:
        # Deliverable 1: Data Preprocessing
        print("\n" + "=" * 70)
        print("DELIVERABLE 1: DATA PREPROCESSING & CLEANING")
        print("=" * 70)
        preprocessing_info = load_and_preprocess_data()

        # Deliverable 2: Exploratory Data Analysis
        print("\n" + "=" * 70)
        print("DELIVERABLE 2: EXPLORATORY DATA ANALYSIS")
        print("=" * 70)
        eda_results = perform_eda(preprocessing_info["df"], output_folder)

        # Deliverable 3: Model Building
        print("\n" + "=" * 70)
        print("DELIVERABLE 3: MODEL BUILDING & PREDICTION")
        print("=" * 70)
        model_results = build_and_evaluate_models(preprocessing_info, output_folder)

        # Deliverable 4: Model Interpretation
        print("\n" + "=" * 70)
        print("DELIVERABLE 4: MODEL INTERPRETATION & RECOMMENDATIONS")
        print("=" * 70)
        interpretation_summary = interpret_models_and_recommend(
            preprocessing_info,
            model_results,
            eda_results,
            output_folder
        )

        # Deliverable 5: Report Generation
        print("\n" + "=" * 70)
        print("GENERATING COMPREHENSIVE TECHNICAL REPORT")
        print("=" * 70)

        try:
            report_path = generate_technical_report(
                preprocessing_info,
                model_results,
                eda_results,
                interpretation_summary,
                output_folder
            )

            if report_path:
                print(f"✓ Technical report generated: {report_path}")
            else:
                print("✓ Fallback text report generated: technical_report.txt")

        except Exception as e:
            print(f"⚠ Report generation encountered an error: {e}")
            print("  Generating simplified text report instead...")
            generate_text_report(
                preprocessing_info,
                model_results,
                interpretation_summary
            )
            report_path = "technical_report.txt"

        # Final Summary
        print("\n" + "=" * 70)
        print("PROJECT EXECUTION COMPLETE!")
        print("=" * 70)

        print("\n📊 DELIVERABLES COMPLETED:")
        print("  1. ✓ Data Preprocessing & Cleaning")
        print("  2. ✓ Exploratory Data Analysis (EDA)")
        print("  3. ✓ Model Building & Prediction (5+ algorithms)")
        print("  4. ✓ Model Interpretation & Recommendations")

        print("\n📁 OUTPUT FILES GENERATED:")
        print(f"  • Technical Report: {report_path}")
        print("  • Detailed CSV Report: detailed_project_report.csv")
        print(f"  • All plots saved to: {output_folder}/")
        print(f"  • Model results saved to: {output_folder}/Results/")

        print("\n📈 MODEL PERFORMANCE SUMMARY:")
        print(f"  • Best Model: {model_results['best_model']}")
        print(f"  • Best Accuracy: {model_results['best_accuracy']:.4f}")
        print(f"  • K-Means Silhouette Score: {model_results['silhouette_avg']:.4f}")

        print("\n🌍 KEY FINDINGS:")
        print(f"  • Country with highest AQI: {interpretation_summary['key_findings']['country_highest_aqi']}")
        print(f"  • Highest AQI value: {interpretation_summary['key_findings']['highest_aqi_value']:.1f} µg/m³")
        print(f"  • Worst season: {interpretation_summary['key_findings']['worst_season']}")

        print("\n✅ All deliverables completed successfully!")

    except FileNotFoundError as e:
        print(f"\n❌ ERROR: {e}")
        print("Please ensure 'global_air_quality_data_10000.csv' is in the current directory.")

    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
