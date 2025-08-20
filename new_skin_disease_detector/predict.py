# predict.py
import numpy as np
from tensorflow.keras.preprocessing import image
from model import get_model

model = get_model()  # use same shape/classes as training
model.load_weights('your_trained_weights.h5')

def predict(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)/255.0
    x = np.expand_dims(x, axis=0)
    preds = model.predict(x)
    pred_class = np.argmax(preds[0])
    confidence = np.max(preds)
    return pred_class, confidence

# Example usage
pred, conf = predict('example.jpg')
