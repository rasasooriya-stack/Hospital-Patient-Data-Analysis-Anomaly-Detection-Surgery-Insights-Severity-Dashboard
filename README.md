# Hospital Patient Data Analysis • Anomaly Detection • Surgery Insights • Severity Dashboard

Hospital patient data analysis, visualization, anomaly/outlier detection, surgery-related insights, and patient severity/risk dashboard — built with **Python** and **MySQL**.

The project aims to help hospital administrators, clinicians, and analysts:
- Discover meaningful patterns in patient records
- Detect unusual / anomalous cases (billing outliers, unexpected length of stay, rare combinations of diagnoses & procedures…)
- Understand surgical activity, outcomes and resource usage
- Assess and visualize patient severity levels

## ✨ Main Capabilities

- MySQL database for structured patient, encounter, procedure, diagnosis and billing data
- Python-based ETL, EDA and advanced analytics
- Statistical + ML-based **anomaly detection** (Z-score, IQR, Isolation Forest, DBSCAN…)
- Surgery / procedure analysis (frequency, cost, LOS, complications, surgeon-level metrics)
- Patient **severity / risk scoring** or classification
- Interactive dashboard (Streamlit recommended)

## 📁 Project Structure
Hospital-Patient-Data-Analysis-Anomaly-Detection-Surgery-Insights-Severity-Dashboard/
├── dashboard/                  # Dashboard code (Streamlit / Dash / exported Power BI…)
│   ├── app.py                  # ← main Streamlit file (most common choice)
│   └── ...
├── scripts/                    # Analysis & modeling code
│   ├── 01_load_and_preprocess.py
│   ├── 02_eda.py
│   ├── 03_anomaly_detection.py
│   ├── 04_surgery_insights.py
│   ├── 05_severity_analysis.py
│   └── ...
├── sql/                        # Database related files
│   ├── 01_schema.sql
│   ├── 02_sample_data.sql      # or realistic synthetic data insert
│   ├── 03_analytical_queries.sql
│   └── ...
├── data/                       # (should be gitignored)
│   └── sample_patient_data.csv # or .xlsx, .parquet, etc.
├── requirements.txt
├── README.md
└── .gitignore


## 🛠️ Tech Stack

- **Database**: MySQL
- **Language**: Python 3.8+
- **Core packages**:
  - pandas ⋅ numpy
  - scikit-learn (anomaly detection, classification)
  - matplotlib ⋅ seaborn ⋅ plotly
  - sqlalchemy / mysql-connector-python
  - **streamlit** (strongly recommended for dashboard)

## 🚀 Quick Start

### 1. Clone repository

```bash
git clone https://github.com/rasasooriya-stack/Hospital-Patient-Data-Analysis-Anomaly-Detection-Surgery-Insights-Severity-Dashboard.git
cd Hospital-Patient-Data-Analysis-Anomaly-Detection-Surgery-Insights-Severity-Dashboard

pip install -r requirements.txt

3. Prepare MySQL database
Bash# Create database & tables
mysql -u your_user -p < sql/01_schema.sql

# Optional: load sample / synthetic data
mysql -u your_user -p your_db_name < sql/02_sample_data.sql
Update connection parameters in the scripts (or use .env file).

4. Run example scripts
Bashpython scripts/02_eda.py
python scripts/03_anomaly_detection.py

5. Launch dashboard (if Streamlit is implemented)
Bashstreamlit run dashboard/app.py

📊 Example Questions / Insights the Project Can Answer

Which procedures are most frequently performed? What is their average cost & length of stay?
Which patients show anomalous billing / unusually long stays / rare diagnosis–procedure combinations?
What is the monthly / seasonal pattern of admissions and surgeries?
What proportion of patients fall into severe / critical categories per department / age group?
Which surgeons / departments have the highest / lowest complication rates?

⚠️ Important Notes

This project should use only synthetic or fully anonymized data
No real patient identifiable information (PHI) should ever be committed to the repository

📈 Possible Next Steps / Improvements

Readmission / length-of-stay prediction models
Text analysis on discharge summaries or diagnosis descriptions
Export dashboard to Power BI / Tableau format
Docker support for easier deployment
REST API to serve predictions / insights

📄 License
MIT License
(see the LICENSE file — create one if missing)

Made with ❤️ by Sooriya
Last updated: March 2025
textFeel free to modify dates, add real screenshots, change folder/script names to match your actual structure, or emphasize any particular part more (e.g. anomaly methods, severity scoring logic, specific visualizations…).

Good luck with the project! 🚀
