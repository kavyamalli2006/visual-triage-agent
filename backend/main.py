from fastapi import FastAPI, UploadFile, File
from PIL import Image
import io
from yolo_model import analyze_image

app = FastAPI(title="YOLO Visual Triage Agent")

@app.get("/")
def home():
    return {"message": "YOLO Triage API Running"}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")

    result = analyze_image(image)
    return result