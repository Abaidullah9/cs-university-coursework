"""
Complete and precise project pipeline for Global Air Quality CCP.

Outputs:
 - /mnt/data/air_quality_complete_outputs/
    - plots/
    - models/
    - tables/ (CSV metrics, feature importances)
    - report.md (auto-generated summary)
    - preprocessed_data.csv

Notes:
 - Expects dataset at /mnt/data/global_air_quality_data_10000.csv
 - Requires: pandas, numpy, matplotlib, seaborn, scikit-learn, joblib, tabulate
"""

import os
import warnings
warnings.filterwarnings("ignore")
RANDOM_STATE = 42

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate
from datetime import datetime

from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.preprocessing import StandardScaler, RobustScaler, OneHotEncoder, OrdinalEncoder
from sklearn.model_selection import train_test_split, cross_val_score, RandomizedSearchCV, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.feature_selection import mutual_info_regression
from sklearn.inspection import permutation_importance
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, classification_report, accuracy_score
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.linear_model import LinearRegression, Ridge, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, RandomForestClassifier
from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR, SVC
from sklearn.naive_bayes import GaussianNB
import joblib

# ---------- Paths ----------
DATA_PATH = "global_air_quality_data_10000.csv"
OUT_DIR = "data/air_quality_complete_outputs"
PLOTS_DIR = os.path.join(OUT_DIR, "plots")
MODELS_DIR = os.path.join(OUT_DIR, "models")
TABLES_DIR = os.path.join(OUT_DIR, "tables")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(TABLES_DIR, exist_ok=True)

# ---------- Helpers ----------
def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    print(f"Loaded {path} with shape {df.shape}")
    return df

def standardize_column_names(df):
    # unify common variants to canonical names expected downstream
    mapping = {}
    cols = df.columns.tolist()
    for c in cols:
        low = c.strip().lower().replace("-", " ").replace("_", " ").replace(".", " ")
        if "pm2" in low and "pm2" not in mapping:
            if "pm2.5" in low or "pm2_5" in low or "pm2 5" in low:
                mapping[c] = "PM2.5"
        if "pm10" in low:
            mapping[c] = "PM10"
        if "no2" in low:
            mapping[c] = "NO2"
        if "so2" in low:
            mapping[c] = "SO2"
        if "co" == low or low == "co":
            mapping[c] = "CO"
        if "o3" in low or "ozone" in low:
            mapping[c] = "O3"
        if "temp" in low and "temp" not in mapping:
            mapping[c] = "Temperature"
        if "humid" in low:
            mapping[c] = "Humidity"
        if "wind" in low:
            mapping[c] = "Wind Speed"
        if "city" in low:
            mapping[c] = "City"
        if "country" in low:
            mapping[c] = "Country"
        if "date" in low:
            mapping[c] = "Date"
    df = df.rename(columns=mapping)
    return df

def parse_and_engineer_dates(df, date_col="Date"):
    if date_col in df.columns:
        df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
        # if parsing failed, allow YYYY-MM-DD numeric strings etc.
        df["year"] = df[date_col].dt.year
        df["month"] = df[date_col].dt.month
        df["day"] = df[date_col].dt.day
        df["dayofweek"] = df[date_col].dt.dayofweek
        df["is_weekend"] = df["dayofweek"].isin([5,6]).astype(int)
    else:
        # create placeholder date-time features if absent
        df["year"] = df.get("year", np.nan)
        df["month"] = df.get("month", np.nan)
    return df

def clean_numeric_columns(df):
    # convert common numeric columns stored as strings to numeric
    for c in df.columns:
        if df[c].dtype == object and c not in ["City","Country","Date"]:
            # strip non-numeric chars except . and -
            df[c] = df[c].astype(str).str.replace(r"[^\d\.\-]", "", regex=True)
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def impute_numeric(df, strategy="median"):
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    try:
        imputer = SimpleImputer(strategy=strategy)
        df[num_cols] = imputer.fit_transform(df[num_cols])
    except Exception:
        # fallback to KNN
        imputer = KNNImputer(n_neighbors=5)
        df[num_cols] = imputer.fit_transform(df[num_cols])
    return df

def summarize_missingness(df):
    miss = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes.astype(str),
        "missing_count": df.isnull().sum(),
        "missing_pct": (df.isnull().mean() * 100).round(2)
    }).sort_values("missing_pct", ascending=False)
    miss.to_csv(os.path.join(TABLES_DIR, "missingness_summary.csv"), index=False)
    return miss

