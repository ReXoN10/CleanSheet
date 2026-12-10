# CleanSheet – CSV Data Cleaning & Validation API

CleanSheet is a Python-based REST API that analyzes, validates, and cleans CSV files. It helps users identify common data issues and download a cleaned version of their dataset.

## Features

- Upload CSV files for analysis.
- View total rows and columns.
- Identify missing values in each column.
- Detect duplicate rows.
- Count unique values in each column.
- Identify basic invalid email formats.
- Remove duplicate rows.
- Fill missing age values using the median.
- Fill missing city values with `"Unknown"`.
- Standardize city names by removing extra spaces and applying title case.
- Remove rows containing invalid email values.
- Download the cleaned CSV file.
- Validate required columns and handle common file errors.

## Tech Stack

- **Python** – Core programming language
- **FastAPI** – REST API framework
- **Pandas** – CSV analysis and data cleaning
- **Uvicorn** – ASGI server
- **Git & GitHub** – Version control

## Project Structure

```text
Cleansheet/
│
├── backend/
│   ├── analyzer.py
│   ├── main.py
│   ├── requirements.txt
│   └── test_cleaning.py
│
├── sample_data/
│   ├── customers.csv
│   └── empty.csv
│
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ReXoN10/Cleansheet.git
cd Cleansheet
```

### 2. Navigate to the backend folder

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**
```powershell
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the API server

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/about` | Get project information |
| POST | `/upload` | Upload and analyze a CSV file |
| POST | `/clean` | Clean a CSV file and download the result |

## Required CSV Columns

CleanSheet currently expects these columns:

- `age`
- `city`
- `email`

You can use the sample CSV files in the `sample_data` folder to test the API.

## Running Tests

Navigate to the backend folder, activate the virtual environment, and run:

```bash
python test_cleaning.py
```

The test script checks duplicate removal, missing-value handling, and email validation in the cleaned dataset.

## Future Improvements

- More advanced data validation.
- Support for customizable cleaning rules.
- Expanded automated test coverage.
- Database integration.
- Frontend interface.
- Cloud deployment.

## Author

**Mohit Bhuyan**

GitHub: [ReXoN10](https://github.com/ReXoN10)