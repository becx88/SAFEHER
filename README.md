# 🛡️ SafeHer - Women Safety Analysis System

An AI-powered Streamlit application that predicts and visualizes women's safety across different regions in India using machine learning.

## 🌟 Features

- **📊 Data Visualization**: Interactive maps showing safety risk levels across India
- **🤖 Model Info**: Detailed information about the Random Forest prediction model
- **🔮 Safety Prediction**: Real-time safety assessment for any district
- **📈 Historical Analysis**: Crime trend analysis over years
- **🗺️ Interactive Maps**: Visualize safety levels geographically

## 📁 Project Structure

```
safeher/
├── main.py                 # Main Streamlit application
├── crime_data.csv          # Historical crime dataset
├── safeher_model.pkl       # Trained Random Forest model
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## 🚀 Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Run the Streamlit app:
```bash
streamlit run main.py
```

The application will open in your default browser at `http://localhost:8501`

## 📱 Application Pages

### 🏠 Home
- Overview of the system
- Quick statistics
- Risk level distribution

### 📊 Data Visualization
- Interactive safety risk map of India
- State-wise crime analysis
- Crime type breakdown
- Geographic visualization

### 🤖 Model Info
- Model architecture details
- Training data information
- Performance insights
- How the prediction works

### 🔮 Safety Prediction
- **Select District**: Choose a state and district to analyze
- **Manual Input**: Enter crime statistics manually for prediction
- View detailed crime breakdown and yearly trends

## 🎯 How It Works

1. **Data Collection**: Historical crime data from 2020-2024
2. **Feature Engineering**: 5 crime types analyzed (Harassment, Domestic Violence, Kidnapping, Sexual Assault, Rape)
3. **ML Model**: Random Forest Classifier predicts risk levels
4. **Visualization**: Interactive maps and charts display results

## 📊 Risk Levels

- 🟢 **Low Risk**: Risk percentage < 40%
- 🟠 **Medium Risk**: Risk percentage 40-70%
- 🔴 **High Risk**: Risk percentage > 70%

## 🛠️ Technologies Used

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation
- **Scikit-learn**: Machine learning model
- **Plotly**: Interactive visualizations
- **Joblib**: Model serialization

## 📝 Dataset

The dataset includes crime statistics from multiple Indian states and districts covering:
- Harassment Cases
- Domestic Violence Cases
- Kidnapping Cases
- Sexual Assault Cases
- Rape Cases
- Risk Percentage
- Risk Level Classification

## 🔒 Safety & Privacy

This application is designed for educational and analytical purposes to help understand and improve women's safety across regions.

## 📄 License

This project is for educational purposes.

---

**SafeHer v1.0** - Making India safer for women through data-driven insights
