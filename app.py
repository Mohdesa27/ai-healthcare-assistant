import streamlit as st

from utils.nlp_engine import predict_disease
from utils.severity import check_severity
from utils.api_handler import get_ai_response

# Page Config
st.set_page_config(
    page_title="AI Healthcare Assistant",
    page_icon="🏥",
    layout="centered"
)

# App Title
st.title("🏥 AI Healthcare Assistant")

st.markdown("""
### Features
- NLP-based Symptom Analysis
- ML Similarity Prediction
- Gemini AI API Integration
- Severity Detection
- Healthcare Guidance
""")

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# User Input
user_input = st.text_input(
    "Describe your symptoms:"
)

# Analyze Button
if st.button("Analyze"):

    if user_input:

        severity = check_severity(user_input)

        disease, advice = predict_disease(user_input)

        ai_response = get_ai_response(user_input)

        final_response = f"""
## 🩺 Health Analysis

### Severity
{severity}

### Predicted Condition
{disease}

### Recommended Care
{advice}

### AI Guidance
{ai_response}

---
⚠️ This project provides general healthcare information only.
"""

        st.session_state.messages.append(
            ("You", user_input)
        )

        st.session_state.messages.append(
            ("Assistant", final_response)
        )

# Display Messages
for sender, message in st.session_state.messages:

    if sender == "You":

        st.markdown("### 👨 You")
        st.write(message)

    else:

        st.markdown("### 🤖 Assistant")
        st.markdown(message)