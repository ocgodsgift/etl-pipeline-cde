import pandas as pd
import psycopg2
from dotenv import load_dotenv
import os

def extract_from_csv(file_path):
    """Extract data from CSV file"""
    return pd.read_csv(file_path)

def extract_from_postgres(db_config, table_name):
    """Extract data from PostgreSQL database"""
    conn = psycopg2.connect(**db_config)
    query = f"SELECT * FROM {table_name}"
    data = pd.read_sql(query, conn)
    conn.close()
    return data