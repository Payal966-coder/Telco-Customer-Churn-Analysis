import pandas as pd
import numpy as np

# 1. Load the dataset
df = pd.read_csv('Customer Churn Analysis & Insights Dashboard.csv')

# 2. Convert 'TotalCharges' to numeric 
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# 3. Handle Missing Values
df.dropna(inplace=True)

# 4. Remove Duplicates
df.drop_duplicates(inplace=True)

# 5. Data Transformation for better Visualization
df['SeniorCitizen'] = df['SeniorCitizen'].replace({1: "Yes", 0: "No"})

# 6. Save the Cleaned Data
df.to_csv('Cleaned_Telco_Churn.csv', index=False)

print("--- Data Cleaning Successful ---")
print(df.info())
print("\nFirst 5 rows of cleaned data:")
print(df.head())