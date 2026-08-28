from fastapi import FastAPI, UploadFile, File, HTTPException
import joblib
import pandas as pd
from io import BytesIO

app = FastAPI()
model = joblib.load("models/heart_disease_svm_model.joblib")

@app.get("/")
def home():
    return {"Message": "This is working"}

@app.put("/upload-csv")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    contents = await file.read()

    df = pd.read_csv(BytesIO(contents))

    prediction = model.predict(df)

    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(contents),
        "output": prediction.tolist()
    }