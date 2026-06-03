# Cloud Retail Analytics Pipeline

A basic end-to-end retail analytics pipeline built with Python. The project generates sample retail transactions, optionally uploads the raw data to AWS S3, cleans the data, loads it into a warehouse table, and provides SQL queries for simple business analysis.

The project runs locally by default using SQLite, so PostgreSQL and AWS are optional.

## Project Features

- Generate fake retail transaction data
- Add duplicate and invalid sales records for cleaning practice
- Clean the data with Pandas
- Save both raw and cleaned CSV files
- Load cleaned data into a warehouse table
- Run simple analytics SQL queries
- Optional AWS S3 upload
- Optional PostgreSQL warehouse connection

## Technologies Used

- Python
- Pandas
- Faker
- SQLAlchemy
- SQLite
- PostgreSQL, optional
- AWS S3, optional
- Boto3, optional

## Folder Structure

```text
Cloud_Retail_Analytics_Pipeline-1/
├── analytics/
│   └── business_queries.sql
├── analysis/
├── data/
│   ├── retail_transactions.csv
│   └── retail_transactions_clean.csv
├── extract/
├── ingestion/
│   ├── generate_retail_data.py
│   └── s3_upload.py
├── load/
├── transform/
│   └── retail_cleaning.py
├── warehouse/
│   ├── load_warehouse.py
│   └── retail_warehouse.db
├── main.py
├── README.md
└── requirements.txt
```

## What Each Folder Does

| Folder | Purpose |
| --- | --- |
| `analytics/` | Contains SQL queries for business reporting. |
| `analysis/` | Reserved for future reports, notebooks, or charts. |
| `data/` | Stores generated raw and cleaned CSV files. |
| `extract/` | Reserved for future extraction scripts. |
| `ingestion/` | Generates sample data and optionally uploads data to S3. |
| `load/` | Reserved for future loading helpers. |
| `transform/` | Cleans the retail transaction data. |
| `warehouse/` | Loads cleaned data into the warehouse database. |

## Pipeline Flow

```text
Generate fake retail data
        ↓
Save raw CSV in data/
        ↓
Optionally upload raw CSV to AWS S3
        ↓
Clean duplicates and invalid records
        ↓
Save cleaned CSV in data/
        ↓
Load cleaned data into warehouse/retail_warehouse.db
        ↓
Use analytics/business_queries.sql for reporting
```

## Setup Instructions

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

### 2. Activate the Virtual Environment

On Windows:

```bash
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Full Pipeline

```bash
python main.py
```

Expected output:

```text
Starting cloud retail pipeline...
Retail dataset generated: data\retail_transactions.csv
S3_BUCKET_NAME is not set. Skipping S3 upload.
Cleaned retail dataset saved: data\retail_transactions_clean.csv
Retail data loaded into warehouse table: retail_sales
Retail analytics pipeline completed.
```

## Generated Files

After running the pipeline, these files are created:

| File | Description |
| --- | --- |
| `data/retail_transactions.csv` | Raw generated retail transaction data. |
| `data/retail_transactions_clean.csv` | Cleaned transaction data. |
| `warehouse/retail_warehouse.db` | Local SQLite warehouse database. |

## Data Cleaning Rules

The cleaning step performs three basic actions:

1. Removes duplicate rows
2. Removes rows where `sales_amount` is below `0`
3. Removes rows where `quantity` is less than or equal to `0`

## Warehouse Table

The cleaned data is loaded into a table named:

```text
retail_sales
```

By default this table is stored in:

```text
warehouse/retail_warehouse.db
```

## Analytics Queries

The SQL file is located at:

```text
analytics/business_queries.sql
```

It includes queries for:

- Total sales by country
- Most purchased products
- Average sale amount
- Total number of orders

## Optional AWS S3 Upload

The S3 upload is skipped by default. To enable it, set an environment variable named `S3_BUCKET_NAME`.

On Windows PowerShell:

```powershell
$env:S3_BUCKET_NAME="your-bucket-name"
python main.py
```

On macOS or Linux:

```bash
export S3_BUCKET_NAME="your-bucket-name"
python main.py
```

You also need AWS credentials configured on your machine for Boto3 to upload successfully.

## Optional PostgreSQL Warehouse

The project uses SQLite by default. To load data into PostgreSQL instead, set `DATABASE_URL`.

Example:

```bash
DATABASE_URL="postgresql://postgres:password@localhost:5432/retail_warehouse" python main.py
```

On Windows PowerShell:

```powershell
$env:DATABASE_URL="postgresql://postgres:password@localhost:5432/retail_warehouse"
python main.py
```

## Main Files

| File | Description |
| --- | --- |
| `main.py` | Runs the full pipeline from generation to warehouse loading. |
| `ingestion/generate_retail_data.py` | Generates fake retail data. |
| `ingestion/s3_upload.py` | Uploads the raw CSV to S3 when configured. |
| `transform/retail_cleaning.py` | Cleans the transaction data. |
| `warehouse/load_warehouse.py` | Loads cleaned data into a database table. |
| `analytics/business_queries.sql` | Contains reporting queries. |

## Notes

- The project is intentionally simple and beginner friendly.
- SQLite is used by default so the pipeline can run without PostgreSQL.
- AWS S3 is optional and only runs when `S3_BUCKET_NAME` is set.
- The generated data is fake and should be used for learning or demos only.
