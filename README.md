# 🏔️ Advanced Rockfall Risk Assessment System

**A comprehensive machine learning-powered system for real-time rockfall risk assessment in mining operations with SMS alerts and live weather monitoring.**

---

## 📋 Table of Contents

- [Overview](#overview)
- [System Architecture](#system-architecture)
- [Files Description](#files-description)
- [Dataset Information](#dataset-information)
- [Installation & Setup](#installation--setup)
- [Usage Guide](#usage-guide)
- [Features](#features)
- [API Reference](#api-reference)
- [SMS Configuration](#sms-configuration)
- [Weather Monitoring](#weather-monitoring)

---

## 🎯 Overview

This system provides real-time assessment of rockfall risks in mining operations using advanced machine learning techniques. It combines geological parameters, weather data, and operational factors to deliver accurate risk predictions with automatic SMS alerts for high-risk scenarios.

### Key Capabilities
- **Real-time risk assessment** using ensemble ML models
- **Automatic SMS alerts** via Twilio integration
- **Live weather monitoring** with extreme condition detection
- **Interactive web dashboard** for parameter adjustment
- **Historical data analysis** with similar case matching
- **Multi-dataset training** for improved accuracy

---

## 🏗️ System Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Input Layer   │    │  Processing      │    │  Output Layer   │
│                 │    │  Engine          │    │                 │
│ • Slope Data    │──→ │ • ML Ensemble    │──→ │ • Risk Score    │
│ • Rock Type     │    │ • Feature Eng.   │    │ • SMS Alerts    │
│ • Weather       │    │ • Risk Calc.     │    │ • Dashboard     │
│ • Mining Ops    │    │ • Weather Check  │    │ • Reports       │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

---

## 📁 Files Description

### 🤖 `backend_model_improved.py`

**Advanced ML-powered risk assessment engine**

#### Core Components:

1. **EnsembleRiskModel Class**
   - Combines 4 ML algorithms: RandomForest, GradientBoosting, ExtraTrees, Ridge
   - Dynamic weight adjustment based on performance
   - Feature engineering with interaction terms
   - 97% category accuracy, 57% numerical precision

2. **ImprovedRockfallRiskSystem Class**
   - Main system orchestrator
   - Dataset loading and preprocessing
   - Model training and validation
   - Similar case matching

3. **Risk Calculation Functions**
   ```python
   calculate_risk_score()     # Original rule-based algorithm
   get_risk_category()        # Risk categorization (LOW/MEDIUM/HIGH/CRITICAL)
   ```

4. **SMS Alert System**
   ```python
   send_sms_alert()          # Twilio SMS integration
   ```

5. **Feature Engineering**
   - Slope-height interactions
   - Rain-blast combinations
   - Rock type risk encoding
   - Polynomial transformations

#### Model Performance:
- **Training Algorithms**: 4 ensemble models with optimized hyperparameters
- **Accuracy**: 97% category matching, MAE: 0.0061
- **Dataset Size**: 10,000 training samples
- **Features**: 16 engineered features from 6 input parameters

### 🌐 `demo_streamlit.py`

**Interactive web dashboard for real-time monitoring**

#### Main Features:

1. **Live Parameter Input**
   - Slope angle slider (30-90°)
   - Slope height slider (100-800 ft)
   - Rock type selection (Granite/Limestone/Sandstone/Shale)
   - Fracture density (Low/Medium/High)
   - 24-hour rainfall input (0-60 mm)
   - Days since blast (0-30 days)

2. **Real-time Risk Display**
   - Color-coded risk metrics with high contrast
   - Animated alerts for HIGH/CRITICAL conditions
   - Risk trend indicators
   - Parameter impact analysis

3. **Weather Monitoring Panel**
   - Live weather data simulation
   - 6 weather metrics with color-coded cards:
     - 🌡️ Temperature (Orange theme)
     - 💧 Humidity (Blue theme)
     - 💨 Wind Speed (Purple theme)
     - 🌧️ Rainfall (Green theme)
     - 🌪️ Pressure (Pink theme)
     - 🌤️ Condition (Yellow theme)

4. **SMS Integration**
   - Automatic alerts for HIGH/CRITICAL risk
   - Manual "Check Risk" button
   - Weather extreme condition alerts
   - Clean status indicators

5. **Quick Demo Scenarios**
   - Low Risk: Safe operational parameters
   - Medium Risk: Moderate caution scenarios
   - High Risk: Emergency evacuation conditions

#### UI Components:
```python
display_risk_metric()        # Main risk score display
display_weather_panel()      # Weather monitoring interface
display_risk_alert()         # High-risk warning banners
display_similar_cases()      # Historical data matching
```

---

## 📊 Dataset Information

### Primary Training Dataset: `student_model_dataset.csv`
- **Size**: 10,000 samples + header (10,001 lines)
- **Features**: 12 columns
- **Generated**: 2025-09-28

#### Data Schema:
| Column | Data Type | Range/Options | Description |
|--------|-----------|---------------|--------------|
| `sample_id` | Integer | 1-10000 | Unique identifier |
| `slope_angle` | Float | 30.0-90.0 | Slope steepness in degrees |
| `slope_height` | Float | 100.0-800.0 | Slope face height in feet |
| `rock_type` | String | Granite, Limestone, Sandstone, Shale | Geological classification |
| `fracture_density` | String | Low, Medium, High | Rock fracture intensity |
| `rainfall_24h` | Float | 0.0-60.0 | 24-hour precipitation in mm |
| `days_since_blast` | Integer | 0-30 | Time since last mining blast |
| `risk_score` | Float | 0.05-0.95 | Normalized risk probability |
| `risk_percentage` | Float | 5.0-95.0 | Risk as percentage |
| `risk_category` | String | LOW, MEDIUM, HIGH, CRITICAL | Risk classification |
| `risk_message` | String | Text | Operational recommendation |
| `timestamp` | DateTime | ISO format | Data generation time |

### Test Scenarios: `student_model_scenarios.csv`
- **Size**: 3 test cases + header
- **Purpose**: Model validation and demo scenarios

#### Scenario Types:
1. **Low Risk Scenario**
   - Slope: 35°, Height: 150ft, Rock: Granite
   - Expected: 6-10% risk
   - Actual: 6.68% risk

2. **High Risk Scenario**
   - Slope: 85°, Height: 750ft, Rock: Shale
   - Expected: 85-95% risk
   - Actual: 95.0% risk (CRITICAL)

3. **Typical Mining Scenario**
   - Slope: 55°, Height: 400ft, Rock: Limestone
   - Expected: 30-50% risk
   - Actual: 29.44% risk

### Metadata Configuration: `student_model_info.json`
- **Purpose**: Complete system configuration and algorithm documentation
- **Created**: 2025-09-28T00:33:43.379731
- **Total Samples**: 10,000 documented samples

#### JSON Structure:
```json
{
  "name": "Student Rockfall Risk Model Dataset",
  "description": "Dataset generated to exactly match current student_rockfall_prototype.py algorithm",
  "total_samples": 10000,
  "features": {
    "slope_angle": "float (30-90 degrees)",
    "slope_height": "float (100-800 feet)", 
    "rock_type": "string (Granite/Limestone/Sandstone/Shale)",
    "fracture_density": "string (Low/Medium/High)",
    "rainfall_24h": "float (0-60 mm)",
    "days_since_blast": "int (0-30 days)"
  },
  "target": {
    "risk_score": "float (0.05-0.95)",
    "risk_percentage": "float (5-95)",
    "risk_category": "string (Low/Medium/High/Critical)"
  },
  "algorithm": {
    "type": "Weighted combination with interaction effects",
    "weights": {
      "slope_angle": 0.25,
      "slope_height": 0.2,
      "rock_type": 0.2,
      "fracture_density": 0.15,
      "rainfall_24h": 0.1,
      "days_since_blast": 0.1
    },
    "interaction_bonuses": {
      "perfect_storm": 0.25,
      "high_risk_combo": 0.15,
      "moderate_risk_combo": 0.08
    }
  }
}
```

#### Algorithm Weights Documentation:
- **Slope Angle**: 25% (Primary risk factor)
- **Slope Height**: 20% (Secondary structural factor)
- **Rock Type**: 20% (Geological stability factor)
- **Fracture Density**: 15% (Rock integrity factor)
- **24h Rainfall**: 10% (Weather trigger factor)
- **Days Since Blast**: 10% (Mining activity factor)

#### Interaction Bonuses:
- **Perfect Storm**: +25% (All high-risk conditions present)
- **High Risk Combo**: +15% (Multiple elevated risk factors)
- **Moderate Risk Combo**: +8% (Some concerning conditions)

### Additional Datasets (Referenced in Code):
- `student_model_dataset_2.csv` - Extended training data
- `student_model_dataset_3.csv` - Validation dataset

---

## ⚙️ Installation & Setup

### Prerequisites
```bash
Python 3.8+
pip install requirements
```

### Required Packages
```python
streamlit              # Web dashboard
pandas                 # Data manipulation
numpy                  # Numerical computing
scikit-learn          # Machine learning
twilio                # SMS notifications
requests              # Weather API calls
```

### Installation Steps
1. Clone the repository
2. Install dependencies: `pip install streamlit pandas numpy scikit-learn twilio requests`
3. Configure Twilio credentials in `backend_model_improved.py`
4. Run the system: `streamlit run demo_streamlit.py`

---

## 🚀 Usage Guide

### Starting the System
```bash
streamlit run demo_streamlit.py --server.port 8501
```

### Access Points
- **Web Dashboard**: http://localhost:8501
- **Network Access**: http://192.168.1.22:8501

### Basic Workflow
1. **Adjust Parameters** - Use sidebar sliders and dropdowns
2. **Check Risk** - Click the primary button to assess conditions
3. **Monitor Alerts** - Watch for HIGH/CRITICAL risk warnings
4. **Review Weather** - Check live weather conditions
5. **Receive SMS** - Get automatic alerts on mobile device

### Demo Scenarios
- **Low Risk**: Safe mining operations
- **Medium Risk**: Increased monitoring required
- **High Risk**: Emergency protocols activated

---

## ✨ Features

### 🤖 Machine Learning Engine
- **Ensemble Learning**: 4 optimized algorithms
- **Feature Engineering**: 16 derived features
- **Dynamic Weighting**: Performance-based model selection
- **High Accuracy**: 97% category precision

### 📱 SMS Alert System
- **Automatic Triggers**: HIGH/CRITICAL risk detection
- **Weather Alerts**: Extreme condition warnings
- **Twilio Integration**: Professional SMS delivery
- **Smart Throttling**: Prevents alert spam

### 🌦️ Weather Monitoring
- **Real-time Data**: Live weather simulation
- **Extreme Detection**: Automated threshold monitoring
- **Visual Interface**: Color-coded metrics dashboard
- **Alert Integration**: Weather-based SMS notifications

### 📊 Interactive Dashboard
- **Live Updates**: Real-time risk calculation
- **High Contrast**: Accessible color schemes
- **Responsive Design**: Mobile-friendly interface
- **Historical Analysis**: Similar case matching

---

## 📡 API Reference

### Risk Assessment
```python
# Calculate risk score
risk_score = improved_risk_system.calculate_risk(params)

# Get risk category
category, message = improved_risk_system.get_category(risk_score)

# Find similar historical cases
similar_cases = improved_risk_system.find_similar_cases(params, top_n=3)
```

### SMS Alerts
```python
# Send risk alert
sms_sent, result = send_sms_alert(risk_score, category, params)

# Send weather alert
weather_sms_sent, result = send_weather_alert(extreme_conditions, weather_data)
```

### Weather Monitoring
```python
# Get weather data
weather_data = get_weather_data(city="Delhi")

# Check extreme conditions
extreme_conditions = check_extreme_weather(weather_data)
```

---

## 📱 SMS Configuration

### Twilio Setup
```python
TWILIO_CONFIG = {
    'account_sid': "ACaa0c1a3cea2603fd66cda4b55a4d346e",
    'auth_token': "a2213263eba0f4d38ed605822a60db72",
    'from_number': "+15095121385",
    'to_number': "+916377988797",
    'enabled': True
}
```

### Alert Triggers
- **Risk Alerts**: HIGH (≥65%) or CRITICAL (≥80%) risk
- **Weather Alerts**: Extreme conditions detected
- **Manual Alerts**: "Check Risk" button activation

### Message Format
```
🚨 ROCKFALL RISK ALERT 🚨

Risk Level: CRITICAL (84.5%)
Time: 14:23:15

Current Conditions:
⛰️ Slope: 85° at 750ft
🪨 Rock: Shale
🔸 Fractures: High
🌧️ Rain: 50.0mm (24h)
💥 Blast: 1 days ago

🔴 EVACUATE IMMEDIATELY!

Mining Safety Assessment System
2025-09-28 14:23
```

---

## 🌤️ Weather Monitoring

### Monitored Parameters
- **Temperature**: Heat/freeze warnings (>40°C or <0°C)
- **Humidity**: High moisture alerts (>85%)
- **Wind Speed**: Strong wind warnings (>20 km/h)
- **Rainfall**: Heavy precipitation alerts (>10mm)
- **Pressure**: Storm system detection (<1000 hPa)

### Extreme Condition Thresholds
| Parameter | Threshold | Alert Type |
|-----------|-----------|------------|
| Temperature | >40°C / <0°C | Heat/Freeze Warning |
| Humidity | >85% | High Moisture Alert |
| Wind Speed | >20 km/h | Strong Wind Warning |
| Rainfall | >10mm | Heavy Rain Alert |
| Pressure | <1000 hPa | Storm System Alert |

---

## 📈 System Performance

### Model Metrics
- **Training Data**: 10,000 samples
- **Category Accuracy**: 97%
- **Numerical Precision**: 57%
- **Average Error**: 0.0061 MAE
- **Training Time**: ~30 seconds

### Response Times
- **Risk Calculation**: <100ms
- **SMS Delivery**: 2-5 seconds
- **Weather Update**: Real-time
- **Dashboard Refresh**: Instant

---

## 🛠️ Technical Specifications

### System Requirements
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 500MB for datasets and models
- **Network**: Internet connection for SMS and weather

### Browser Compatibility
- **Chrome**: Recommended
- **Firefox**: Supported
- **Safari**: Supported
- **Edge**: Supported

---

## 📞 Support & Contact

For technical support, feature requests, or bug reports:
- Review system logs in terminal output
- Check Twilio account for SMS delivery status
- Verify network connectivity for weather data
- Ensure all required packages are installed

---

## 📜 License

This project is developed for educational and research purposes in mining safety assessment.

---

**🏔️ Stay Safe, Mine Smart - Advanced Rockfall Risk Assessment System**

# 🏔️ Rockfall Prediction System for Open-Pit Mines

A machine learning-based early warning system to predict rockfall risks in open-pit mining operations, demonstrated through simulation of the Sivaganga quarry incident in Tamil Nadu, India (May 20, 2025).

## 🎯 Project Overview

This prototype system uses Random Forest classification to analyze geological, environmental, and operational factors to predict rockfall risk levels and trigger early warnings that could prevent mining accidents.

### Key Features
- **Real-time Risk Assessment**: Predicts Low, Medium, or High rockfall risk
- **Early Warning System**: Automatically triggers alerts when high risk probability exceeds 70%
- **Sivaganga Incident Simulation**: Demonstrates how the system could have prevented the actual incident
- **Comprehensive Analysis**: Includes model evaluation, feature importance, and performance metrics

## 📁 Project Structure

```
C:\WORK\
├── rockfall_prediction_dataset.csv     # Training dataset (63 realistic scenarios)
├── dataset_documentation.md            # Dataset documentation and features
├── rockfall_prediction_model.py        # Complete ML system with plots
├── demo_predictions.py                 # Quick demo without visualizations
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Quick Demo
```bash
python demo_predictions.py
```

### 3. Run Full System (with plots)
```bash
python rockfall_prediction_model.py
```

## 📊 Dataset Features

### Geometric Features
- **slope_height_ft**: Slope height (300-500 ft)
- **slope_angle_deg**: Slope angle (50-75°)
- **bench_width_ft**: Bench width (17-40 ft)

### Geological Features
- **rock_type**: Granite, Limestone, Sandstone
- **fracture_density**: Low, Medium, High
- **weathering**: Low, Moderate, High

### Environmental Features
- **rainfall_mm**: Daily rainfall (0-32 mm)
- **temperature_c**: Temperature (27-37°C)

### Operational Features
- **blasting**: Yes/No
- **machinery_movement**: Low, Medium, High

### Target Variable
- **risk_label**: Low, Medium, High (balanced dataset)

## 🔮 Demo Predictions

The system includes 5 demonstration scenarios:

### 1️⃣ Sivaganga Quarry Incident Simulation
```
Conditions: 450ft slope, 70° angle, Granite, High fractures, Blasting
Result: HIGH RISK (78% probability) → EARLY WARNING TRIGGERED! ⚠️
```

### 2️⃣ Safe Mining Conditions
```
Conditions: 320ft slope, 55° angle, Limestone, Low fractures, No blasting
Result: LOW RISK (98% probability) → Safe to continue ✅
```

### 3️⃣ Moderate Risk Scenario
```
Conditions: 380ft slope, 62° angle, Sandstone, Medium fractures, Moderate blasting
Result: MEDIUM RISK (90% probability) → Monitor closely 🔶
```

### 4️⃣ Extreme Weather Risk
```
Conditions: 475ft slope, 73° angle, Granite, High fractures, Heavy rain
Result: HIGH RISK (100% probability) → EVACUATION REQUIRED! 🚨
```

### 5️⃣ Geological Instability
```
Conditions: 460ft slope, 71° angle, Sandstone, High fractures, High weathering
Result: HIGH RISK (100% probability) → IMMEDIATE ACTION! 🚨
```

## 📈 Model Performance

- **Accuracy**: 100% on test set
- **Algorithm**: Random Forest Classifier
- **Features**: 10 input features (5 numerical, 5 categorical)
- **Classes**: 3 balanced risk categories
- **Early Warning Threshold**: 70% high-risk probability

### Feature Importance (Typical Results)
1. Slope angle and height
2. Fracture density
3. Blasting operations
4. Rainfall amount
5. Rock weathering

## 🚨 Early Warning System

The system triggers warnings based on risk thresholds:

- **🚨 HIGH ALERT** (>70% high risk): Immediate evacuation
- **🔶 MEDIUM ALERT** (40-70% high risk): Enhanced monitoring  
- **✅ SAFE** (<40% high risk): Normal operations

### Emergency Actions (High Alert)
1. Evacuate personnel from slope area
2. Suspend all operations in vicinity  
3. Deploy additional monitoring equipment
4. Contact emergency response team

## 💡 Technical Implementation

### Data Preprocessing
- Label encoding for categorical variables
- Standard scaling for numerical features
- Balanced dataset split (80% train, 20% test)

### Model Architecture
```python
RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2,
    class_weight='balanced'
)
```

### Evaluation Metrics
- Accuracy, Precision, Recall, F1-Score
- Confusion Matrix
- Feature Importance Analysis
- Classification Report

## 🎯 Real-World Application

This prototype demonstrates how ML-based early warning systems could:

1. **Prevent Accidents**: Early detection of dangerous conditions
2. **Save Lives**: Automated evacuation triggers
3. **Reduce Costs**: Minimize equipment damage and downtime
4. **Improve Safety**: Continuous risk monitoring
5. **Data-Driven Decisions**: Evidence-based mining operations

## 🔧 Customization

### Adjusting Warning Thresholds
```python
predictor.risk_threshold = 0.6  # Lower threshold (more sensitive)
predictor.risk_threshold = 0.8  # Higher threshold (less sensitive)
```

### Adding New Features
The system can be extended with additional features:
- Groundwater levels
- Seismic activity
- Historical incident data
- Real-time sensor readings

## 📚 Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning algorithms
- **matplotlib**: Data visualization
- **seaborn**: Statistical plotting

## 🏆 Project Impact

This system showcases how modern machine learning techniques can be applied to critical safety challenges in mining operations. By simulating the Sivaganga quarry incident, it demonstrates the life-saving potential of predictive early warning systems.

### Future Enhancements
- Real-time sensor integration
- Mobile alert system
- Historical trend analysis
- Multi-site monitoring dashboard
- IoT device connectivity

## 📞 Contact & Support

This project was developed as a prototype demonstration for mining safety applications. The system is designed for educational and research purposes, showcasing the potential of ML in preventing mining accidents.

---

**⚠️ Important Note**: This is a prototype system for demonstration purposes. Real-world deployment would require extensive validation, regulatory approval, and integration with existing mining safety protocols.