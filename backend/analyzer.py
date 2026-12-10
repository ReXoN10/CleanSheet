import pandas as pd

def validate_columns(df):
    required_columns = ["age", "city", "email"]
    missing_columns = []

    for col in required_columns:
        if col not in df.columns:
            missing_columns.append(col)

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

def analyze_csv(file_path):
    df = pd.read_csv(file_path)
    validate_columns(df)

    total_rows, total_cols = df.shape
    missing_val = df.isnull().sum()
    duplicate = df.duplicated().sum()
    unique_val = df.nunique()

    invalid_emails = df[
        ~df["email"].str.contains("@", na=False)
        | ~df["email"].str.contains(".", regex=False, na=False)
    ]

    return {
        "total_rows": total_rows,
        "total_columns": total_cols,
        "missing_values": missing_val.to_dict(),
        "duplicate_rows": int(duplicate),
        "unique_values": unique_val.to_dict(),
        "invalid_emails": invalid_emails.to_dict(orient="records")
    }

def clean_csv(df):
    validate_columns(df)

    df = df.drop_duplicates().copy()
    df["age"] = df["age"].fillna(df["age"].median())
    df["city"] = df["city"].fillna("Unknown")
    df["city"] = df["city"].str.strip().str.title()

    valid_emails = (
        df["email"].str.contains("@", na=False)
        & df["email"].str.contains(".", regex=False, na=False)
    )

    df = df[valid_emails]

    return df