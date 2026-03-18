-- Surgeries by Severity
SELECT SeverityLevel, COUNT(*) AS Total_Patients, 
       SUM(CASE WHEN SurgeryPerformed = 'Yes' THEN 1 ELSE 0 END) AS Surgeries
FROM patients GROUP BY SeverityLevel;

-- Anomaly count
SELECT COUNT(*) AS Anomalies FROM patients WHERE AnomalyFlag = 1;

-- Avg cost and duration by department
SELECT Department, AVG(TreatmentCost) AS Avg_Cost, AVG(SurgeryDuration_min) AS Avg_Duration
FROM patients GROUP BY Department;

-- High severity outcomes
SELECT Outcome, COUNT(*) FROM patients WHERE SeverityLevel = 'High' GROUP BY Outcome;