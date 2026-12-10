from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from analyzer import analyze_csv, clean_csv
from io import BytesIO, StringIO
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
def upload_csv(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed.")

    try:
        result = analyze_csv(file.file)
        return result

    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="File is empty.")

    except pd.errors.ParserError:
        raise HTTPException(status_code=400, detail="Invalid CSV format.")

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/clean")
async def clean_file(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed.")

    contents = await file.read()

    if not contents:
        raise HTTPException(status_code=400, detail="File is empty.")

    try:
        df = pd.read_csv(BytesIO(contents))
        cleaned_df = clean_csv(df)

    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="File is empty.")

    except pd.errors.ParserError:
        raise HTTPException(status_code=400, detail="Invalid CSV format.")

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    output = StringIO()
    cleaned_df.to_csv(output, index=False)
    output.seek(0)

    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=cleaned.csv"
        }
    )