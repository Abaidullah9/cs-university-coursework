import pandas as pd
import numpy as np
import io
import requests
import os
import argparse
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle, Circle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier


def analyze_and_clean_data(source, save_path):
    print("--- 1. LOADING DATA ---")
    df = None
    try:
        if isinstance(source, str) and (source.startswith("http://") or source.startswith("https://")):
            print("🌐 Detected web link — downloading...")
            r = requests.get(source, timeout=30)
            r.raise_for_status()
            try:
                df = pd.read_csv(io.StringIO(r.content.decode('utf-8')))
            except Exception:
                df = pd.read_excel(io.BytesIO(r.content))
        else:
            print("💻 Detected local file — reading from disk...")
            source = str(source).strip('"').strip("'")
            if source.lower().endswith('.csv'):
                df = pd.read_csv(source)
            elif source.lower().endswith(('.xls', '.xlsx')):
                df = pd.read_excel(source)
            else:
                raise ValueError('File must be .csv or .xlsx')

        print(f"✅ Data loaded. Shape: {df.shape}")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        raise

    # Basic diagnosis
    missing = df.isnull().sum().sum()
    duplicates = df.duplicated().sum()
    whitespace_cols = {}
    for col in df.select_dtypes(include=['object']):
        cnt = df[col].apply(lambda x: isinstance(x, str) and str(x).strip() == '').sum()
        if cnt:
            whitespace_cols[col] = cnt

    print(f"Missing values: {missing} | Duplicates: {duplicates} | Columns with hidden whitespace: {len(whitespace_cols)}")

    # Cleaning
    clean_df = df.copy()
    clean_df = clean_df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
    clean_df.replace('', np.nan, inplace=True)
    if duplicates > 0:
        clean_df.drop_duplicates(inplace=True)

    num_cols = clean_df.select_dtypes(include=['number']).columns
    cat_cols = clean_df.select_dtypes(include=['object']).columns
    for col in num_cols:
        if clean_df[col].isnull().sum() > 0:
            clean_df[col].fillna(clean_df[col].median(), inplace=True)
    for col in cat_cols:
        if clean_df[col].isnull().sum() > 0:
            clean_df[col].fillna('Unknown', inplace=True)

    try:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
    except Exception:
        pass
    clean_df.to_csv(save_path, index=False)
    print(f"✅ Cleaned data saved to: {save_path}")
    return clean_df


def categorize_aqi(pm25):
    try:
        v = float(pm25)
    except Exception:
        return 'Unknown'
    if v <= 12.0:
        return 'Good'
    if v <= 35.4:
        return 'Moderate'
    if v <= 55.4:
        return 'Unhealthy for Sensitive'
    if v <= 150.4:
        return 'Unhealthy'
    if v <= 250.4:
        return 'Very Unhealthy'
    return 'Hazardous'


def prepare_features(df, features=None):
    if features is None:
        features = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind Speed']
    if 'AQI_Category' not in df.columns and 'PM2.5' in df.columns:
        df['AQI_Category'] = df['PM2.5'].apply(categorize_aqi)
    available_features = [c for c in features if c in df.columns]
    X = df[available_features]
    le = LabelEncoder()
    y = le.fit_transform(df['AQI_Category'])
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
    return X_train, X_test, y_train, y_test, available_features, scaler, le, df


def train_and_evaluate(X_train, X_test, y_train, y_test):
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000),
        'Decision Tree': DecisionTreeClassifier(),
        'Random Forest': RandomForestClassifier(n_estimators=100),
        'SVM': SVC(),
        'KNN': KNeighborsClassifier(n_neighbors=5)
    }
    results = {}
    trained = {}
    for name, m in models.items():
        print(f"Training {name}...")
        m.fit(X_train, y_train)
        y_pred = m.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        results[name] = acc
        trained[name] = m
        print(f"  -> Accuracy: {acc:.4f}")
    return results, trained


