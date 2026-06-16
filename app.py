import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from PIL import Image
import numpy as np

# Load model
model = tf.keras.models.load_model(
    "models/cats_dogs_model.keras"
)

# Title
st.title(" Cats vs Dogs Classifier")

st.write("Upload an image and the CNN model will predict whether it is a Cat or Dog.")

# Upload image
uploaded_file = st.file_uploader(
    "Choose an image...",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Display image
    img = Image.open(uploaded_file)

    st.image(
        img,
        caption="Uploaded Image",
        use_container_width=True
    )

    # Preprocess image
    img = img.resize((150, 150))

    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    # Predict
    prediction = model.predict(img_array)

    confidence = prediction[0][0]

    if confidence > 0.5:
        st.success(
            f" Dog ({confidence*100:.2f}% confidence)"
        )
    else:
        st.success(
            f" Cat ({(1-confidence)*100:.2f}% confidence)"
        )