def detect_outliers_iqr(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return lower, upper

def winsorize(df, column):
    lower, upper = detect_outliers_iqr(df, column)
    df[column] = np.where(df[column] < lower, lower, df[column])
    df[column] = np.where(df[column] > upper, upper, df[column])
    return df

def aqi_category_from_pm25(pm25):
    # WHO-like breakpoints
    if pm25 <= 12.0:
        return "Good"
    elif pm25 <= 35.4:
        return "Moderate"
    elif pm25 <= 55.4:
        return "Unhealthy for Sensitive"
    elif pm25 <= 150.4:
        return "Unhealthy"
    else:
        return "Hazardous"

def basic_eda_plots(df, numeric_cols, outdir=PLOTS_DIR):
    # Histogram + boxplot for each numeric
    for c in numeric_cols:
        plt.figure(figsize=(10,4))
        plt.subplot(1,2,1)
        sns.histplot(df[c].dropna(), kde=True)
        plt.title(f"{c} distribution")
        plt.subplot(1,2,2)
        sns.boxplot(x=df[c].dropna())
        plt.title(f"{c} boxplot")
        plt.tight_layout()
        plt.savefig(os.path.join(outdir, f"{c}_dist_box.png"))
        plt.close()
    # Correlation heatmap
    plt.figure(figsize=(10,8))
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="vlag")
    plt.title("Numeric feature correlation")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "correlation_heatmap.png"))
    plt.close()

def plot_city_time_series(df, city_col="City", outdir=PLOTS_DIR, max_cities=4):
    if city_col not in df.columns or "Date" not in df.columns:
        return
    import re
    top_cities = df[city_col].value_counts().nlargest(max_cities).index.tolist()
    for city in top_cities:
        city_df = df[df[city_col] == city].sort_values("Date")
        if city_df.shape[0] < 5:
            continue
        plt.figure(figsize=(10,3))
        plt.plot(city_df["Date"], city_df.get("PM2.5", pd.Series(np.nan, index=city_df.index)), marker=".", linewidth=1)
        plt.title(f"PM2.5 over time - {city} (n={city_df.shape[0]})")
        plt.xlabel("Date")
        plt.ylabel("PM2.5")
        plt.tight_layout()
        safe_city = re.sub(r'[^A-Za-z0-9_\-\.]', '_', str(city))
        plt.savefig(os.path.join(outdir, f"time_series_pm25_{safe_city}.png"))
        plt.close()

def prepare_model_data(df, drop_city_country=False):
    # Select features
    cand_features = ["PM10","NO2","SO2","CO","O3","Temperature","Humidity","Wind Speed","year","month","day","dayofweek","is_weekend"]
    features = [c for c in cand_features if c in df.columns]
    X = df[features].copy()
    y_reg = df["PM2.5"].copy()
    # classification target
    y_clf = df["PM2.5"].apply(aqi_category_from_pm25)
    return X, y_reg, y_clf

def feature_selection_mutual_info(X, y, k=8):
    # drop columns with no variance
    Xc = X.loc[:, X.nunique() > 1]
    mi = mutual_info_regression(Xc.fillna(0), y.fillna(y.median()), random_state=RANDOM_STATE)
    mi_s = pd.Series(mi, index=Xc.columns).sort_values(ascending=False)
    mi_s.to_csv(os.path.join(TABLES_DIR, "mutual_info_features.csv"))
    selected = mi_s.head(k).index.tolist()
    return selected, mi_s

def build_preprocessor(numeric_features):
    # Numeric pipeline: impute (median), robust scale
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", RobustScaler())
    ])
    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_pipeline, numeric_features)
    ], remainder="drop")
    return preprocessor

def evaluate_regression_cv(model, X, y, cv=5):
    scoring = ["neg_mean_absolute_error","neg_mean_squared_error","r2"]
    res_mae = -cross_val_score(model, X, y, cv=cv, scoring="neg_mean_absolute_error", n_jobs=-1)
    res_mse = -cross_val_score(model, X, y, cv=cv, scoring="neg_mean_squared_error", n_jobs=-1)
    res_r2 = cross_val_score(model, X, y, cv=cv, scoring="r2", n_jobs=-1)
    return {"MAE_mean": res_mae.mean(), "RMSE_mean": np.sqrt(res_mse.mean()), "R2_mean": res_r2.mean()}

