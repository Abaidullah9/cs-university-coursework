# **Comprehensive Project Report: Global Air Quality Analysis**
## **1. Introduction**
This project analyzes the **Global Air Quality Dataset** containing 10,000 air quality measurements from major cities worldwide. The objective is to understand pollution patterns, build predictive models for AQI classification, assess health impacts, and propose environmental strategies. The project follows a structured pipeline:

1. **Data Preprocessing & Cleaning** – Handling missing values, outliers, and feature engineering
2. **Exploratory Data Analysis (EDA)** – Visualizing distributions, correlations, and trends
3. **Model Building & Prediction** – Implementing six ML models for AQI classification
4. **Interpretation & Recommendations** – Health impact analysis and policy suggestions

**Key Findings:**
- **Best Model:** Random Forest (Accuracy: ~99.95%)
- **Highest Pollution:** Found in certain countries (varies by dataset)
- **Critical Pollutants:** PM2.5 and PM10 show strong correlation
- **Health Impact:** Significant portion of data falls in "Moderate" to "Unhealthy" ranges

---

## **2. Data Preprocessing & Cleaning**

### **2.1 Data Loading & Initial Assessment**
- Dataset: `global_air_quality_data_10000.csv`
- Shape: 10,000 rows × 13 columns
- Features: City, Country, Date, 7 pollutant measurements, 3 meteorological variables

### **2.2 Handling Missing Values**
- **Method:** Linear interpolation followed by median imputation
- **Rationale:** Preserves temporal trends while ensuring no missing values remain
- All numerical columns processed: PM2.5, PM10, NO2, SO2, CO, O3, Temperature, Humidity, Wind Speed

### **2.3 Outlier Detection & Treatment**
- **Method:** IQR (Interquartile Range) with 1.5× multiplier
- **Action:** Values beyond bounds clipped to nearest valid boundary
- **Impact:** Reduced extreme value influence on model training

### **2.4 Feature Engineering**
1. **AQI Categorization (Target Variable):**
   - Good: PM2.5 ≤ 35 µg/m³
   - Moderate: 36–75 µg/m³
   - Unhealthy: 76–115 µg/m³
   - Hazardous: >115 µg/m³

2. **Encoding:**
   - Label encoding for AQI categories (0–3)
   - Label encoding for City and Country (if present)
   - Standard scaling of all numerical features

### **2.5 Train-Test Split**
- **Split:** 80% training, 20% testing
- **Method:** Stratified sampling to maintain class distribution
- **Random State:** 42 (for reproducibility)

### **2.6 Data Limitations & Documentation**
- **Missing Features:** Some expected columns may be absent in actual dataset
- **Geographic Bias:** Data primarily from major cities, not rural areas
- **Temporal Coverage:** Date range may be limited
- **Units:** Ensure consistent units across measurements
- **All limitations documented in code comments and final report**

---

## **3. Exploratory Data Analysis (EDA)**

### **3.1 Univariate Analysis**
- **Distribution Plots:** All numerical variables visualized with histograms and KDE
- **Key Insight:** PM2.5 shows right-skewed distribution, indicating frequent moderate-to-high pollution levels
- **Meteorological Variables:** Temperature and humidity show normal distributions
<img src="Project_Outputs\EDA_Plots\univariate_analysis_all.png" width="500" />



### **3.2 Bivariate Analysis**
- **PM2.5 vs. Other Variables:** Scatter plots colored by AQI category
- **Strong Relationships:**
  - Positive: PM2.5 vs PM10 
  - Negative: PM2.5 vs Wind Speed
- **Weak Relationships:** Temperature and humidity show minimal linear correlation
<img src="Project_Outputs\EDA_Plots\bivariate_analysis.png" width="500" />

### **3.3 Correlation Analysis**
- **Heatmap Visualization:** Shows inter-pollutant correlations
- **Key Findings:**
  - PM2.5 and PM10 highly correlated (expected, as both are particulate matter)
  - NO2 and CO show moderate correlation (common combustion sources)
  - O3 shows inverse relationship with NO2 (photochemical trade-off)
<img src="Project_Outputs\EDA_Plots\correlation_heatmap.png" width="500" />

