import random

# Waste sort logic:

def sort_waste(item):
    item = item.lower().strip()
    recyclable = [
        "plastic bottle",
        "can",
        "plastic bag"
    ]
    non_recyclable = [
        "tissue",
        "used oil",
        "food waste"
    ]
    if item in recyclable:
        return "This item can be recycled."

    elif item in non_recyclable:
        return "This item cannot be recycled."

    else:
        return "Sorry, I don't recognize this item."

from keras.models import load_model
from PIL import Image, ImageOps
import numpy as np


def prediksi(model_path, label_path, image_path):
    np.set_printoptions(suppress=True)

    # Load the model
    model = load_model(model_path, compile=False)

    # Load the labels
    class_names = open(label_path, "r").readlines()

    # Create the array of the right shape to feed into the keras model
    # The 'length' or number of images you can put into the array is
    # determined by the first position in the shape tuple, in this case 1
    data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

    # Replace this with the path to your image
    image = Image.open(image_path).convert("RGB")

    # resizing the image to be at least 224x224 and then cropping from the center
    size = (224, 224)
    image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

    # turn the image into a numpy array
    image_array = np.asarray(image)

    # Normalize the image
    normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

     # Load the image into the array
    data[0] = normalized_image_array

    # Predict
    prediction = model.predict(data)
    index = np.argmax(prediction)

    # Labels from the file look like "0 Clean\n", so strip the newline and the "0 " prefix
    class_name = class_names[index].strip()
    label = class_name[2:]
    confidence_score = float(prediction[0][index])

    # Pick the description for each class
    if label == "Clean":
        deskripsi = ("Image yang diberi oleh pengguna memasuki dalam klasifikasi bersih.")
    elif label == "Dirty, Dusty, Trashy, Not clean":
        deskripsi = ("Image yang diberi oleh pengguna memasuki dalam klasifikasi kotor atau kurang bersih.")
    elif label == "Full and Colorful":
        deskripsi = ("Image yang diberi oleh pengguna memasuki dalam klasifikasi penuh atau sangat berwarna dan berantakan.")
    else:
        deskripsi = "Sepertinya image yang diberikan tidak sesuai dengan apapun di database."

    # Build the final message and return it
    hasil = (
        f"Hasil Prediksi: {label}\n"
        f"Confidence Score: {confidence_score:.4f}\n"
        f"{deskripsi}"
    )
    return hasil
