import pandas as pd
from datetime import datetime

def transform_data(raw_data):
    """Transform raw data into processed format"""
    # Clean data
    processed = raw_data.copy()
    processed['name'] = processed['name'].str.strip().str.title()
    processed['email'] = processed['email'].str.lower()
    
    # Add new calculated fields
    processed['signup_date'] = pd.to_datetime(processed['signup_date'])
    processed['signup_year'] = processed['signup_date'].dt.year
    
    # Create age groups
    bins = [0, 18, 35, 50, 100]
    labels = ['0-18', '19-35', '36-50', '51+']
    processed['age_group'] = pd.cut(processed['age'], bins=bins, labels=labels)
    
    # Rename columns
    processed = processed.rename(columns={
        'name': 'customer_name',
        'age': 'customer_age',
        'email': 'customer_email'
    })
    
    # Select only the columns we want to keep
    final_columns = [
        'customer_name', 'customer_age', 'customer_email',
        'signup_year', 'age_group'
    ]
    
    return processed[final_columns]