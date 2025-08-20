# preprocess.py
import cv2
import os

IMG_SIZE = 224  # or 128

def preprocess_image(img_path):
    img = cv2.imread(img_path)
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0  # Normalize
    return img

# Example usage
image = preprocess_image('sample.jpg')
