import pandas as pd
import joblib
import streamlit as st

@st.cache_data
def load_data():
    """Load the crime dataset"""
    return pd.read_csv("crime_data.csv")

@st.cache_resource
def load_model():
    """Load the trained machine learning model"""
    return joblib.load("safeher_model.pkl")

def get_district_coordinates():
    """Return dictionary of district coordinates"""
    return {
        "Hyderabad": [17.3850, 78.4867],
        "Warangal": [17.9784, 79.5941],
        "Delhi": [28.7041, 77.1025],
        "Mumbai": [19.0760, 72.8777],
        "Bangalore": [12.9716, 77.5946],
        "Chennai": [13.0827, 80.2707],
        "Kolkata": [22.5726, 88.3639],
        "Patna": [25.5941, 85.1376],
        "Visakhapatnam": [17.6869, 83.2185],
        "Ahmedabad": [23.0225, 72.5714],
        "Rajkot": [22.3039, 70.8022],
        "Surat": [21.1702, 72.8311],
        "Faridabad": [28.4089, 77.3178],
        "Srinagar": [34.0837, 74.7973],
        "Bhopal": [23.2599, 77.4126],
        "Indore": [22.7196, 75.8577],
        "Kalyan": [19.2403, 73.1305],
        "Nagpur": [21.1458, 79.0882],
        "Nashik": [19.9975, 73.7898],
        "Pune": [18.5204, 73.8567],
        "Thane": [19.2183, 72.9781],
        "Vasai": [19.4612, 72.7985],
        "Ludhiana": [30.9010, 75.8573],
        "Jaipur": [26.9124, 75.7873],
        "Agra": [27.1767, 78.0081],
        "Ghaziabad": [28.6692, 77.4538],
        "Kanpur": [26.4499, 80.3319],
        "Lucknow": [26.8467, 80.9462],
        "Meerut": [28.9845, 77.7064],
        "Varanasi": [25.3176, 82.9739]
    }