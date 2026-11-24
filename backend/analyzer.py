import pandas as pd

def analyze_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        total_rows, total_cols=df.shape
        missing_val = df.isnull().sum()
        duplicate = df.duplicated().sum()
        unique_val = df.nunique()
        invalid_emails = df[~df["email"].str.contains("@", na=False) | ~df["email"].str.contains(".", regex=False, na=False) ]
        return total_rows,total_cols,missing_val,duplicate,unique_val,invalid_emails
    except FileNotFoundError:
        return "Please add an existing file. "
    except pd.errors.EmptyDataError:
        return "This file is empty. "

print(analyze_csv("sample_data/customers.csv"))