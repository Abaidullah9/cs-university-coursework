import numpy as np
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Number of samples
n_samples = 1000

# Features
area = np.random.randint(500, 5000, n_samples)  # Area in square feet
bedrooms = np.random.randint(1, 6, n_samples)  # Number of bedrooms
location = np.random.choice([0, 1], size=n_samples)  # 0: Urban, 1: Suburban

# Target variable (Price Categories)
price_category = np.random.choice([0, 1, 2], size=n_samples, p=[0.4, 0.4, 0.2])  # 0: Low, 1: Medium, 2: High

# Create the DataFrame
data = pd.DataFrame({
    "Area": area,
    "Bedrooms": bedrooms,
    "Location": location,
    "Price_Category": price_category
})

# Save the dataset to a CSV file
data.to_csv("house_price_classification.csv", index=False)

# Show the first few rows of the dataset
print(data.head())
