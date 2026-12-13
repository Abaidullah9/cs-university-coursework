import numpy as np
import pandas as pd
np.random.seed(42)
n_samples = 1000

data = {
    'Customer_ID': range(1, n_samples + 1),
    'Age': np.random.randint(18, 81, size=n_samples),
    'Contract_Type': np.random.choice([0, 1, 2], size=n_samples),  # 0: month-to-month, 1: 1 year, 2: 2 years
    'Tenure': np.random.randint(1, 73, size=n_samples),
    'Monthly_Charges': np.round(np.random.uniform(20, 120, size=n_samples), 2),
    'Tech_Support': np.random.choice([0, 1], size=n_samples),
    'Internet_Service': np.random.choice([0, 1], size=n_samples)
}

df = pd.DataFrame(data)
df['Total_Charges'] = np.round(df['Monthly_Charges'] * df['Tenure'], 2)
df['Churn'] = np.random.choice([0, 1], size=n_samples)

data.to_csv("MonthlyCharges.csv", index=False)
print(df.head())