def regression_pipeline_and_models(X, y, outdir=OUT_DIR):
    # Select numeric columns
    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)

    # Define model candidates
    models = {
        "LinearRegression": LinearRegression(),
        "Ridge": Ridge(alpha=1.0, random_state=RANDOM_STATE),
        "RandomForest": RandomForestRegressor(n_estimators=150, random_state=RANDOM_STATE, n_jobs=-1),
        "GradientBoosting": GradientBoostingRegressor(n_estimators=150, random_state=RANDOM_STATE),
        "KNN": KNeighborsRegressor(n_neighbors=5),
        "SVR": SVR()
    }

    cv_results = []
    # Train-test split (final holdout)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=RANDOM_STATE)

    # Fit each model pipeline, evaluate CV + holdout
    for name, estimator in models.items():
        pipe = Pipeline(steps=[("pre", preprocessor), ("model", estimator)])
        print(f"Fitting {name} ...")
        # Cross-val on training set
        cv_metrics = evaluate_regression_cv(pipe, X_train, y_train, cv=5)
        pipe.fit(X_train, y_train)
        preds = pipe.predict(X_test)
        mae = mean_absolute_error(y_test, preds)
        mse = mean_squared_error(y_test, preds)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, preds)
        cv_results.append({
            "model": name,
            "cv_MAE": cv_metrics["MAE_mean"],
            "cv_RMSE": cv_metrics["RMSE_mean"],
            "cv_R2": cv_metrics["R2_mean"],
            "test_MAE": mae,
            "test_RMSE": rmse,
            "test_R2": r2
        })
        # Save model pipeline
        joblib.dump(pipe, os.path.join(MODELS_DIR, f"{name}_reg_pipeline.joblib"))
        # Save predictions on test
        pd.DataFrame({"y_true": y_test, "y_pred": preds}).to_csv(os.path.join(TABLES_DIR, f"preds_{name}.csv"), index=False)
    cv_df = pd.DataFrame(cv_results).sort_values("test_RMSE")
    cv_df.to_csv(os.path.join(TABLES_DIR, "regression_comparison.csv"), index=False)
    return cv_df, X_test, y_test

def hyperparam_tuning_random_forest(X, y, preprocessor, outdir=MODELS_DIR):
    # Randomized search for RandomForest (time-limited)
    pipe = Pipeline(steps=[("pre", preprocessor), ("rf", RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1))])
    param_distributions = {
        "rf__n_estimators": [100, 150, 250],
        "rf__max_depth": [None, 10, 20, 40],
        "rf__max_features": ["auto", "sqrt", 0.3, 0.5],
        "rf__min_samples_split": [2, 5, 10]
    }
    rs = RandomizedSearchCV(pipe, param_distributions, n_iter=12, cv=3, scoring="neg_mean_squared_error", n_jobs=-1, random_state=RANDOM_STATE, verbose=0)
    rs.fit(X, y)
    joblib.dump(rs.best_estimator_, os.path.join(outdir, "rf_randomized_best.joblib"))
    # Save cv results
    pd.DataFrame(rs.cv_results_).to_csv(os.path.join(TABLES_DIR, "rf_randomized_search_results.csv"), index=False)
    return rs

def permutation_feature_importance(best_model_pipeline, X_test, y_test, outdir=TABLES_DIR, n_repeats=20):
    """
    Robust permutation importance for pipelines:
    - detects preprocessor (any transformer with transform)
    - detects estimator (last step with predict)
    - transforms X_test and runs permutation_importance on estimator
    """
    named_steps = getattr(best_model_pipeline, "named_steps", {})
    # detect preprocessor: prefer 'pre' else first transformer with transform and without predict
    pre_step = named_steps.get("pre", None)
    if pre_step is None:
        for k, v in named_steps.items():
            if hasattr(v, "transform") and not hasattr(v, "predict"):
                pre_step = v
                break
    # detect estimator: last step that has predict
    model_step_name = None
    model_obj = None
    for k in reversed(list(named_steps.keys())):
        if hasattr(named_steps[k], "predict"):
            model_step_name = k
            model_obj = named_steps[k]
            break
    if pre_step is None or model_obj is None:
        raise ValueError("Could not detect preprocessor or model step in pipeline for permutation importance.")
    # transform X_test
    X_test_trans = pre_step.transform(X_test)
    r = permutation_importance(model_obj, X_test_trans, y_test, n_repeats=n_repeats, random_state=RANDOM_STATE, n_jobs=-1)
    # try to recover original feature names
    num_cols = None
    try:
        if hasattr(pre_step, "transformers_"):
            # assume numeric transformer is first entry
            num_cols = pre_step.transformers_[0][2]
        elif hasattr(pre_step, "feature_names_in_"):
            num_cols = list(pre_step.feature_names_in_)
    except Exception:
        num_cols = None
    if num_cols is None:
        # fallback to X_test columns or positional indices
        try:
            num_cols = list(X_test.columns)
        except Exception:
            num_cols = list(range(X_test_trans.shape[1]))
    imp_df = pd.DataFrame({
        "feature": num_cols,
        "importance_mean": r.importances_mean,
        "importance_std": r.importances_std
    }).sort_values("importance_mean", ascending=False)
    imp_df.to_csv(os.path.join(outdir, "permutation_importances.csv"), index=False)
    return imp_df

