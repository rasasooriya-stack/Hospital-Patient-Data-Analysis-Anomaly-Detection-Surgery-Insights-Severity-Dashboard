CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;

DROP TABLE IF EXISTS patients;

CREATE TABLE patients (
    PatientID VARCHAR(20) PRIMARY KEY,
    Age INT,
    Gender VARCHAR(10),
    AdmissionDate DATE,
    Department VARCHAR(50),
    SurgeryPerformed VARCHAR(10),
    SurgeryType VARCHAR(100),
    SurgeryDuration_min INT,
    SeverityLevel VARCHAR(20),
    TreatmentCost DECIMAL(12,2),
    Outcome VARCHAR(20),
    Cost_Zscore DECIMAL(10,4),
    Duration_Zscore DECIMAL(10,4),
    Anomaly