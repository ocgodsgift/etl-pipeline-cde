CREATE TABLE IF NOT EXISTS raw_data (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER,
    email VARCHAR(100),
    signup_date DATE
);

CREATE TABLE IF NOT EXISTS processed_data (
    id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100),
    customer_age INTEGER,
    customer_email VARCHAR(100),
    signup_year INTEGER,
    age_group VARCHAR(20)
);