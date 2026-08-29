# Event Ticket System - Data Pipeline Mini Project

## Overview

This project implements the Event Ticket System data pipeline described in the provided case study.

The pipeline:

1. Creates a MySQL `sales` table.
2. Reads third-party ticket sales from a CSV file.
3. Loads the records into MySQL using Python.
4. Finds the top-selling events from the past month.
5. Displays the results in a user-friendly format.

## Project Structure

```text
event-ticket-data-pipeline/
├── data/
│   └── third_party_sales.csv
├── sql/
│   └── create_sales_table.sql
├── src/
│   └── ticket_pipeline.py
├── logs/
│   └── execution_log.txt
└── README.md
```

## Technologies

- Python 3
- MySQL
- mysql-connector-python
- CSV

## Prerequisites

Install Python 3 and MySQL.

Install the MySQL Python connector:

```bash
pip3 install mysql-connector-python
```

## Database Setup

Start MySQL and run:

```bash
mysql -u YOUR_USERNAME -p
```

Then execute:

```sql
SOURCE sql/create_sales_table.sql;
```

This creates the `ticket_system` database and `sales` table.

## Database Connection

Open:

```text
src/ticket_pipeline.py
```

Replace these values with your MySQL credentials:

```python
connection = mysql.connector.connect(
    user="YOUR_USERNAME",
    password="YOUR_PASSWORD",
    host="YOUR_HOSTNAME",
    port=3306,
    database="ticket_system"
)
```

Do not commit real passwords to GitHub.

## Run the Pipeline

From the project root:

```bash
python3 src/ticket_pipeline.py
```

The program connects to MySQL, loads the CSV records, commits the transaction, runs the popularity query, displays the results, and closes the connection.

## Verify the Loaded Data

Run:

```sql
USE ticket_system;

SELECT COUNT(*) FROM sales;

SELECT * FROM sales;

SELECT
    event_name,
    SUM(num_tickets) AS total_tickets_sold
FROM sales
WHERE trans_date >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
GROUP BY event_name
ORDER BY total_tickets_sold DESC
LIMIT 5;
```

## Important Data Note

The supplied CSV contains 10 fields and does not contain a header row. The Python loader therefore reads every row as data.

The supplied CSV also uses date values for `trans_date` (for example, `2020-08-01`), so the implementation uses MySQL `DATE` for `trans_date`.

## Execution Log

After a successful run, capture the terminal output in:

```text
logs/execution_log.txt
```

Example format:

```text
Database connection successful.
5 records loaded successfully.

Here are the most popular tickets in the past month:
- ...

Database connection closed.
```

Replace the example output with the actual output from your successful run.

## GitHub Submission

Before pushing the project:

1. Remove any passwords or secrets from the Python code.
2. Verify the pipeline runs successfully.
3. Save the successful terminal output in `logs/execution_log.txt`.
4. Commit the project to Git.
5. Push it to GitHub.

Suggested commands:

```bash
git init
git add .
git commit -m "Build event ticket data pipeline"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
