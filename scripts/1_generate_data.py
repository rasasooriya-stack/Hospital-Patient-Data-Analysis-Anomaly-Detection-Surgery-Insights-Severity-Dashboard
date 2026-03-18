import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

np.random.seed(42)
os.makedirs('../data', exist_ok=True)

num_records = 2000

start_date = datetime(2023, 1, 1)
admission_dates = [start_date + timedelta(days=np.random.randint(0, 730)) for _ in range(num_records)]

data = {
    'PatientID': [f"P{str(i).zfill(5)}" for i in range(1, num_records + 1)],
    'Age': np.random.randint(18, 90, num_records),
    'Gender': np.random.choice(['Male', 'Female'], num_records),
    'AdmissionDate': admission_dates,
    'Department': np.random.choice(['Cardiology', 'Orthopedics', 'Neurology', 'General Surgery', 'Oncology'], num_records),
    'SurgeryPerformed': np.random.choice(['Yes', 'No'], num_records, p=[0.4, 0.6]),
    'SurgeryType': '',
    'SurgeryDuration_min': np.random.gamma(5, 15, num_records),  # Keep as float initially
    'SeverityLevel': np.random.choice(['Low', 'Medium', 'High'], num_records, p=[0.4, 0.4, 0.2]),
    'TreatmentCost': np.random.lognormal(9, 0.8, num_records).round(2),
    'Outcome': np.random.choice(['Recovered', 'Complicated', 'Critical'], num_records, p=[0.7, 0.2, 0.1])
}

df = pd.DataFrame(data)

# Round duration to whole minutes now (still float, but realistic)
df['SurgeryDuration_min'] = df['SurgeryDuration_min'].round(0)

# Fill SurgeryType only when surgery performed
surgery_types = ['Heart Bypass', 'Knee Replacement', 'Appendectomy', 'Tumor Removal', 'Spinal Fusion']
mask = df['SurgeryPerformed'] == 'Yes'
df.loc[mask, 'SurgeryType'] = np.random.choice(surgery_types, mask.sum())

# Realistic correlations for high severity
high_sev = df['SeverityLevel'] == 'High'
df.loc[high_sev, 'TreatmentCost'] = (df.loc[high_sev, 'TreatmentCost'] * 1.8).round(2)
df.loc[high_sev, 'SurgeryDuration_min'] = (df.loc[high_sev, 'SurgeryDuration_min'] * 1.5).round(0)

# Update outcomes for high severity
df.loc[high_sev, 'Outcome'] = np.random.choice(['Recovered', 'Complicated', 'Critical'], high_sev.sum(), p=[0.4, 0.3, 0.3])

# Introduce dirt & anomalies
df.loc[np.random.choice(df.index, 40), 'TreatmentCost'] = np.random.uniform(50000, 200000, 40)
df.loc[np.random.choice(df.index, 30), 'SurgeryDuration_min'] = np.random.randint(400, 800, 30)
df.loc[np.random.choice(df.index, 20), 'TreatmentCost'] = np.nan
df = pd.concat([df, df.sample(25)])  # Duplicates

df.to_csv('../data/raw_hospital_data.csv', index=False)
print("Raw hospital data generated successfully!")