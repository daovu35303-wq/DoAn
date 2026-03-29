import os
import cv2
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

def load_data(folder, label):
    X = []
    y = []

    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        img = cv2.imread(path, 0)

        if img is None:
            continue

        img = cv2.resize(img, (64, 64))
        X.append(img.flatten())
        y.append(label)

    return X, y


def train():
    X = []
    y = []

    X1, y1 = load_data("images/malware", 1)
    X2, y2 = load_data("images/benign", 0)

    X = X1 + X2
    y = y1 + y2

    model = RandomForestClassifier(n_estimators=100)
    model.fit(X, y)

    joblib.dump(model, "model/model.pkl")
    print("Model trained!")

if __name__ == "__main__":
    train()