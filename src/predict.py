import cv2
import numpy as np
from tensorflow.keras.models import load_model

def get_model():
    global model
    if model is None:
        if not os.path.exists("model/cnn_model.h5"):
            raise Exception("❌ Chưa train model! Hãy chạy train trước.")
        model = load_model("model/cnn_model.h5")
    return model

def predict_image(image_path):
    img = cv2.imread(image_path, 0)

    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = img.reshape(1, 64, 64, 1)

    pred = model.predict(img)[0][0]

    return "Malware" if pred > 0.5 else "Benign"