# Product Information Quality Dashboard

## Overview

This project is a full-stack Python application that evaluates the quality of product information. It uses a SQLite database, SQLAlchemy, Streamlit, and pytest.

The app allows users to:

* Add products
* View product data
* Analyze product information quality
* Identify low-quality products

## Technologies Used

* Python
* SQLAlchemy
* SQLite
* Streamlit
* Pandas
* Faker
* Pytest

## Project Structure

* `models.py` → Defines database models
* `database.py` → Database connection setup
* `seed.py` → Seeds the database with sample data
* `app.py` → Streamlit dashboard
* `export.py` → Exports data to CSV
* `test_database.py` → Run tests

## Setup Instructions

1. Create and activate virtual environment:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```
pip install sqlalchemy streamlit pandas faker pytest
```

3. Initialize the database:

```
Create and Test Connection
```

4. Seed the database:

```
python seed.py
```

5. Run the Streamlit app:

```
streamlit run app.py
```

## Running Tests

Run the following command:

```
python -m pytest test_database.py -v
```

## CSV Export

To export product data:

```
python export.py
```

## Features

* Information scoring system for products
* Category-based attributes
* Flagged low-quality products (score < 2)
* Data validation
* Automated testing

## Lovable Dashboard

A dashboard was created using Lovable AI based on the exported CSV file.

## Author

Drequan Walker
