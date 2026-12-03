# YOLOv8 Blood Cell Detection
import streamlit as st
from PIL import Image
from ultralytics import YOLO

# Page config
st.set_page_config(page_title=" Blood Cell Detector", page_icon="💀", layout="wide")

# Cyberpunk CSS
st.markdown("""
<style>

body {
    background-color: #0a0f1f;
}

.big-title {
    font-size: 50px !important;
    font-weight: 900 !important;
    text-align: center;
    color: #ff009d !important;
    text-shadow: 0px 0px 20px #ff009d;
    margin-bottom: 20px;
}

.upload-box {
    border: 2px dashed #ff009d;
    padding: 20px;
    border-radius: 15px;
    background: rgba(255, 0, 157, 0.05);
    box-shadow: 0px 0px 15px #ff009d55;
}

.cyber-button {
    background-color: #00eaff !important;
    color: black !important;
    font-weight: 800 !important;
    border-radius: 10px !important;
    padding: 12px 20px !important;
    box-shadow: 0px 0px 15px #00eaff;
    border: 2px solid #00eaff !important;
}

.cyber-button:hover {
    background-color: black !important;
    color: #00eaff !important;
    border: 2px solid #00eaff !important;
    box-shadow: 0px 0px 25px #00eaff;
}

.card {
    padding: 20px;
    border-radius: 12px;
    background-color: #11182f;
    color: #00eaff;
    text-align: center;
    font-size: 24px;
    font-weight: 700;
    box-shadow: 0px 0px 20px #00eaff55;
    border: 2px solid #00eaff;
}

</style>
""", unsafe_allow_html=True)

# Load model
model = YOLO("best.pt")

# Title
st.markdown("<h1 class='big-title'> BLOOD CELL DETECTOR </h1>", unsafe_allow_html=True)

# Upload box
st.markdown("<div class='upload-box'>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("Upload Your Image", type=["jpg", "jpeg", "png"])
st.markdown("</div>", unsafe_allow_html=True)

if uploaded_file:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.image(image, caption="Uploaded Image", use_column_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(" RUN DETECTION ", key="detect", help="Start YOLO model", use_container_width=True):
        results = model(image)
        result_image = results[0].plot()

        with col2:
            st.image(result_image, caption="Detection Result", use_column_width=True)

        # Count classes
        boxes = results[0].boxes
        cls = boxes.cls.tolist()

        wbc = cls.count(0)
        rbc = cls.count(1)
        plat = cls.count(2)

        st.markdown("### CELL COUNT SUMMARY ")

        c1, c2, c3 = st.columns(3)
        c1.markdown(f"<div class='card'>WBC<br>{wbc}</div>", unsafe_allow_html=True)
        c2.markdown(f"<div class='card'>RBC<br>{rbc}</div>", unsafe_allow_html=True)
        c3.markdown(f"<div class='card'>Platelets<br>{plat}</div>", unsafe_allow_html=True)
