import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_data, get_district_coordinates

def show_visualization_page():
    """Display the data visualization page"""
    data = load_data()
    district_coords = get_district_coordinates()
    
    st.title("Data Visualization & Maps")
    st.markdown("---")
    
    # Prepare map data
    avg_risk = data.groupby('District').agg({
        'Risk_Percentage': 'mean',
        'Total_Crimes': 'sum',
        'State': 'first',
        'Risk_Level': lambda x: x.mode()[0]
    }).reset_index()
    
    avg_risk['Latitude'] = avg_risk['District'].map(lambda x: district_coords.get(x, [20.5937, 78.9629])[0])
    avg_risk['Longitude'] = avg_risk['District'].map(lambda x: district_coords.get(x, [20.5937, 78.9629])[1])
    
    # Interactive Map
    show_safety_map(avg_risk)
    
    # State-wise analysis
    show_state_analysis(data)
    
    # Crime type breakdown
    show_crime_type_analysis(data)

def show_safety_map(avg_risk):
    """Display interactive safety risk map"""
    st.subheader("Safety Risk Map of India")
    
    fig_map = px.scatter_mapbox(
        avg_risk,
        lat='Latitude',
        lon='Longitude',
        size='Risk_Percentage',
        color='Risk_Level',
        hover_name='District',
        hover_data={'State': True, 'Risk_Percentage': ':.2f', 'Total_Crimes': True,
                    'Latitude': False, 'Longitude': False},
        color_discrete_map={'Low': 'red', 'Medium': 'orange', 'High': 'green'},
        zoom=4,
        height=600,
        title="Women Safety Risk Levels Across India"
    )
    
    fig_map.update_layout(mapbox_style="open-street-map")
    st.plotly_chart(fig_map, use_container_width=True)

def show_state_analysis(data):
    """Display state-wise crime analysis"""
    st.subheader("State-wise Crime Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        state_crimes = data.groupby('State')['Total_Crimes'].sum().sort_values(ascending=False)
        fig_state = px.bar(state_crimes, title="Total Crimes by State",
                          labels={'value': 'Total Crimes', 'State': 'State'})
        st.plotly_chart(fig_state, use_container_width=True)
    
    with col2:
        state_risk = data.groupby('State')['Risk_Percentage'].mean().sort_values(ascending=False)
        fig_risk = px.bar(state_risk, title="Average Risk Percentage by State",
                         labels={'value': 'Risk %', 'State': 'State'},
                         color=state_risk.values,
                         color_continuous_scale='Reds')
        st.plotly_chart(fig_risk, use_container_width=True)

def show_crime_type_analysis(data):
    """Display crime type breakdown analysis"""
    st.subheader("Crime Type Analysis")
    
    crime_types = ['Harassment_Cases', 'Domestic_Violence_Cases', 
                   'Kidnapping_Cases', 'Sexual_Assault_Cases', 'Rape_Cases']
    crime_totals = data[crime_types].sum()
    
    fig_crimes = px.bar(x=crime_totals.index, y=crime_totals.values,
                       title="Total Cases by Crime Type",
                       labels={'x': 'Crime Type', 'y': 'Total Cases'},
                       color=crime_totals.values,
                       color_continuous_scale='Reds')
    st.plotly_chart(fig_crimes, use_container_width=True)