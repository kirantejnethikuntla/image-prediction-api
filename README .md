# Image Prediction API

A Deep Learning-based Image Classification API built using TensorFlow and FastAPI. The API accepts an image as input and predicts the class of the image using a trained Convolutional Neural Network (CNN).

## Features

* Image Classification using TensorFlow/Keras
* REST API built with FastAPI
* Interactive API documentation with Swagger UI
* Predicts image classes from uploaded images
* JSON response with predicted class and confidence score

## Tech Stack

* Python
* TensorFlow / Keras
* FastAPI
* Uvicorn
* NumPy
* Pillow

## Project Structure

```text
image_prediction_api/
│
├── app/
│   ├── main.py
│   ├── predict.py
│   └── model_loader.py
│
├── model/
│   └── image_model.keras
│
├── train.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset

The model is trained on the CIFAR-10 dataset provided by TensorFlow.

Classes:

* Airplane
* Automobile
* Bird
* Cat
* Deer
* Dog
* Frog
* Horse
* Ship
* Truck

## Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd image_prediction_api
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment:

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Train Model

```bash
python train.py
```

The trained model will be saved in:

```text
model/image_model.keras
```

## Run API

```bash
uvicorn app.main:app --reload
```

Server will start at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

### Predict Image

```http
POST /predict
```

Upload an image file and receive the predicted class.

### Example Response

```json
{
  "class": "dog",
  "confidence": 97.85
}
```

## Future Improvements

* Custom Dataset Training
* Top-3 Predictions
* Model Deployment on Cloud
* Docker Support
* Authentication & Security
* Better CNN Architectures (ResNet, EfficientNet, MobileNet)

## Author

Kiran Tej

AIML Student | Machine Learning & Deep Learning Enthusiast
