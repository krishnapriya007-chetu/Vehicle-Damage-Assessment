import streamlit as st
from ultralytics import YOLO
from PIL import Image
import tempfile
import pandas as pd
# ------------------ CONFIG ------------------ #
st.set_page_config(
    page_title="AI Vehicle Damage Assessment",
    page_icon="🚗",
    layout="wide"
)

# ------------------ LOAD MODEL ------------------ #
@st.cache_resource
def load_model():
    return YOLO("best.pt")   # local file

model = load_model()

# ------------------ UI HEADER ------------------ #
st.title("🚗 AI-Powered Vehicle Damage Assessment System")
st.markdown(
    """
    Upload a vehicle image and our AI model will:
    - Detect damaged components  
    - Classify affected parts  
    - Estimate repair cost instantly  
    """
)

st.divider()

# ------------------ COST DICTIONARY ------------------ #
damage_cost = {
    "Bonnet": 8000,
    "Bumper": 5000,
    "Dickey": 7000,
    "Door": 6000,
    "Fender": 4000,
    "Light": 3000,
    "Windshield": 9000
}

# ------------------ FILE UPLOAD ------------------ #
uploaded_file = st.file_uploader("📤 Upload Vehicle Image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:

    col1, col2 = st.columns(2)

    image = Image.open(uploaded_file)

    with col1:
        st.subheader("📷 Uploaded Image")
        st.image(image, width="stretch")

    # Save temporarily for YOLO
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        image.save(tmp.name)
        results = model.predict(tmp.name, conf=0.5)

    result = results[0]

    detected_parts = []
    total_cost = 0
    confidence_scores = []

    for box in result.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        class_name = model.names[cls_id]

        detected_parts.append(class_name)
        confidence_scores.append(round(conf, 2))

        if class_name in damage_cost:
            total_cost += damage_cost[class_name]

    unique_parts = list(set(detected_parts))

    with col2:
        st.subheader("🔍 Detection Result")
        st.image(result.plot(), width="stretch")

        if unique_parts:
            st.subheader("🧩 Damaged Components Detected")

            data = []
            for part in unique_parts:
                data.append({
                    "Component": part,
                    "Estimated Repair Cost (₹)": damage_cost.get(part, 0)
                })

            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)

            st.markdown("### 💰 Total Estimated Repair Cost")
            st.success(f"₹ {total_cost:,}")

        else:
            st.warning("No damage detected.")

    st.divider()

    st.markdown(
        """
        ### 🚀 Business Impact
        - Reduces manual inspection time  
        - Enables faster insurance claims  
        - Supports workshop automation  
        - Improves customer transparency  
        """
    )
def calculate_average(numbers):
    return sum(numbers) / len(numbers)
