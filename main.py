import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="SafeHer - Women Safety Predictor",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data and model
@st.cache_data
def load_data():
    return pd.read_csv("crime_data.csv")

@st.cache_resource
def load_model():
    return joblib.load("safeher_model.pkl")

data = load_data()
model = load_model()

# Sidebar navigation
st.sidebar.title("🛡️ SafeHer Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "📊 Data Visualization", "🤖 Model Info", "🔮 Safety Prediction"]
)

# Home Page
if page == "🏠 Home":
    st.title("🛡️ SafeHer - Women Safety Analysis System")
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Districts", data['District'].nunique())
    with col2:
        st.metric("Total States", data['State'].nunique())
    with col3:
        high_risk = len(data[data['Risk_Level'] == 'High'])
        st.metric("High Risk Areas", high_risk)
    
    st.markdown("### About SafeHer")
    st.info("""
    SafeHer is an AI-powered system designed to predict and visualize women's safety across different regions in India.
    
    **Features:**
    - 📊 Interactive data visualization with maps
    - 🤖 Machine learning model for safety prediction
    - 🔮 Real-time safety assessment for any district
    - 📈 Historical crime trend analysis
    """)
    
    st.markdown("### Quick Stats")
    risk_counts = data.groupby('Risk_Level').size().reset_index(name='Count')
    fig = px.pie(risk_counts, values='Count', names='Risk_Level', 
                 title='Risk Level Distribution',
                 color='Risk_Level',
                 color_discrete_map={'Low':'green', 'Medium':'orange', 'High':'red'})
    st.plotly_chart(fig, use_container_width=True)

