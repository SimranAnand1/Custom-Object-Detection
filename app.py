import streamlit as st
from ultralytics import YOLO
from PIL import Image
import os

st.title("Custom Object Detection with YOLOv8")

model = YOLO("yolo11n.pt")  # or 'yolo11n.pt'

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Run Detection"):
        image_path = f"input_{uploaded_file.name}"
        image.save(image_path)

        results = model(image_path)
        results[0].save(filename="predicted.jpg")

        st.image("predicted.jpg", caption="Prediction Result", use_container_width=True)

        os.remove(image_path)