def classification_pipeline_and_models(X, y_clf, outdir=OUT_DIR):
    # Encode labels robustly
    y = pd.Series(y_clf).astype(str)
    classes = list(pd.unique(y))
    order = ["Good","Moderate","Unhealthy for Sensitive","Unhealthy","Hazardous"]
    ord_map = {v: i for i, v in enumerate(order) if v in classes}
    # fallback factorized series aligned with index
    factorized_vals = pd.Series(pd.factorize(y)[0], index=y.index)
    y_mapped = y.map(ord_map)
    y_encoded = y_mapped.fillna(factorized_vals).astype(int)

    numeric_features = X.columns.tolist()
    preprocessor = build_preprocessor(numeric_features)
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, stratify=y_encoded, random_state=RANDOM_STATE)

    classifiers = {
        "LogisticRegression": LogisticRegression(max_iter=1000, class_weight="balanced"),
        "RandomForestClassifier": RandomForestClassifier(n_estimators=150, random_state=RANDOM_STATE, class_weight="balanced"),
        "SVC": SVC(probability=True)
    }

    clf_results = []
    # prepare readable display labels if ord_map exists
    display_labels = None
    if ord_map:
        inv_map = {v: k for k, v in ord_map.items()}
        display_labels = [inv_map[i] for i in sorted(inv_map.keys())]

    for name, clf in classifiers.items():
        pipe = Pipeline(steps=[("pre", preprocessor), ("clf", clf)])
        print(f"Training classifier: {name}")
        pipe.fit(X_train, y_train)
        preds = pipe.predict(X_test)
        acc = accuracy_score(y_test, preds)
        clf_results.append({"model": name, "accuracy": acc})
        joblib.dump(pipe, os.path.join(MODELS_DIR, f"{name}_clf_pipeline.joblib"))
        report = classification_report(y_test, preds, output_dict=True)
        pd.DataFrame(report).T.to_csv(os.path.join(TABLES_DIR, f"class_report_{name}.csv"))
        # Use readable labels when available
        disp = ConfusionMatrixDisplay.from_predictions(y_test, preds, display_labels=display_labels, cmap="Blues", xticks_rotation=45)
        plt.title(f"Confusion matrix: {name}")
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, f"confusion_{name}.png"))
        plt.close()
    pd.DataFrame(clf_results).to_csv(os.path.join(TABLES_DIR, "classification_comparison.csv"), index=False)
    return clf_results

def generate_markdown_report(summary, outpath=os.path.join(OUT_DIR, "report.md")):
    # summary: dict with keys: missingness, reg_summary_df (path), clf_summary_df (path), feature_importances, top_models, notes
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    lines = []
    lines.append(f"# Global Air Quality CCP — Automated Report\n")
    lines.append(f"**Generated:** {now}\n")
    lines.append("## 1) Quick summary\n")
    lines.append(summary.get("one_liner", "Project generated with automated pipeline.\n"))
    lines.append("\n## 2) Missingness summary\n")
    lines.append(f"- See: `tables/missingness_summary.csv` (top missing columns)\n")
    lines.append("\n## 3) Regression model comparison\n")
    lines.append(f"- See: `tables/regression_comparison.csv`\n")
    if "reg_summary" in summary:
        lines.append("\n### Top regression results\n")
        lines.append(summary["reg_summary"])
    lines.append("\n## 4) Classification model comparison\n")
    lines.append(f"- See: `tables/classification_comparison.csv`\n")
    if "clf_summary" in summary:
        lines.append("\n### Top classification results\n")
        lines.append(summary["clf_summary"])
    lines.append("\n## 5) Feature importance (permutation)\n")
    lines.append("- See: `tables/permutation_importances.csv` and plots in `plots/` folder.\n")
    lines.append("\n## 6) Artifacts\n")
    lines.append("- Models saved in `models/`\n- Predictions and CSV tables in `tables/`\n- Plots in `plots/`\n")
    lines.append("\n## 7) Notes & next steps\n")
    lines.append("- Consider temporal models (LSTM) if you have dense time series per city.\n- Consider obtaining official AQI conversions to combine multi-pollutant AQI (we used PM2.5-centric categories).\n- For interpretability, install `shap` and run TreeExplainer on RandomForest/GradientBoosting models.\n")
    with open(outpath, "w", encoding="utf8") as f:
        f.write("\n".join(lines))
    print("Report generated at:", outpath)

