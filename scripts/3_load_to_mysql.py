import pandas as pd
from sqlalchemy import create_engine

# UPDATE CREDENTIALS
MYSQL_USER = 'root'
MYSQL_PASSWORD = 'sooriya1709'
MYSQL_HOST = 'localhost'
MYSQL_PORT = '3306'
DATABASE = 'hospital_db'
TABLE = 'patients'

df = pd.read_csv('../data/cleaned_hospital_data.csv')

engine = create_engine(f'mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{DATABASE}')

df.to_sql(TABLE, con=engine, if_exists='replace', index=False)

print(f"Data loaded into MySQL: {DATABASE}.{TABLE}")