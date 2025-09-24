#!/bin/bash

# Build and start containers
echo "Building and starting Docker containers..."
docker-compose up -d --build

# Wait for the database to be ready
echo "Waiting for database to be ready..."
sleep 10

# Run the ETL process
echo "Running ETL process..."
docker-compose exec etl python main.py

# Display results
echo "ETL process completed. Displaying results..."
docker-compose exec db psql -U postgres -c "SELECT * FROM processed_data LIMIT 5;"

# Stop containers
echo "Stopping containers..."
docker-compose down