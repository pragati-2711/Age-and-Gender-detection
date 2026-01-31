import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os
import tensorflow as tf

# --- PAGE CONFIG ---
st.set_page_config(page_title="Age & Gender Detector", layout="wide")
# --- CUSTOM CSS FOR STYLING ---
st.markdown("""
    <style>
    .main { background-color: #87CEEB;}
    .stMetric { background-color: #87CEEB; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# --- STEP 1: LOAD YOUR MODEL ---
@st.cache_resource
def load_detection_model():
    model = tf.keras.models.load_model('age_gender_model.keras')
    return "Model Loaded Successfully"

my_model = load_detection_model()

# --- SIDEBAR SETTINGS ---
st.sidebar.title("⚙️ Settings")
app_mode = st.sidebar.selectbox("Choose the App Mode", ["About Project", "Upload Image", "Live Webcam"])
confidence_threshold = st.sidebar.slider("Confidence Threshold", 0.0, 1.0, 0.5)

# --- MAIN UI LOGIC ---
if app_mode == "About Project":
    st.title("👤 Age & Gender Detection Project")
    st.markdown("""
    Welcome! This AI-powered tool analyzes facial features to estimate **Age** and **Gender**.
    - **Upload Image:** Process a static photo.
    - **Live Webcam:** Real-time detection using your camera.
    """)

elif app_mode == "Upload Image":
    st.title("🖼️ Image Detection")
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        # Convert file to OpenCV format
        image = Image.open(uploaded_file)
        img_array = np.array(image)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.image(image, caption="Original Image", use_container_width=True)
            
        with col2:
            st.write("### Analysis Result")
            # --- RUN YOUR MODEL HERE ---
            # result_img, age, gender = your_model_function(img_array)
            
            # Placeholder display
            st.metric("Estimated Age", "24-30")
            st.metric("Gender", "Male")
            st.progress(0.85, text="Model Confidence: 85%")

elif app_mode == "Live Webcam":
    st.title("🎥 Real-time Detection")
    img_file_buffer = st.camera_input("Take a snapshot to analyze")

    if img_file_buffer is not None:
        # Convert buffer to image
        img = Image.open(img_file_buffer)
        img_array = np.array(img)
        
        # Display results below
        c1, c2 = st.columns(2)
        with c1:
            st.image(img, caption="Captured Frame")
        with c2:
            # TODO: Call your model prediction function here
            st.subheader("Results")
            st.write("**Age Range:** 18-22")
            st.write("**Gender:** Female")