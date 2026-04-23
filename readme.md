# 📊 Data Pipeline Project

## 🚀 Overview

This project builds a **complete data pipeline** that ingests, transforms, validates, and analyzes data.

It simulates a SaaS analytics system using:

* Batch data (CSV files)
* Event data (JSON)
* PostgreSQL as a data warehouse

---

## 🏗️ Architecture

```
CSV / JSON Data
       ↓
Ingestion (Python)
       ↓
Raw Tables (PostgreSQL)
       ↓
SQL Transformation
       ↓
Final Tables (Analytics)
       ↓
Data Quality Checks
```

---

## 🛠️ Tech Stack

* Python
* PostgreSQL
* SQL
* Pandas
* Docker

---

## 📂 Project Structure

```
data_pipeline/
│
├── ingestion.py
├── pipeline.py
├── transform.sql
├── quality_checks.py
├── requirements.txt
├── docker-compose.yml
│
└── data/
    ├── users.csv
    ├── accounts.csv
    ├── payments.csv
    └── events.json
```

---

## ⚙️ Setup Instructions

### 1. Start Database

```
docker-compose up -d
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Pipeline

```
python pipeline.py
```

---

## 🔄 Pipeline Steps

### 1. Ingestion

Loads data into PostgreSQL:

* raw_users
* raw_accounts
* raw_payments
* raw_events

---

### 2. Transformation

Creates cleaned tables:

* dim_users
* dim_accounts
* fact_events
* fact_payments
* agg_daily_product_usage

---

### 3. Data Cleaning

* Removes NULL user_id
* Filters invalid events
* Deduplicates records
* Handles bad timestamps

---

### 4. Data Quality Checks

* No duplicate user_id
* No NULL values in key columns
* Clean transformed data

---

## 📊 Sample Queries

### Daily Active Users

```
SELECT DATE(event_time), COUNT(DISTINCT user_id)
FROM fact_events
GROUP BY 1;
```

### Event Count

```
SELECT event_type, COUNT(*)
FROM fact_events
GROUP BY 1;
```

### Payment Success Rate

```
SELECT 
  DATE(payment_date),
  AVG(CASE WHEN payment_status='success' THEN 1 ELSE 0 END)
FROM fact_payments
GROUP BY 1;
```

---

## ⚡ Features

* End-to-end pipeline
* Handles bad data
* SQL-based transformations
* Automated data validation

---

## 📌 Assumptions

* Small dataset for demo
* JSON used to simulate streaming
* PostgreSQL used for analytics

---

## 🚀 Future Improvements

* Add Airflow scheduling
* Incremental data loading
* dbt integration
* Real-time streaming (Kafka)

---

## 🎯 Conclusion

This project demonstrates:

* Data pipeline design
* Data cleaning and validation
* Analytical data modeling
* Production-oriented thinking

---