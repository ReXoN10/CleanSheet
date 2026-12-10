
import pandas as pd
from analyzer import clean_csv

df = pd.read_csv("../sample_data/customers.csv")

cleaned_df = clean_csv(df)

#Test 1: no duplicate rows should remain
assert cleaned_df.duplicated().sum() == 0

#Test 2: No missing ages should remain
assert cleaned_df["age"].isnull().sum() == 0

#Test 3: No missing cities should remain
assert cleaned_df["city"].isnull().sum() == 0

#Test 4: no invalid emails should remain.
assert cleaned_df["email"].str.contains(
    r"^[^@\s]+@[^@\s]+\.[^@\s]+$",
    na=False
).all()

print("All cleaning tests passed!")
