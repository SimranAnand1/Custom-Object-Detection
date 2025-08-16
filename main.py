from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from ultralytics import YOLO
import shutil
import os
from PIL import Image

app = FastAPI()

# Load the YOLOv8 model
model = YOLO("yolo11n.pt")  # or use 'yolo11n.pt' if that's the preferred one

@app.post("/detect object/")
async def predict(file: UploadFile = File(...)):
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    results = model(file_path)

    results[0].save(filename="result.jpg")  # Save the result image

    os.remove(file_path)

    return JSONResponse(content={"message": "Prediction complete. Check 'result.jpg'"})
