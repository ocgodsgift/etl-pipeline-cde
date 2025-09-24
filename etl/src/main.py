from extract import extract_from_csv
from transform import transform_data
from load import load_to_postgres
import os
from dotenv import load_dotenv

def main():
    # Load environment variables
    load_dotenv()
    
    # Database configuration
    db_config = {
        'host': os.getenv('DB_HOST', 'db'),
        'database': os.getenv('DB_NAME', 'postgres'),
        'user': os.getenv('DB_USER', 'postgres'),
        'password': os.getenv('DB_PASSWORD', 'postgres'),
        'port': os.getenv('DB_PORT', '5432')
    }
    
    # ETL Process
    print("Starting ETL process...")
    
    # Extract
    print("Extracting data...")
    raw_data = extract_from_csv('/data/sample_data.csv')
    
    # Transform
    print("Transforming data...")
    processed_data = transform_data(raw_data)
    
    # Load
    print("Loading data...")
    load_to_postgres(processed_data, db_config, 'processed_data')
    
    print("ETL process completed successfully!")

if __name__ == "__main__":
    main()