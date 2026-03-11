import streamlit as st
import plotly.express as px
from data_loader import load_data

def show_model_info_page():
    """Display the model information page"""
    data = load_data()
    
    st.title("Model Information")
    st.markdown("---")
    
    show_model_details(data)
    show_performance_insights(data)
    show_how_it_works()

def show_model_details(data):
    """Display model details and specifications"""
    st.subheader("Model Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info(f"""
        **Model Type:** Random Forest Classifier
        
        **Purpose:** Predict safety risk level for women based on crime statistics
        
        **Input Features:**
        - Harassment Cases
        - Domestic Violence Cases
        - Kidnapping Cases
        - Sexual Assault Cases
        - Rape Cases
        """)
    
    with col2:
        st.success(f"""
        **Output:** Risk Level Classification
        - Low Risk
        - Medium Risk
        - High Risk
        
        **Training Data:** Historical crime data from {data['Year'].min()} to {data['Year'].max()}
        
        **Coverage:** {data['State'].nunique()} states, {data['District'].nunique()} districts
        """)

def show_performance_insights(data):
    """Display model performance insights"""
    st.subheader("Model Performance Insights")
    
    # Risk level distribution
    risk_dist = data['Risk_Level'].value_counts()
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_dist = px.pie(values=risk_dist.values, names=risk_dist.index,
                         title="Training Data Distribution",
                         color=risk_dist.index,
                         color_discrete_map={'Low':'red', 'Medium':'orange', 'High':'green'})
        st.plotly_chart(fig_dist, use_container_width=True)
    
    with col2:
        st.metric("Total Training Samples", len(data))
        st.metric("Features Used", 5)
        st.metric("Model Algorithm", "Random Forest")

def show_how_it_works():
    """Explain how the model works"""
    st.subheader("How It Works")
    st.markdown("""
    1. **Data Collection:** Historical crime data is collected from various districts
    2. **Feature Engineering:** Crime statistics are processed and weighted
    3. **Model Training:** Random Forest algorithm learns patterns from historical data
    4. **Prediction:** Model predicts risk level based on input crime statistics
    5. **Visualization:** Results are displayed on interactive maps and charts
    """)