# Data Visualization Page
elif page == "📊 Data Visualization":
    st.title("📊 Data Visualization & Maps")
    st.markdown("---")
    
    # District coordinates
    district_coords = {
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
    st.subheader("🗺️ Safety Risk Map of India")
    
    fig_map = px.scatter_mapbox(
        avg_risk,
        lat='Latitude',
        lon='Longitude',
        size='Risk_Percentage',
        color='Risk_Level',
        hover_name='District',
        hover_data={'State': True, 'Risk_Percentage': ':.2f', 'Total_Crimes': True,
                    'Latitude': False, 'Longitude': False},
        color_discrete_map={'Low': 'green', 'Medium': 'orange', 'High': 'red'},
        zoom=4,
        height=600,
        title="Women Safety Risk Levels Across India"
    )
    
    fig_map.update_layout(mapbox_style="open-street-map")
    st.plotly_chart(fig_map, use_container_width=True)
    
    # State-wise analysis
    st.subheader("📈 State-wise Crime Analysis")
    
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
    
    # Crime type breakdown
    st.subheader("🔍 Crime Type Analysis")
    
    crime_types = ['Harassment_Cases', 'Domestic_Violence_Cases', 
                   'Kidnapping_Cases', 'Sexual_Assault_Cases', 'Rape_Cases']
    crime_totals = data[crime_types].sum()
    
    fig_crimes = px.bar(x=crime_totals.index, y=crime_totals.values,
                       title="Total Cases by Crime Type",
                       labels={'x': 'Crime Type', 'y': 'Total Cases'},
                       color=crime_totals.values,
                       color_continuous_scale='Reds')
    st.plotly_chart(fig_crimes, use_container_width=True)

# Model Info Page
elif page == "🤖 Model Info":
    st.title("🤖 Model Information")
    st.markdown("---")
    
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
    
    st.subheader("📊 Model Performance Insights")
    
    # Risk level distribution
    risk_dist = data['Risk_Level'].value_counts()
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_dist = px.pie(values=risk_dist.values, names=risk_dist.index,
                         title="Training Data Distribution",
                         color=risk_dist.index,
                         color_discrete_map={'Low':'green', 'Medium':'orange', 'High':'red'})
        st.plotly_chart(fig_dist, use_container_width=True)
    
    with col2:
        st.metric("Total Training Samples", len(data))
        st.metric("Features Used", 5)
        st.metric("Model Algorithm", "Random Forest")
    
    st.subheader("🎯 How It Works")
    st.markdown("""
    1. **Data Collection:** Historical crime data is collected from various districts
    2. **Feature Engineering:** Crime statistics are processed and weighted
    3. **Model Training:** Random Forest algorithm learns patterns from historical data
    4. **Prediction:** Model predicts risk level based on input crime statistics
    5. **Visualization:** Results are displayed on interactive maps and charts
    """)

# Prediction Page
elif page == "🔮 Safety Prediction":
    st.title("🔮 Safety Prediction")
    st.markdown("---")
    
    tab1, tab2 = st.tabs(["📍 Select District", "✍️ Manual Input"])
    
    with tab1:
        st.subheader("Select a District to Analyze")
        
        col1, col2 = st.columns(2)
        
        with col1:
            selected_state = st.selectbox("Select State", sorted(data['State'].unique()))
        
        with col2:
            districts = sorted(data[data['State'] == selected_state]['District'].unique())
            selected_district = st.selectbox("Select District", districts)
        
        if st.button("🔍 Analyze Safety", type="primary"):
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
                prediction = model.predict([[harassment, domestic, kidnap, assault, rape]])[0]
                avg_risk = filtered['Risk_Percentage'].mean()
                total_crimes = filtered['Total_Crimes'].sum()
                
                # Display results
                st.markdown("### 📊 Analysis Results")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Crimes", int(total_crimes))
                with col2:
                    st.metric("Risk Percentage", f"{avg_risk:.2f}%")
                with col3:
                    color = "🟢" if prediction == "Low" else "🟠" if prediction == "Medium" else "🔴"
                    st.metric("Safety Level", f"{color} {prediction}")
                
                # Alert
                if avg_risk > 70:
                    st.error("⚠️ HIGH RISK ALERT: This area requires increased patrolling and safety measures!")
                elif avg_risk > 40:
                    st.warning("⚠️ MEDIUM RISK: Exercise caution in this area.")
                else:
                    st.success("✅ LOW RISK: This area is relatively safe.")
                
                # Crime breakdown
                st.markdown("### 🔍 Crime Breakdown")
                
                crime_data = pd.DataFrame({
                    'Crime Type': ['Harassment', 'Domestic Violence', 'Kidnapping', 
                                  'Sexual Assault', 'Rape'],
                    'Cases': [harassment, domestic, kidnap, assault, rape]
                })
                
                fig = px.bar(crime_data, x='Crime Type', y='Cases',
                           title=f"Crime Statistics for {selected_district}, {selected_state}",
                           color='Cases',
                           color_continuous_scale='Reds')
                st.plotly_chart(fig, use_container_width=True)
                
                # Yearly trend
                st.markdown("### 📈 Yearly Trend")
                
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
                
                fig_trend.update_layout(title=f"Crime Trends Over Years - {selected_district}",
                                       xaxis_title="Year", yaxis_title="Number of Cases")
                st.plotly_chart(fig_trend, use_container_width=True)
    
    with tab2:
        st.subheader("Enter Crime Statistics Manually")
        
        col1, col2 = st.columns(2)
        
        with col1:
            harassment_input = st.number_input("Harassment Cases", min_value=0, value=0)
            domestic_input = st.number_input("Domestic Violence Cases", min_value=0, value=0)
            kidnap_input = st.number_input("Kidnapping Cases", min_value=0, value=0)
        
        with col2:
            assault_input = st.number_input("Sexual Assault Cases", min_value=0, value=0)
            rape_input = st.number_input("Rape Cases", min_value=0, value=0)
        
        if st.button("🔮 Predict Safety Level", type="primary"):
            prediction = model.predict([[harassment_input, domestic_input, kidnap_input, 
                                       assault_input, rape_input]])[0]
            
            total = harassment_input + domestic_input + kidnap_input + assault_input + rape_input
            
            st.markdown("### 🎯 Prediction Result")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Cases", total)
            with col2:
                color = "🟢" if prediction == "Low" else "🟠" if prediction == "Medium" else "🔴"
                st.metric("Predicted Safety Level", f"{color} {prediction}")
            
            if prediction == "High":
                st.error("⚠️ HIGH RISK: This area requires immediate attention and safety measures!")
            elif prediction == "Medium":
                st.warning("⚠️ MEDIUM RISK: Exercise caution and implement preventive measures.")
            else:
                st.success("✅ LOW RISK: This area shows relatively safe conditions.")

# Footer
st.sidebar.markdown("---")
st.sidebar.info("SafeHer v1.0 - Women Safety Analysis System")
