# Audit Data Insights API

FastAPI backend that analyzes uploaded audit datasets and generates data quality insights.

## Features

- CSV / Excel upload
- Missing value detection
- Duplicate detection
- Numeric summary statistics
- Anomaly detection (Z-score)
- Data Quality Score
- Audit history tracking
- Pagination
- Docker support
- PostgreSQL support
- API documentation via Swagger

## Tech Stack

FastAPI  
Python  
Pandas  
SQLAlchemy  
PostgreSQL  
Docker  

## Run Locally

pip install -r requirements.txt  
uvicorn app.main:app --reload

## Docker

docker-compose up --build