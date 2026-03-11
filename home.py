import streamlit as st
import plotly.express as px
from data_loader import load_data

def show_home_page():
    """Display the home page"""
    data = load_data()
    
    st.title("SafeHer - Women Safety Analysis System")
    st.markdown("---")
    
    show_metrics(data)
    show_about_section()
    show_quick_stats(data)

def show_metrics(data):
    """Display key metrics"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Districts", data['District'].nunique())
    with col2:
        st.metric("Total States", data['State'].nunique())
    with col3:
        high_risk = len(data[data['Risk_Level'] == 'High'])
        st.metric("High Risk Areas", high_risk)

def show_about_section():
    """Display about SafeHer section"""
    st.markdown("### About SafeHer")
    st.info("""
    SafeHer is an AI-powered system designed to predict and visualize women's safety across different regions in India.
    
    **Features:**
    - Interactive data visualization with maps
    - Machine learning model for safety prediction
    - Real-time safety assessment for any district
    - Historical crime trend analysis
    """)

def show_quick_stats(data):
    """Display quick statistics chart"""
    st.markdown("### Quick Stats")
    risk_counts = data.groupby('Risk_Level').size().reset_index(name='Count')
    fig = px.pie(risk_counts, values='Count', names='Risk_Level', 
                 title='Risk Level Distribution',
                 color='Risk_Level',
                 color_discrete_map={'Low':'red', 'Medium':'orange', 'High':'green'})
    st.plotly_chart(fig, use_container_width=True)