import psycopg2
from dotenv import load_dotenv
import os

def load_to_postgres(data, db_config, table_name):
    """Load transformed data into PostgreSQL database"""
    conn = psycopg2.connect(**db_config)
    cursor = conn.cursor()
    
    # Create table if not exists
    create_table_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        id SERIAL PRIMARY KEY,
        customer_name VARCHAR(100),
        customer_age INTEGER,
        customer_email VARCHAR(100),
        signup_year INTEGER,
        age_group VARCHAR(20)
    )
    """
    cursor.execute(create_table_query)
    conn.commit()
    
    # Insert data
    for _, row in data.iterrows():
        insert_query = f"""
        INSERT INTO {table_name} 
        (customer_name, customer_age, customer_email, signup_year, age_group)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(insert_query, tuple(row))
    
    conn.commit()
    cursor.close()
    conn.close()