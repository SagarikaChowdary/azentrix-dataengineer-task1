# Automated ETL Pipeline using World Bank API

## Problem Statement

Organizations ingest data from public sources regularly but often lack a reliable automated pipeline to clean, transform, and load data into a structured database with proper logging.

This project implements an Automated ETL (Extract, Transform, Load) Pipeline that retrieves population data from the World Bank API, transforms and cleans the data, loads it into a SQLite database, logs execution details, and runs automatically every 24 hours.

---

## Project Objective

The objective of this project is to:

- Extract data from a public API (World Bank API)
- Transform and clean the extracted data
- Handle missing values
- Create derived columns
- Load processed data into SQLite
- Log every execution with status and row count
- Schedule the pipeline to run automatically every 24 hours

---

## Project Structure

```text
task1-etl/
│
├── etl/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── database/
│   └── etl.db
│
├── logs/
│   └── etl_pipeline.log
│
├── screenshots/
│   ├── structure.png
│   ├── pipeline.png
│   ├── log.png
│   ├── database.png
│   └── scheduler.png
│
├── scheduler.py
├── requirements.txt
└── README.md
```

---

## Data Source

### World Bank Open Data API

**Country:** India

**Indicator:** Total Population

**Indicator Code:** SP.POP.TOTL

**API Endpoint:**

```text
https://api.worldbank.org/v2/country/IND/indicator/SP.POP.TOTL?format=json&per_page=100
```

---

## ETL Workflow

### Step 1: Extract

- Fetch population data from the World Bank API.
- Convert the JSON response into a Pandas DataFrame.

### Step 2: Transform

The following transformations are performed:

#### Handle Missing Values

- Remove records containing null population values.

#### Normalize Data

- Convert year column to integer.
- Convert population column to integer.

#### Derived Column 1

**population_millions**

Formula:

```text
population / 1,000,000
```

#### Derived Column 2

**growth_category**

Population is categorized based on population size.

### Step 3: Load

The transformed data is loaded into a SQLite database.

**Database File**

```text
database/etl.db
```

**Table Name**

```text
india_population
```

---

## Logging

Every ETL execution is logged into:

```text
logs/etl_pipeline.log
```

Information logged:

- Timestamp
- Pipeline Status
- Number of Rows Loaded
- Error Message (if any)

Example:

```text
2026-06-04 08:30:00 - INFO - SUCCESS | Rows Loaded=65
```

---

## Scheduling

The ETL pipeline is scheduled using APScheduler.

**Execution Frequency**

```text
Every 24 Hours
```

**Scheduler File**

```text
scheduler.py
```

---

## Technologies Used

- Python
- Pandas
- Requests
- SQLite
- SQLAlchemy
- APScheduler
- World Bank API

---

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run ETL Pipeline

```bash
python -m etl.pipeline
```

### 5. Run Scheduler

```bash
python scheduler.py
```

---

## Output

### Database File

```text
database/etl.db
```

### Log File

```text
logs/etl_pipeline.log
```

### Records Loaded

```text
65 Rows
```

---

# Screenshots / Demo

## Project Structure

![Project Structure](screenshots/structure.png)

---

## ETL Pipeline Execution

![Pipeline Execution](screenshots/pipeline.png)

---

## Log File Output

![Log File](screenshots/log.png)

---

## Database File

![Database File](screenshots/database.png)

---

## Scheduler Execution

![Scheduler Execution](screenshots/scheduler.png)

---

## Results

Successfully implemented:

- Data Extraction from World Bank API
- Data Transformation and Cleaning
- Missing Value Handling
- Derived Columns Creation
- Data Loading into SQLite Database
- Execution Logging
- Automatic Scheduling Every 24 Hours

---

## Conclusion

This project demonstrates a complete ETL pipeline that extracts real-world data from the World Bank API, performs cleaning and transformation operations, stores the processed data in SQLite, maintains execution logs, and automates execution using APScheduler.