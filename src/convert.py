import numpy as np
import cv2
import os

def binary_to_image(input_path, output_path):
    with open(input_path, 'rb') as f:
        data = f.read()

    arr = np.frombuffer(data, dtype=np.uint8)

    size = int(np.sqrt(len(arr)))
    arr = arr[:size*size]

    img = arr.reshape((size, size))

    cv2.imwrite(output_path, img)
    return output_path


def convert_folder(input_folder, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for file in os.listdir(input_folder):
        in_path = os.path.join(input_folder, file)
        out_path = os.path.join(output_folder, file + ".png")

        try:
            binary_to_image(in_path, out_path)
        except:
            print("Error:", file)