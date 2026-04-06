import os
import cv2
import numpy as np
from tensorflow.keras import layers, models

IMG_SIZE = 64


def load_data(folder, label):
    X, y = [], []

    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        img = cv2.imread(path, 0)

        if img is None:
            continue

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        X.append(img)
        y.append(label)

    return X, y


def train():
    X1, y1 = load_data("images/malware", 1)
    X2, y2 = load_data("images/benign", 0)

    X = np.array(X1 + X2)
    y = np.array(y1 + y2)

    X = X / 255.0
    X = X.reshape(-1, 64, 64, 1)

    model = models.Sequential([
        layers.Conv2D(32, (3,3), activation='relu', input_shape=(64,64,1)),
        layers.MaxPooling2D(),
        layers.Conv2D(64, (3,3), activation='relu'),
        layers.MaxPooling2D(),
        layers.Flatten(),
        layers.Dense(128, activation='relu'),
        layers.Dense(1, activation='sigmoid')
    ])

    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    model.fit(X, y, epochs=5, batch_size=32)

    os.makedirs("model", exist_ok=True)
    model.save("model/cnn_model.h5")

    print("Training complete!")
    
    

if __name__ == "__main__":
    train()