import streamlit as st
from predict import predict_score  # Import the predict function from ml-code.py

def create_streamlit_app():
    # Set page configuration
    st.set_page_config(layout="wide", page_title="Score Predictor", page_icon="🎯")

    # Customize header with color
    st.markdown(
        """
        <style>
        .main-title {
            font-size: 40px;
            font-weight: bold;
            color: #FF6347; /* Tomato color */
            text-align: center;
        }
        .sub-header {
            font-size: 20px;
            font-weight: bold;
            color: #2E8B57; /* Sea green color */
        }
        .result-box {
            background-color: #F0F8FF; /* Alice blue */
            padding: 10px;
            border-radius: 10px;
            font-size: 18px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Main title
    st.markdown('<div class="main-title">🎯 Score Predictor</div>', unsafe_allow_html=True)

    # Add horizontal divider
    st.markdown("---")

    # User inputs
    st.markdown('<div class="sub-header">Enter the Inputs Below:</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)  # Split the layout into two columns

    with col1:
        a = st.number_input("Number 1", step=1.0)
        b = st.number_input("Number 2", step=1.0)

    with col2:
        c = st.number_input("Number 3", step=1.0)
        d = st.number_input("Number 4", step=1.0)

    # Submit button
    if st.button("Predict Score 🎲"):
        # Call the predict function
        result = predict_score(a, b, c, d)

        # Display the result in a styled box
        st.markdown('<div class="sub-header">Prediction Result:</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    create_streamlit_app()
