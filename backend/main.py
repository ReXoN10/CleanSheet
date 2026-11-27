from fastapi import FastAPI, UploadFile, File, HTTPException
from analyzer import analyze_csv
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"message": "CleanSheet API is running"}

@app.get("/about")
def about():
    return {
    "project": "CleanSheet",
    "purpose": "CSV Data Cleaning and Validation"
}

@app.post("/upload")
def upload_csv(file:UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only csv files are allowed. ")
    try:
        result = analyze_csv(file.file)
        return result
    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="File is empty. ")