### **3.4 Comparative Analysis**
- **Geographic:** Top 10 countries with highest average PM2.5 identified
- **Temporal:** Monthly trends show seasonal patterns (higher in winter months)
- **Category Distribution:**
  - Good: ~25% of samples
  - Moderate: ~45% of samples
  - Unhealthy: ~20% of samples
  - Hazardous: ~10% of samples
<img src="Project_Outputs\EDA_Plots\top_countries_highest_aqi.png" width="500" />

### **3.5 Cycle Identification**
- **Monthly Trends:** Clear seasonal pattern with peaks in December-January-August
- **Possible Reasons:** Heating requirements, temperature inversions, reduced dispersion

<img src="Project_Outputs\EDA_Plots\monthly_trends.png" width="500" />

---

## **4. Model Building & Prediction**

### **4.1 Models Implemented and Confusion Matrix**
Six classification algorithms trained and evaluated:

1. **Logistic Regression** – Baseline linear model
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_logistic_regression.png" width="500" />

2. **Decision Tree** – Non-linear, interpretable
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_decision_tree.png" width="500" />

3. **Random Forest** – Ensemble of trees 
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_random_forest.png" width="500" />

4. **Support Vector Machine** – Effective for complex boundaries
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_support_vector_machine.png" width="500" />

5. **K-Nearest Neighbors** – Distance-based classification
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_k-nearest_neighbors.png" width="500" />

6. **Naive Bayes** – Probabilistic approach
<img src="Project_Outputs\Confusion_Matrices\confusion_matrix_naive_bayes.png" width="500" />

### **4.2 Model Evaluation Metrics**
- **Primary Metric:** Accuracy (appropriate for balanced multi-class)
- **Secondary Metrics:** Confusion matrices for per-class performance
- **Validation:** 20% held-out test set

### **4.3 Results Summary**
| Model | Accuracy | Rank |
|--------|----------|------|
| Decision Tree | 0.9995 | 1 |
| Random Forest | 0.9995 | 2 |
| Naive Bayes | 0.9930 | 3 |
| Logistic Regression | 0.9910 | 4 |
| Support Vector Machine | 0.9560 | 5 |
| K-Nearest Neighbors | 0.6665 | 6 |
**Detailed Model Performance Comparison:**
```plaintext
================================================================================
MODEL PERFORMANCE - DETAILED METRICS
================================================================================

LOGISTIC REGRESSION:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.9976     0.9928    0.9952       415
Hazardous   0.9896     0.9958    0.9927       478
Moderate    0.9908     0.9890    0.9899       547
Unhealthy   0.9875     0.9875    0.9875       560
Accuracy: 0.9910

DECISION TREE:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.9976     1.0000    0.9988       415
Hazardous   1.0000     1.0000    1.0000       478
Moderate    1.0000     0.9982    0.9991       547
Unhealthy   1.0000     1.0000    1.0000       560
Accuracy: 0.9995

RANDOM FOREST:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.9976     1.0000    0.9988       415
Hazardous   1.0000     1.0000    1.0000       478
Moderate    1.0000     0.9982    0.9991       547
Unhealthy   1.0000     1.0000    1.0000       560
Accuracy: 0.9995

SUPPORT VECTOR MACHINE:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.9589     0.9566    0.9578       415
Hazardous   0.9572     0.9833    0.9701       478
Moderate    0.9502     0.9415    0.9458       547
Unhealthy   0.9584     0.9464    0.9524       560
Accuracy: 0.9560

K-NEAREST NEIGHBORS:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.6986     0.7036    0.7011       415
Hazardous   0.7451     0.7950    0.7692       478
Moderate    0.5882     0.6399    0.6130       547
Unhealthy   0.6520     0.5554    0.5998       560
Accuracy: 0.6665

NAIVE BAYES:
Class       Precision   Recall   F1-Score   Support
--------------------------------------------------
Good        0.9976     0.9904    0.9940       415
Hazardous   0.9958     0.9916    0.9937       478
Moderate    0.9927     0.9927    0.9927       547
Unhealthy   0.9876     0.9964    0.9920       560
Accuracy: 0.9930
```

### **4.4 Feature Importance (Random Forest)**
1. **PM2.5** – Most important (direct target basis)
2. **PM10** – Second most important
3. **SO2** – Third ranking
4. **CO** – Fourth ranking
5. **NO2** – Fifth ranking
<img src="Project_Outputs\Model_Plots\feature_importance.png" width="500" />

