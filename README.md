# 📊 Simple Data Pipeline & Sales Analytics

## 🚀 Key Features
- End-to-end ETL pipeline using Python and PostgreSQL
- Data transformation and feature engineering (profit margin)
- SQL-based analysis for business insights
- Data quality validation (null check, duplicate check)
- Visualization-ready dataset for reporting

---

## 📌 Project Overview
This project demonstrates an end-to-end data engineering workflow, including data ingestion, transformation, storage, and analysis using Python and PostgreSQL.

The objective is to simulate a real-world data pipeline and generate actionable business insights from raw sales data.

---

## ⚙️ Tech Stack
- Python (Pandas, SQLAlchemy)
- PostgreSQL
- SQL
- DBeaver (SQL Client)
- Power BI / Visualization

---

## 🔄 Data Pipeline Architecture
1. Extract:
   - Load raw sales data from CSV
2. Transform:
   - Handle missing values
   - Convert date format
   - Feature engineering (profit margin)
3. Load:
   - Store processed data into PostgreSQL
4. Analyze:
   - SQL queries for business insights
5. Visualize:
   - Query results documented for reporting

---

## 🧪 Data Engineering Process

### ✅ ETL Pipeline
- Built using Python (Pandas)
- Automated data ingestion and transformation
- Loaded structured data into PostgreSQL
- Ensured data consistency during processing

---

## 📊 Business Insights

### 1. Total Sales per Region
![Sales per Region](dashboard/sales_per_region.png)

**Insight:**
- West region generates the highest total sales
- Other regions show relatively balanced performance

---

### 2. Top 5 Products
![Top Products](dashboard/top_products.png)

**Insight:**
- Laptop is the top-performing product
- Technology category dominates high-value sales

---

### 3. Monthly Sales Trend
![Monthly Trend](dashboard/monthly_trend.png)

**Insight:**
- Sales show a consistent upward trend from January to June
- Indicates increasing demand over time

---

### 4. Profit Margin Analysis
![Profit Margin](dashboard/profit_margin.png)

**Insight:**
- Some products generate higher profit margins despite lower sales volume
- Useful for pricing and business strategy decisions

---

## 🧪 Data Quality Checks

To ensure data reliability, several validation checks were performed:

- No missing values in key columns (sales, profit)
- No duplicate records based on `order_id`
- Data consistency maintained after transformation

### Data Validation Example
![Data Quality Check](dashboard/check_total_rows.png)

---

## 🗄️ Database Schema

Main table: `sales`

Columns:
- order_id
- order_date
- region
- product
- category
- sales
- quantity
- profit
- profit_margin

---

## ▶️ How to Run

1. Clone repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Setup PostgreSQL database:
   ```sql
   CREATE DATABASE data_engineer_db;
   ```

5. Configure `.env` file

6. Run ETL:
   ```bash
   python scripts/etl.py
   ```

---

## 🔐 Security Best Practice
- Environment variables are stored in `.env`
- Sensitive credentials are excluded using `.gitignore`

---

## 🚀 Future Improvements
- Add workflow orchestration (Apache Airflow)
- Implement automated data validation layer
- Deploy pipeline to cloud environment (AWS / GCP)
- Schedule ETL using cron jobs

---

## 📎 Author
Backend Developer transitioning into Data Engineering with hands-on experience in API development, database management, and data pipeline implementation.
