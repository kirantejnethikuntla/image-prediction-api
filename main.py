from fastapi import FastAPI, UploadFile, File
from PIL import Image
from app.predict import predict_image

app = FastAPI(
    title="Image Prediction API"
)

@app.get("/")
def home():
    return {
        "message": "API Running Successfully"
    }

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    image = Image.open(file.file)

    result = predict_image(image)

    return result