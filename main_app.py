import streamlit as st
from home import show_home_page
from visualization import show_visualization_page
from model_info import show_model_info_page
from prediction import show_prediction_page

# Page configuration
st.set_page_config(
    page_title="SafeHer - Women Safety Predictor",
    page_icon="🛡",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    """Main application function"""
    # Sidebar navigation
    st.sidebar.title("SafeHer Navigation")
    page = st.sidebar.radio(
        "Go to",
        ["Home", "Data Visualization", "Model Info", "Safety Prediction"]
    )

    # Route to appropriate page
    if page == "Home":
        show_home_page()
    elif page == "Data Visualization":
        show_visualization_page()
    elif page == "Model Info":
        show_model_info_page()
    elif page == "Safety Prediction":
        show_prediction_page()

    # Footer
    st.sidebar.markdown("---")
    st.sidebar.info("SafeHer v1.0 - Women Safety Analysis System")

if __name__ == "__main__":
    main()