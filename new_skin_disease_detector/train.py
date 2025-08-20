import os
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from model import get_model

# Paths and parameters
train_dir = 'data/train'
val_dir = 'data/val'
num_classes = 5
batch_size = 32
img_size = 224

datagen = ImageDataGenerator(rescale=1./255)

train_gen = datagen.flow_from_directory(
    train_dir,
    target_size=(img_size, img_size),
    batch_size=batch_size,
    class_mode='categorical'
)

val_gen = datagen.flow_from_directory(
    val_dir,
    target_size=(img_size, img_size),
    batch_size=batch_size,
    class_mode='categorical'
)

model = get_model((img_size, img_size, 3), num_classes)
model.fit(train_gen, validation_data=val_gen, epochs=10)
model.save('model.h5')