def save_pdf_report(clean_csv, pdf_output):
    print("--- Generating PDF report ---")
    df = pd.read_csv(clean_csv)
    features = ['PM2.5', 'PM10', 'NO2', 'SO2', 'CO', 'O3', 'Temperature', 'Humidity', 'Wind Speed']
    available_features = [c for c in features if c in df.columns]

    X_train, X_test, y_train, y_test, avail, scaler, le, df = prepare_features(df, features=features)

    with PdfPages(pdf_output) as pdf:
        # Page 1: Data summary
        summary = f"Rows: {df.shape[0]}\nCols: {df.shape[1]}\nColumns: {list(df.columns)}"
        plt.figure(figsize=(10, 12)); plt.axis('off')
        plt.text(0.5, 0.95, 'Data Summary', ha='center', fontsize=16, weight='bold')
        plt.text(0.05, 0.9, summary, ha='left', va='top', fontsize=10, family='monospace')
        pdf.savefig(); plt.close()

        # Page 2: PM2.5 distribution
        plt.figure(figsize=(10, 6))
        sns.histplot(df['PM2.5'], kde=True, color='teal')
        plt.title('Distribution of PM2.5 (Cleaned Data)')
        pdf.savefig(); plt.close()

        # Page 3: Correlation heatmap
        if len(available_features) >= 2:
            plt.figure(figsize=(10, 8))
            sns.heatmap(df[available_features].corr(), annot=True, cmap='coolwarm', fmt='.2f')
            plt.title('Feature Correlation Matrix')
            pdf.savefig(); plt.close()

        # Model training results (text)
        results, _ = train_and_evaluate(X_train, X_test, y_train, y_test)
        model_text = 'Model Results:\n'
        for k, v in results.items():
            model_text += f"{k}: {v:.4f} ({v*100:.2f}%)\n"
        plt.figure(figsize=(10, 12)); plt.axis('off')
        plt.text(0.5, 0.95, 'Model Training Results', ha='center', fontsize=14, weight='bold')
        plt.text(0.05, 0.9, model_text, ha='left', va='top', fontsize=10, family='monospace')
        pdf.savefig(); plt.close()

        # Comparison bar plot
        results_df = pd.DataFrame(list(results.items()), columns=['Algorithm', 'Accuracy']).sort_values('Accuracy', ascending=False)
        plt.figure(figsize=(10, 6))
        sns.barplot(x='Accuracy', y='Algorithm', data=results_df, palette='viridis')
        plt.xlim(0, 1.0)
        for index, value in enumerate(results_df['Accuracy']):
            plt.text(value, index, f'{value:.2f}', va='center')
        pdf.savefig(); plt.close()

    print(f"✅ PDF report saved to: {pdf_output}")


def create_single_page_design(output_filename):
    COLOR_BG = "#050505"
    COLOR_ACCENT = "#FEC509"
    COLOR_TEXT_MAIN = "#FFFFFF"
    COLOR_TEXT_DIM = "#666666"

    fig, ax = plt.subplots(figsize=(16, 9), dpi=120)
    fig.patch.set_facecolor(COLOR_BG)
    ax.set_facecolor(COLOR_BG)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
    ax.text(50, 90, "STOP BUILDING LIKE IT'S 2015.", color=COLOR_TEXT_MAIN, fontsize=28, weight='bold', ha='center', va='center')
    ax.plot([50, 50], [20, 80], color="#222222", linewidth=3)
    ax.text(25, 75, "LEGACY", color=COLOR_TEXT_DIM, fontsize=20, weight='bold', ha='center')
    left_items = ["Monolithic Architecture", "sFTP Uploads", "3s+ Load Times", '"Works on my machine"']
    y_pos = 60
    for item in left_items:
        ax.add_patch(Circle((10, y_pos), 0.8, color="#333333"))
        ax.text(14, y_pos, item, color=COLOR_TEXT_DIM, fontsize=14, va='center')
        y_pos -= 10
    ax.text(75, 75, "MODERN", color=COLOR_ACCENT, fontsize=20, weight='bold', ha='center')
    right_items = ["Composable Stack", "Git Push -> Deploy", "100ms Load Times", "Works Everywhere"]
    y_pos = 60
    for item in right_items:
        ax.add_patch(Circle((60, y_pos), 0.8, color=COLOR_ACCENT))
        ax.text(64, y_pos, item, color=COLOR_TEXT_MAIN, fontsize=14, weight='bold', va='center')
        y_pos -= 10
    ax.add_patch(Rectangle((0, 0), 100, 2, color=COLOR_ACCENT))
    ax.text(95, 6, "FLUXION STUDIO", color=COLOR_ACCENT, fontsize=12, weight='bold', ha='right', va='center', alpha=0.8)
    plt.savefig(output_filename, facecolor=COLOR_BG, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"Design saved to: {output_filename}")


def main():
    p = argparse.ArgumentParser(description='Combined Air Quality: clean, model, report, design')
    p.add_argument('--source', default='global_air_quality_data_10000.csv', help='Input CSV/XLSX file or URL')
    p.add_argument('--cleaned', default='cleaned_air_quality.csv', help='Path to save cleaned CSV')
    p.add_argument('--pdf', default='ML_Analysis_Report.pdf', help='PDF report output name')
    p.add_argument('--design', default='Fluxion_X_Post_Single.png', help='Design image output')
    args = p.parse_args()

    clean_df = analyze_and_clean_data(args.source, args.cleaned)
    save_pdf_report(args.cleaned, args.pdf)
    create_single_page_design(args.design)
    print('\n🎉 All steps complete.')


if __name__ == '__main__':
    main()
