from PIL import Image
import numpy as np
from app.model_loader import model

classes = [
    "airplane",
    "cat",
    "deer",
    "dog",
    "frog",
    "horse",
    "ship",
    "truck"
]

def predict_image(image):

    image = image.resize((32, 32))

    img = np.array(image)

    img = img / 255.0

    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    print("Raw Prediction:", prediction)
    print("Predicted Class Index:", np.argmax(prediction))

    class_index = np.argmax(prediction)

    confidence = float(np.max(prediction))

    return {
        "class": classes[class_index],
        "confidence": round(confidence * 100, 2)
    }