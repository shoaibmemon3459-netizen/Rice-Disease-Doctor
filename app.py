import streamlit as st
import tensorflow as tf
from pathlib import Path
import numpy as np
import json
from PIL import Image
from knowledge_base import disease_info

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Rice Disease Detection",
    page_icon="🌾",
    layout="wide"
)

# ==========================================
# CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "Best_EfficientNetV2B0_PaddyDoctor.keras"
CLASS_NAMES_PATH = BASE_DIR / "class_names.json"

# Choose the preprocessing used during model training:
# "none"       : Model receives pixel values 0-255
# "rescale"    : Pixel values divided by 255
# "minus1_1"   : Pixel values scaled to -1 to 1
PREPROCESS_MODE = "none"

# ==========================================
# LOAD MODEL
# ==========================================

@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        MODEL_PATH,
        compile=False
    )


@st.cache_data
def load_class_names():
    with open(CLASS_NAMES_PATH, "r") as file:
        return json.load(file)


model = load_model()
class_names = load_class_names()

# Get input dimensions from model
IMAGE_HEIGHT = model.input_shape[1]
IMAGE_WIDTH = model.input_shape[2]


# ==========================================
# IMAGE PREPROCESSING
# ==========================================

def preprocess_image(image):

    image = image.convert("RGB")

    image = image.resize(
        (IMAGE_WIDTH, IMAGE_HEIGHT)
    )

    image = np.array(image, dtype=np.float32)

    if PREPROCESS_MODE == "rescale":
        image = image / 255.0

    elif PREPROCESS_MODE == "minus1_1":
        image = (image / 127.5) - 1.0

    image = np.expand_dims(image, axis=0)

    return image


# ==========================================
# PREDICTION
# ==========================================

def predict_disease(image):

    processed_image = preprocess_image(image)

    predictions = model.predict(
        processed_image,
        verbose=0
    )

    probabilities = predictions[0]

    predicted_index = np.argmax(probabilities)

    predicted_class = class_names[predicted_index]

    confidence = float(probabilities[predicted_index]) * 100

    return predicted_class, confidence, probabilities


def clear_prediction():
    """Forget the old result when the uploaded image changes."""
    st.session_state.pop("prediction", None)


# ==========================================
# MAIN GUI
# ==========================================

st.title("🌾 Rice Disease Classification System")

st.markdown(
    """
    ### AI-Powered Rice Leaf Disease Detection

    Upload an image of a rice leaf to identify potential
    diseases using a deep learning classification model.
    """
)

st.divider()

# Two-column layout

left_col, right_col = st.columns([1, 1])

with left_col:

    st.subheader("📤 Upload Rice Leaf Image")

    uploaded_file = st.file_uploader(
        "Choose a rice leaf image",
        type=["jpg", "jpeg", "png"],
        on_change=clear_prediction
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Rice Leaf",
            width="stretch"
        )


with right_col:

    st.subheader("🔍 Disease Detection")

    if uploaded_file is not None:

        if st.button(
            "Predict Disease",
            width="stretch",
            type="primary"
        ):

            with st.spinner("Analyzing rice leaf image..."):

                predicted_class, confidence, probabilities = (
                    predict_disease(image)
                )

            st.session_state.prediction = predicted_class
            st.session_state.confidence = confidence
            st.session_state.probabilities = probabilities

    if uploaded_file is None:

        st.info("Please upload a rice leaf image to begin.")

    elif "prediction" in st.session_state:

        predicted_class = st.session_state.prediction
        confidence = st.session_state.confidence

        st.success("Prediction completed!")

        st.markdown("### Predicted Disease")

        st.subheader(
            predicted_class.replace("_", " ").title()
        )

        st.metric(
            "Prediction Confidence",
            f"{confidence:.2f}%"
        )

        st.progress(
            min(confidence / 100, 1.0)
        )

        if confidence < 60:
            st.warning(
                "Low-confidence prediction. "
                "Consider uploading a clearer image "
                "and seeking expert verification."
            )

        # Disease information

        info = disease_info.get(
            predicted_class.lower(),
            {
                "description": (
                    "No detailed disease information is "
                    "currently available for this class."
                ),
                "management": [
                    "Consult a local agricultural expert.",
                    "Monitor the crop for further symptoms."
                ]
            }
        )

        st.divider()

        st.markdown("### 📝 Disease Information")

        st.write(info["description"])

        st.markdown("### 🌱 Recommended Management")

        for recommendation in info["management"]:
            st.markdown(f"- {recommendation}")

        if info.get("sources"):
            with st.expander("📚 Sources"):
                for url in info["sources"]:
                    st.markdown(f"- {url}")

        st.caption(
            "AI predictions are preliminary and should be "
            "verified before taking crop-management decisions."
        )


# ==========================================
# CLASS PROBABILITY DETAILS
# ==========================================

if uploaded_file is not None and "prediction" in st.session_state:

    st.divider()

    st.subheader("📊 Class-wise Prediction Probabilities")

    probabilities = st.session_state.probabilities

    for name, probability in zip(class_names, probabilities):

        percentage = float(probability) * 100

        st.write(
            f"**{name.replace('_', ' ').title()}** "
            f"— {percentage:.2f}%"
        )

        st.progress(
            min(percentage / 100, 1.0)
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Rice Disease Classification System<br>
        Developed using TensorFlow, Keras and Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
