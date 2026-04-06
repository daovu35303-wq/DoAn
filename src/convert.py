import numpy as np
import cv2
import os

IMG_SIZE = 64

def binary_to_image(input_path, output_path):
    with open(input_path, 'rb') as f:
        data = f.read()

    arr = np.frombuffer(data, dtype=np.uint8)

    size = int(np.sqrt(len(arr)))
    arr = arr[:size * size]

    img = arr.reshape((size, size))
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

    cv2.imwrite(output_path, img)
    return output_path