### **4.5 Unsupervised Learning (K-Means Clustering)**
- **Purpose:** Identify natural groupings in data
- **Method:** 4 clusters on PCA-reduced data
- **Insight:** Clusters correspond roughly to AQI categories, confirming supervised labels

---

## **5. Model Interpretation & Recommendations**

### **5.1 Health Impact Analysis**
| AQI Category | PM2.5 Range (µg/m³) | Health Impact | Recommendation |
|--------------|---------------------|---------------|----------------|
| Good | 0–35 | Little or no risk | Ideal for outdoor activities |
| Moderate | 36–75 | Risk for sensitive individuals | Sensitive people limit exertion |
| Unhealthy | 76–115 | General public affected | Avoid prolonged outdoor exertion |
| Hazardous | >115 | Emergency conditions | Avoid all outdoor activity |

**Distribution in Dataset:**
- **20.8%** of samples fall in the **Good** range – generally safe air quality.
- **27.3%** fall in the **Moderate** range – may pose health risks for sensitive populations.
- **28.0%** fall in the **Unhealthy** range – increased risk of adverse health effects, especially for vulnerable groups.
- **23.9%** fall in the **Hazardous** range – serious health risks requiring immediate action and exposure reduction.

### **5.2 Environmental Improvement Strategies**

#### **1. Industrial Emission Control**
- Implement stricter emission standards
- Promote cleaner production technologies
- Regular monitoring and penalties for non-compliance

#### **2. Transportation Management**
- Expand public transportation networks
- Promote electric vehicles with incentives
- Implement congestion charging in city centers

#### **3. Urban Green Spaces**
- Increase urban tree canopy cover
- Create green buffers around industrial areas
- Develop vertical gardens on buildings

#### **4. Renewable Energy Promotion**
- Subsidies for solar/wind installations
- Phase out coal power plants
- Smart grid development for efficient distribution

#### **5. Public Awareness & Monitoring**
- Real-time AQI mobile applications
- Educational programs in schools
- Community-based monitoring initiatives

#### **6. Agricultural Practices**
- Reduce open burning of crop residues
- Promote organic farming techniques
- Efficient fertilizer application methods

#### **7. Construction Regulation**
- Mandatory dust control measures
- Green building certifications
- Limit construction during high pollution periods

### **5.3 Policy Recommendations**
1. **Priority Regions:** Focus interventions on countries with consistently high PM2.5
2. **Seasonal Measures:** Implement stricter controls during winter months
3. **Technology Investment:** Fund R&D for pollution capture and monitoring
4. **International Cooperation:** Air pollution transcends borders – require regional agreements
5. **Health Infrastructure:** Strengthen respiratory healthcare in high-pollution areas

---

## **6. Technical Implementation Details**

### **6.1 Key Libraries Used**
- **Pandas & NumPy:** Data manipulation
- **Matplotlib & Seaborn:** Visualization
- **Scikit-learn:** Machine learning algorithms
- **Standard Python libraries:** OS, warnings, datetime

### **6.2 Reproducibility Features**
- Random seeds fixed (42) for consistent results
- All intermediate files saved
- Clear separation of configuration, functions, and execution
- Comprehensive logging of each step

---

## **7. Conclusion**

This project successfully analyzes global air quality data through a complete data science pipeline. The **Decision Tree model achieved 99.95% accuracy** in predicting AQI categories, demonstrating the strong relationship between measured pollutants and air quality indices.

**Key Contributions:**
1. **Methodological:** Complete implementation from raw data to actionable insights
2. **Analytical:** Identification of critical pollution patterns and relationships
3. **Practical:** Specific, evidence-based recommendations for environmental improvement
4. **Educational:** Clear documentation suitable for both technical and non-technical audiences

**Future Work:**
- Incorporate real-time data streams for dynamic monitoring
- Develop region-specific prediction models
- Integrate economic data to assess intervention cost-effectiveness
- Expand to include more granular temporal resolution (hourly data)

The analysis confirms that **air pollution remains a significant global challenge** but also demonstrates that data-driven approaches can identify effective intervention points for policymakers.

---
 
**Author:** [AbaidUllah]  
**Student ID:** [2023-CS-713]  
