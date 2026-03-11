import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data_loader import load_data, load_model

def predict_safety_level(harassment, domestic, kidnap, assault, rape, model):
    """Predict safety level based on crime statistics"""
    prediction = model.predict([[harassment, domestic, kidnap, assault, rape]])[0]
    return prediction

def get_safety_color(prediction):
    """Get colored text based on prediction - Low=Red (dangerous), High=Green (safe)"""
    if prediction == "Low":
        return ":red[Low Risk]"
    elif prediction == "Medium":
        return ":orange[Medium Risk]"
    else:
        return ":green[High Risk]"

def display_safety_alert(avg_risk, prediction):
    """Display appropriate safety alert based on risk level"""
    if prediction == "High" or avg_risk > 70:
        st.error("HIGH RISK ALERT: This area requires increased patrolling and safety measures!")
    elif prediction == "Medium" or avg_risk > 40:
        st.warning("MEDIUM RISK: Exercise caution in this area.")
    else:
        st.success("LOW RISK: This area is relatively safe.")

def show_prediction_page():
    """Display the safety prediction page"""
    data = load_data()
    model = load_model()
    
    st.title("Safety Prediction")
    st.markdown("---")
    
    tab1, tab2 = st.tabs(["Select District", "Manual Input"])
    
    with tab1:
        show_district_analysis(data, model)
    
    with tab2:
        show_manual_input(model)

def show_district_analysis(data, model):
    """Show district-based safety analysis"""
    st.subheader("Select a District to Analyze")
    
    col1, col2 = st.columns(2)
    
    with col1:
        selected_state = st.selectbox("Select State", sorted(data['State'].unique()))
    
    with col2:
        districts = sorted(data[data['State'] == selected_state]['District'].unique())
        selected_district = st.selectbox("Select District", districts)
    
    if st.button("Analyze Safety", type="primary"):
        filtered = data[(data['State'] == selected_state) & 
                      (data['District'] == selected_district)]
        
        if not filtered.empty:
            # Calculate metrics
            harassment = filtered['Harassment_Cases'].sum()
            domestic = filtered['Domestic_Violence_Cases'].sum()
            kidnap = filtered['Kidnapping_Cases'].sum()
            assault = filtered['Sexual_Assault_Cases'].sum()
            rape = filtered['Rape_Cases'].sum()
            
            # Predict
            prediction = predict_safety_level(harassment, domestic, kidnap, assault, rape, model)
            avg_risk = filtered['Risk_Percentage'].mean()
            total_crimes = filtered['Total_Crimes'].sum()
            
            # Display results
            st.markdown("### Analysis Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Crimes", int(total_crimes))
            with col2:
                st.metric("Risk Percentage", f"{avg_risk:.2f}%")
            with col3:
                color = get_safety_color(prediction)
                st.markdown(f"**Safety Level:** {color}")
            
            # Alert
            display_safety_alert(avg_risk, prediction)
            
            # Crime breakdown
            show_crime_breakdown(harassment, domestic, kidnap, assault, rape, selected_district, selected_state)
            
            # Yearly trend
            show_yearly_trend(filtered, selected_district)

def show_manual_input(model):
    """Show manual input for crime statistics"""
    st.subheader("Enter Crime Statistics Manually")
    
    col1, col2 = st.columns(2)
    
    with col1:
        harassment_input = st.number_input("Harassment Cases", min_value=0, value=0)
        domestic_input = st.number_input("Domestic Violence Cases", min_value=0, value=0)
        kidnap_input = st.number_input("Kidnapping Cases", min_value=0, value=0)
    
    with col2:
        assault_input = st.number_input("Sexual Assault Cases", min_value=0, value=0)
        rape_input = st.number_input("Rape Cases", min_value=0, value=0)
    
    if st.button("Predict Safety Level", type="primary"):
        prediction = predict_safety_level(harassment_input, domestic_input, kidnap_input, 
                                       assault_input, rape_input, model)
        
        total = harassment_input + domestic_input + kidnap_input + assault_input + rape_input
        
        st.markdown("### Prediction Result")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Cases", total)
        with col2:
            color = get_safety_color(prediction)
            st.markdown(f"**Predicted Safety Level:** {color}")
        
        display_safety_alert(0, prediction)

def show_crime_breakdown(harassment, domestic, kidnap, assault, rape, district, state):
    """Display crime breakdown chart"""
    st.markdown("### Crime Breakdown")
    
    crime_data = pd.DataFrame({
        'Crime Type': ['Harassment', 'Domestic Violence', 'Kidnapping', 
                      'Sexual Assault', 'Rape'],
        'Cases': [harassment, domestic, kidnap, assault, rape]
    })
    
    fig = px.bar(crime_data, x='Crime Type', y='Cases',
               title=f"Crime Statistics for {district}, {state}",
               color='Cases',
               color_continuous_scale='Reds')
    st.plotly_chart(fig, use_container_width=True)

def show_yearly_trend(filtered, district):
    """Display yearly crime trend"""
    st.markdown("### Yearly Trend")
    
    yearly = filtered.groupby('Year').agg({
        'Harassment_Cases': 'sum',
        'Domestic_Violence_Cases': 'sum',
        'Kidnapping_Cases': 'sum',
        'Sexual_Assault_Cases': 'sum',
        'Rape_Cases': 'sum'
    }).reset_index()
    
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(x=yearly['Year'], y=yearly['Harassment_Cases'], 
                                  name='Harassment', mode='lines+markers'))
    fig_trend.add_trace(go.Scatter(x=yearly['Year'], y=yearly['Domestic_Violence_Cases'], 
                                  name='Domestic Violence', mode='lines+markers'))
    fig_trend.add_trace(go.Scatter(x=yearly['Year'], y=yearly['Kidnapping_Cases'], 
                                  name='Kidnapping', mode='lines+markers'))
    fig_trend.add_trace(go.Scatter(x=yearly['Year'], y=yearly['Sexual_Assault_Cases'], 
                                  name='Sexual Assault', mode='lines+markers'))
    fig_trend.add_trace(go.Scatter(x=yearly['Year'], y=yearly['Rape_Cases'], 
                                  name='Rape', mode='lines+markers'))
    
    fig_trend.update_layout(title=f"Crime Trends Over Years - {district}",
                           xaxis_title="Year", yaxis_title="Number of Cases")
    st.plotly_chart(fig_trend, use_container_width=True)