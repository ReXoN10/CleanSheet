import pandas as pd

def analyze_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        total_rows, total_cols=df.shape
        missing_val = df.isnull().sum()
        duplicate = df.duplicated().sum()
        unique_val = df.nunique()
        invalid_emails = df[~df["email"].str.contains("@", na=False) | ~df["email"].str.contains(".", regex=False, na=False)]
        return {
            "total_rows": total_rows,
            "total_columns": total_cols,
            "missing_values": missing_val.to_dict(),
            "duplicate_rows": int(duplicate),
            "unique_values": unique_val.to_dict(),
            "invalid_emails": invalid_emails.to_dict(orient="records")
        }
    except FileNotFoundError:
        return "Please add an existing file. "

def clean_csv(df):
    df=df.drop_duplicates().copy()
    df["age"]=df["age"].fillna(df["age"].median())
    df["city"]=df["city"].fillna("unknown")
    df["city"]=df["city"].str.strip().str.title()
    valid_emails= (df["email"].str.contains("@", na=False) & df["email"].str.contains(".", regex=False, na=False))
    df=df[valid_emails]
    return df