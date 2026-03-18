import pandas as pd
from scipy import stats
import numpy as np
import os

df = pd.read_csv('../data/raw_hospital_data.csv')

print(f"Original shape: {df.shape}")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing costs with median by severity (fixed to avoid warning)
median_costs = df.groupby('SeverityLevel')['TreatmentCost'].transform('median')
df['TreatmentCost'] = df['TreatmentCost'].fillna(median_costs)

# Basic anomaly detection (Z-score > 3 for cost and duration)
df['Cost_Zscore'] = np.abs(stats.zscore(df['TreatmentCost']))
df['Duration_Zscore'] = np.abs(stats.zscore(df['SurgeryDuration_min'].replace(0, np.nan).fillna(0)))
df['AnomalyFlag'] = ((df['Cost_Zscore'] > 3) | (df['Duration_Zscore'] > 3)).astype(int)

# Cap extreme values
df['TreatmentCost'] = np.clip(df['TreatmentCost'], None, df['TreatmentCost'].quantile(0.99))
df['SurgeryDuration_min'] = np.clip(df['SurgeryDuration_min'], None, 600)

# Convert dates
df['AdmissionDate'] = pd.to_datetime(df['AdmissionDate'])

df.reset_index(drop=True, inplace=True)

print(f"Cleaned shape: {df.shape}")
print(f"Detected anomalies: {df['AnomalyFlag'].sum()}")

os.makedirs('../data', exist_ok=True)
df.to_csv('../data/cleaned_hospital_data.csv', index=False)
print("Cleaned data with anomalies saved!")