# ---------- Main pipeline ----------
def main():
    df = load_data(DATA_PATH)
    df = standardize_column_names(df)
    df = parse_and_engineer_dates(df, date_col="Date")
    df = clean_numeric_columns(df)
    missing = summarize_missingness(df)

    # Basic imputation
    df = impute_numeric(df, strategy="median")

    # If PM2.5 still missing, drop those rows (we need target)
    if "PM2.5" not in df.columns:
        raise ValueError("Dataset must contain PM2.5 column for target prediction.")
    df = df.dropna(subset=["PM2.5"]).reset_index(drop=True)

    # Winsorize pollutant columns to reduce extreme outlier impact
    pollutant_cols = [c for c in ["PM2.5","PM10","NO2","SO2","CO","O3"] if c in df.columns]
    for c in pollutant_cols:
        df = winsorize(df, c)

    # Add city-level rolling & aggregate features if possible
    if "City" in df.columns and "Date" in df.columns:
        df = df.sort_values(["City","Date"])
        # 7-day rolling mean for PM2.5 per city (requires enough points)
        df["pm25_city_7dmean"] = df.groupby("City")["PM2.5"].transform(lambda s: s.rolling(window=7, min_periods=1).mean())
        df["pm25_city_30dmean"] = df.groupby("City")["PM2.5"].transform(lambda s: s.rolling(window=30, min_periods=1).mean())

    # Feature engineering complete — save preprocessed sample
    df.to_csv(os.path.join(OUT_DIR, "preprocessed_data.csv"), index=False)

    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    basic_eda_plots(df, numeric_cols)
    plot_city_time_series(df, city_col="City")

    # Prepare X, y
    X, y_reg, y_clf = prepare_model_data(df)
    # Feature selection
    selected_features, mi_series = feature_selection_mutual_info(X, y_reg, k=min(10, X.shape[1]))
    # Keep selected features (but ensure PM10 etc retained if in selection)
    X_sel = X[selected_features]

    # Run regression experiments
    reg_summary, X_test, y_test = regression_pipeline_and_models(X_sel, y_reg)
    # Try hyperparameter tuning on best candidate preprocessor (use preprocessor from one pipeline)
    preprocessor = build_preprocessor(X_sel.columns.tolist())
    # Run small randomized search for RF on the full train data
    rf_search = hyperparam_tuning_random_forest(X_sel, y_reg, preprocessor)

    # Save best_rf and compute permutation importance on holdout from previous regression function
    # Load best estimator produced above
    try:
        best_rf_pipe = joblib.load(os.path.join(MODELS_DIR, "rf_randomized_best.joblib"))
        # Use the previous X_test,y_test (if sizes mismatch due to different splits, recompute a holdout)
        # We will create a new holdout now for the best model
        X_train_all, X_holdout, y_train_all, y_holdout = train_test_split(X_sel, y_reg, test_size=0.20, random_state=RANDOM_STATE)
        best_rf_pipe.fit(X_train_all, y_train_all)
        joblib.dump(best_rf_pipe, os.path.join(MODELS_DIR, "best_rf_final.joblib"))
        imp_df = permutation_feature_importance(best_rf_pipe, X_holdout, y_holdout)
        # Plot top 10 importances
        imp_plot = imp_df.head(12)
        plt.figure(figsize=(8,6))
        sns.barplot(x="importance_mean", y="feature", data=imp_plot)
        plt.title("Permutation importances (top features)")
        plt.tight_layout()
        plt.savefig(os.path.join(PLOTS_DIR, "permutation_importances_top.png"))
        plt.close()
    except Exception as e:
        print("Could not compute RF permutation importance:", e)
        imp_df = pd.DataFrame()

    # Classification
    clf_results = classification_pipeline_and_models(X_sel, y_clf)

    # Collect summaries and generate markdown report
    one_liner = f"Dataset rows: {df.shape[0]}, features used: {X_sel.shape[1]}"
    reg_top = reg_summary.head(5).to_markdown(index=False)
    clf_top = pd.DataFrame(clf_results).to_markdown(index=False) if isinstance(clf_results, list) else ""
    summary = {"one_liner": one_liner, "reg_summary": reg_top, "clf_summary": clf_top}
    generate_markdown_report(summary)

    print("All outputs in:", OUT_DIR)
    print("Tables:", TABLES_DIR)
    print("Plots:", PLOTS_DIR)
    print("Models:", MODELS_DIR)

if __name__ == "__main__":
    main()
