import cv2
import numpy as np
import joblib

def predict_image(image_path):
    model = joblib.load("model/model.pkl")

    img = cv2.imread(image_path, 0)
    img = cv2.resize(img, (64, 64))

    data = img.flatten().reshape(1, -1)

    pred = model.predict(data)[0]

    if pred == 1:
        return "Malware"
    else:
        return "Benign"