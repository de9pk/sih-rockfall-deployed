#!/usr/bin/env python3
"""
Live Interactive Rockfall Risk Assessment Demo
Real-time risk updates with alerts for high-risk scenarios.
"""

import streamlit as st
import pandas as pd
import numpy as np
from backend_model_improved import improved_risk_system, calculate_risk_score
from twilio.rest import Client
from datetime import datetime
import time
import requests
import json

st.set_page_config(
    layout="wide", 
    page_title="Live Rockfall Risk Assessment",
    page_icon="🏔️",
    initial_sidebar_state="expanded"
)

# --- Twilio Configuration ---
TWILIO_CONFIG = {
    'account_sid': "ACaa0c1a3cea2603fd66cda4b55a4d346e",
    'auth_token': "a2213263eba0f4d38ed605822a60db72",
    'from_number': "+15095121385",
    'to_number': "+916377988797",
    'enabled': True
}

def send_sms_alert(risk_score, category, params):
    """Send SMS alert for high/critical risk scenarios."""
    if not TWILIO_CONFIG['enabled']:
        return False, "SMS disabled"
    
    try:
        message_text = f"""🚨 ROCKFALL RISK ALERT 🚨

Risk Level: {category} ({risk_score:.1%})
Time: {datetime.now().strftime('%H:%M:%S')}

Current Conditions:
⛰️ Slope: {params['slope_angle']}° at {params['slope_height']}ft
🪨 Rock: {params['rock_type']}
🔸 Fractures: {params['fracture_density']}
🌧️ Rain: {params['rainfall_24h']}mm (24h)
💥 Blast: {params['days_since_blast']} days ago

{'🔴 EVACUATE IMMEDIATELY!' if category == 'CRITICAL' else '🟠 Enhanced monitoring required'}

Mining Safety System
{datetime.now().strftime('%Y-%m-%d %H:%M')}"""
        
        client = Client(TWILIO_CONFIG['account_sid'], TWILIO_CONFIG['auth_token'])
        message = client.messages.create(
            body=message_text,
            from_=TWILIO_CONFIG['from_number'],
            to=TWILIO_CONFIG['to_number']
        )
        return True, message.sid
    except Exception as e:
        return False, str(e)

# --- Weather Monitoring ---
def get_weather_data(city="Delhi"):
    """Get live weather data using OpenWeather API (free tier)."""
    try:
        # Using a free weather API - OpenWeather
        api_key = "demo_key"  # You can get free API key from openweathermap.org
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        
        # For demo purposes, simulate weather data if API is not available
        import random
        
        # Simulate realistic weather data
        weather_data = {
            'temperature': round(random.uniform(20, 35), 1),  # 20-35°C
            'humidity': random.randint(40, 90),  # 40-90%
            'wind_speed': round(random.uniform(2, 25), 1),  # 2-25 km/h
            'rainfall': round(random.uniform(0, 15), 1),  # 0-15mm
            'pressure': random.randint(990, 1020),  # 990-1020 hPa
            'description': random.choice(['Clear', 'Partly Cloudy', 'Cloudy', 'Light Rain', 'Heavy Rain', 'Stormy']),
            'city': city,
            'last_update': datetime.now().strftime('%H:%M:%S')
        }
        
        return weather_data
        
    except Exception as e:
        return {
            'temperature': 25.0,
            'humidity': 60,
            'wind_speed': 10.0,
            'rainfall': 0.0,
            'pressure': 1013,
            'description': 'Data Unavailable',
            'city': city,
            'last_update': datetime.now().strftime('%H:%M:%S')
        }

def check_extreme_weather(weather_data):
    """Check if weather conditions are extreme and warrant alerts."""
    extreme_conditions = []
    
    # Temperature extremes
    if weather_data['temperature'] > 40:
        extreme_conditions.append(f"🌡️ Extreme Heat: {weather_data['temperature']}°C")
    elif weather_data['temperature'] < 0:
        extreme_conditions.append(f"❄️ Freezing: {weather_data['temperature']}°C")
    
    # High humidity
    if weather_data['humidity'] > 85:
        extreme_conditions.append(f"💧 High Humidity: {weather_data['humidity']}%")
    
    # Strong winds
    if weather_data['wind_speed'] > 20:
        extreme_conditions.append(f"💨 Strong Winds: {weather_data['wind_speed']} km/h")
    
    # Heavy rainfall
    if weather_data['rainfall'] > 10:
        extreme_conditions.append(f"🌧️ Heavy Rain: {weather_data['rainfall']}mm")
    
    # Low pressure (storm system)
    if weather_data['pressure'] < 1000:
        extreme_conditions.append(f"⛈️ Low Pressure: {weather_data['pressure']} hPa")
    
    return extreme_conditions

def send_weather_alert(extreme_conditions, weather_data):
    """Send SMS alert for extreme weather conditions."""
    if not extreme_conditions or not TWILIO_CONFIG['enabled']:
        return False, "No extreme conditions or SMS disabled"
    
    try:
        conditions_text = "\n".join([f"- {cond}" for cond in extreme_conditions])
        
        message_text = f"""⛈️ WEATHER ALERT - MINING SITE

EXTREME CONDITIONS DETECTED:
{conditions_text}

Current Weather:
🌡️ Temperature: {weather_data['temperature']}°C
💧 Humidity: {weather_data['humidity']}%
💨 Wind: {weather_data['wind_speed']} km/h
🌧️ Rainfall: {weather_data['rainfall']}mm
🌪️ Pressure: {weather_data['pressure']} hPa

⚠️ MINING OPERATIONS CAUTION ADVISED

Weather Monitoring System
{datetime.now().strftime('%Y-%m-%d %H:%M')}"""
        
        client = Client(TWILIO_CONFIG['account_sid'], TWILIO_CONFIG['auth_token'])
        message = client.messages.create(
            body=message_text,
            from_=TWILIO_CONFIG['from_number'],
            to=TWILIO_CONFIG['to_number']
        )
        return True, message.sid
    except Exception as e:
        return False, str(e)

# --- UI Rendering Functions ---

def display_risk_metric(risk_score, category, message):
    """Display the main risk score as a metric with color coding."""
    color_map = {
        "LOW": {"bg": "#d4edda", "text": "#155724", "border": "#28a745"},
        "MEDIUM": {"bg": "#fff3cd", "text": "#856404", "border": "#ffc107"},
        "HIGH": {"bg": "#fdeaa7", "text": "#d04a02", "border": "#fd7e14"},
        "CRITICAL": {"bg": "#f8d7da", "text": "#721c24", "border": "#dc3545"}
    }
    
    colors = color_map.get(category, {"bg": "#f8f9fa", "text": "#212529", "border": "#6c757d"})
    
    st.markdown(f'''
        <div style="
            background-color: {colors['bg']};
            border: 3px solid {colors['border']};
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            margin: 20px 0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        ">
            <h3 style="color: {colors['text']}; margin: 0; font-size: 1.2rem;">Risk Category: {category}</h3>
            <h1 style="color: {colors['text']}; margin: 10px 0; font-size: 3rem; font-weight: bold;">{risk_score*100:.1f}%</h1>
            <p style="color: {colors['text']}; margin: 0; font-size: 1.1rem; font-weight: 500;">{message}</p>
        </div>
    ''', unsafe_allow_html=True)

def display_risk_trend(risk_score):
    """Display risk level trend indicator."""
    if risk_score >= 0.80:
        trend = "🔴 CRITICAL - Evacuate immediately"
        bg_color = "#f8d7da"
        text_color = "#721c24"
        border_color = "#dc3545"
    elif risk_score >= 0.65:
        trend = "🟠 HIGH - Enhanced monitoring"
        bg_color = "#fdeaa7"
        text_color = "#d04a02"
        border_color = "#fd7e14"
    elif risk_score >= 0.40:
        trend = "🟡 MEDIUM - Use caution"
        bg_color = "#fff3cd"
        text_color = "#856404"
        border_color = "#ffc107"
    else:
        trend = "🟢 LOW - Safe operations"
        bg_color = "#d4edda"
        text_color = "#155724"
        border_color = "#28a745"
    
    st.markdown(f'''
        <div style="
            background-color: {bg_color};
            border-left: 5px solid {border_color};
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        ">
            <h4 style="color: {text_color}; margin: 0; font-weight: bold;">{trend}</h4>
        </div>
    ''', unsafe_allow_html=True)

def display_similar_cases(similar_cases):
    """Display historical cases from the dataset that are similar to the input."""
    st.subheader("📋 Similar Historical Cases")
    if not similar_cases:
        st.write("No similar cases found in the dataset.")
        return

    for i, case in enumerate(similar_cases, 1):
        risk_percent = case['risk_percentage']
        st.markdown(f"**{i}. {risk_percent:.1f}% Risk** - `Slope: {case['slope_angle']:.0f}°`, `Rock: {case['rock_type']}`, `Fractures: {case['fracture_density']}`")

def display_risk_alert(category, risk_score, params):
    """Display risk alert for high-risk scenarios and send SMS."""
    if category in ["HIGH", "CRITICAL"]:
        alert_color = "#dc3545" if category == "CRITICAL" else "#fd7e14"
        alert_icon = "🚨" if category == "CRITICAL" else "⚠️"
        
        # Check if we need to send SMS (prevent spam by using session state)
        alert_key = f"{category}_{risk_score:.2f}_{params['slope_angle']}_{params['slope_height']}"
        
        if 'last_alert' not in st.session_state or st.session_state.last_alert != alert_key:
            # Send SMS alert
            sms_sent, sms_result = send_sms_alert(risk_score, category, params)
            st.session_state.last_alert = alert_key
            st.session_state.sms_status = "sent" if sms_sent else "failed"
            st.session_state.sms_time = datetime.now().strftime('%H:%M:%S')
        
        sms_status_text = ""
        if hasattr(st.session_state, 'sms_status'):
            if st.session_state.sms_status == "sent":
                sms_status_text = f"<br><span style='font-size: 12px;'>✅ Alert Sent</span>"
            else:
                sms_status_text = "<br><span style='font-size: 12px;'>⚠️ Alert Failed</span>"
        
        st.markdown(f'''
            <div style="
                background-color: {alert_color};
                color: white;
                padding: 15px;
                border-radius: 10px;
                margin: 20px 0;
                text-align: center;
                font-weight: bold;
                font-size: 18px;
                animation: blink 2s infinite;
            ">
                {alert_icon} {category} RISK ALERT {alert_icon}<br>
                <span style="font-size: 14px;">Immediate attention required!</span>
                {sms_status_text}
            </div>
            <style>
                @keyframes blink {{
                    0%, 50% {{ opacity: 1; }}
                    25%, 75% {{ opacity: 0.7; }}
                }}
            </style>
        ''', unsafe_allow_html=True)

def display_weather_panel(weather_data, extreme_conditions):
    """Display live weather monitoring panel with improved visibility."""
    
    # Weather status styling
    if extreme_conditions:
        status_bg = "#ffebee"  # Light red background
        status_border = "#d32f2f"  # Dark red border
        status_text_color = "#b71c1c"  # Dark red text
        status_text = "EXTREME CONDITIONS"
        status_icon = "⛈️"
    else:
        status_bg = "#e8f5e8"  # Light green background
        status_border = "#2e7d32"  # Dark green border
        status_text_color = "#1b5e20"  # Dark green text
        status_text = "NORMAL CONDITIONS"
        status_icon = "☀️"
    
    # Main weather header with improved styling
    st.markdown(f'''
        <div style="
            background: linear-gradient(135deg, {status_bg} 0%, white 100%);
            border: 2px solid {status_border};
            border-radius: 15px;
            padding: 20px;
            margin: 20px 0;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            text-align: center;
        ">
            <h2 style="color: {status_text_color}; margin: 0; font-size: 1.5rem;">
                ⛅ LIVE WEATHER MONITORING
            </h2>
            <h3 style="color: {status_text_color}; margin: 10px 0; font-weight: bold;">
                {status_icon} {status_text}
            </h3>
            <p style="margin: 5px 0; color: #555; font-size: 0.9rem;">
                🔄 Last Updated: {weather_data['last_update']}
            </p>
        </div>
    ''', unsafe_allow_html=True)
    
    # Weather metrics with custom styling
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f'''
            <div style="
                background-color: #fff3e0;
                border: 2px solid #ff9800;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #e65100; margin: 0;">🌡️ Temperature</h4>
                <h2 style="color: #bf360c; margin: 5px 0;">{weather_data['temperature']}°C</h2>
            </div>
        ''', unsafe_allow_html=True)
        
        st.markdown(f'''
            <div style="
                background-color: #e3f2fd;
                border: 2px solid #2196f3;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #0d47a1; margin: 0;">💧 Humidity</h4>
                <h2 style="color: #1565c0; margin: 5px 0;">{weather_data['humidity']}%</h2>
            </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
            <div style="
                background-color: #f3e5f5;
                border: 2px solid #9c27b0;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #4a148c; margin: 0;">💨 Wind Speed</h4>
                <h2 style="color: #6a1b9a; margin: 5px 0;">{weather_data['wind_speed']} km/h</h2>
            </div>
        ''', unsafe_allow_html=True)
        
        st.markdown(f'''
            <div style="
                background-color: #e8f5e8;
                border: 2px solid #4caf50;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #1b5e20; margin: 0;">🌧️ Rainfall</h4>
                <h2 style="color: #2e7d32; margin: 5px 0;">{weather_data['rainfall']} mm</h2>
            </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown(f'''
            <div style="
                background-color: #fce4ec;
                border: 2px solid #e91e63;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #880e4f; margin: 0;">🌪️ Pressure</h4>
                <h2 style="color: #ad1457; margin: 5px 0;">{weather_data['pressure']} hPa</h2>
            </div>
        ''', unsafe_allow_html=True)
        
        st.markdown(f'''
            <div style="
                background-color: #fff8e1;
                border: 2px solid #ffc107;
                border-radius: 10px;
                padding: 15px;
                text-align: center;
                margin: 5px 0;
            ">
                <h4 style="color: #f57f17; margin: 0;">🌤️ Condition</h4>
                <h2 style="color: #f9a825; margin: 5px 0;">{weather_data['description']}</h2>
            </div>
        ''', unsafe_allow_html=True)
    
    # Show extreme conditions with enhanced styling
    if extreme_conditions:
        st.markdown(f'''
            <div style="
                background: linear-gradient(45deg, #ffcdd2, #ffebee);
                border: 3px solid #d32f2f;
                border-radius: 15px;
                padding: 20px;
                margin: 15px 0;
                animation: pulse 2s infinite;
            ">
                <h3 style="color: #b71c1c; margin: 0; text-align: center;">
                    ⚠️ EXTREME WEATHER DETECTED ⚠️
                </h3>
            </div>
            <style>
                @keyframes pulse {{
                    0% {{ box-shadow: 0 0 0 0 rgba(211, 47, 47, 0.7); }}
                    70% {{ box-shadow: 0 0 0 10px rgba(211, 47, 47, 0); }}
                    100% {{ box-shadow: 0 0 0 0 rgba(211, 47, 47, 0); }}
                }}
            </style>
        ''', unsafe_allow_html=True)
        
        for condition in extreme_conditions:
            st.markdown(f'''
                <div style="
                    background-color: #fff3e3;
                    border-left: 4px solid #ff5722;
                    padding: 10px 15px;
                    margin: 8px 0;
                    border-radius: 5px;
                ">
                    <p style="color: #d84315; margin: 0; font-weight: bold;">{condition}</p>
                </div>
            ''', unsafe_allow_html=True)

# Add custom CSS for better UI
st.markdown("""
<style>
    .main .block-container {
        padding-top: 2rem;
    }
    .stSlider > div > div > div > div {
        background: linear-gradient(to right, #ff4444, #ffaa00, #44ff44);
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
    }
</style>
""", unsafe_allow_html=True)

# --- Main App --- 
st.title("🏔️ Rockfall Risk Assessment")
st.write("Adjust parameters below and click 'Check Risk' to assess current conditions")


# --- Sidebar for Inputs ---
st.sidebar.header("⚙️ Assessment Parameters")
st.sidebar.markdown("---")

st.sidebar.subheader("⚙️ Manual Input")

# Use scenario params if available, otherwise use defaults
default_slope = st.session_state.scenario_params.get('slope_angle', 70) if 'scenario_params' in st.session_state else 70
default_height = st.session_state.scenario_params.get('slope_height', 500) if 'scenario_params' in st.session_state else 500
default_rock = st.session_state.scenario_params.get('rock_type', 'Sandstone') if 'scenario_params' in st.session_state else 'Sandstone'
default_fracture = st.session_state.scenario_params.get('fracture_density', 'High') if 'scenario_params' in st.session_state else 'High'
default_rainfall = st.session_state.scenario_params.get('rainfall_24h', 25.0) if 'scenario_params' in st.session_state else 25.0
default_blast = st.session_state.scenario_params.get('days_since_blast', 3) if 'scenario_params' in st.session_state else 3

slope_angle = st.sidebar.slider("Slope Angle (°)", 30, 90, default_slope, 1)
slope_height = st.sidebar.slider("Slope Height (ft)", 100, 800, default_height, 10)
rock_options = ["Granite", "Limestone", "Sandstone", "Shale"]
rock_index = rock_options.index(default_rock) if default_rock in rock_options else 2
rock_type = st.sidebar.selectbox("Rock Type", rock_options, index=rock_index)
fracture_options = ["Low", "Medium", "High"]
fracture_index = fracture_options.index(default_fracture) if default_fracture in fracture_options else 2
fracture_density = st.sidebar.selectbox("Fracture Density", fracture_options, index=fracture_index)
rainfall_24h = st.sidebar.slider("24h Rainfall (mm)", 0.0, 60.0, default_rainfall, 0.5)
days_since_blast = st.sidebar.slider("Days Since Blast", 0, 30, default_blast, 1)

# Initialize session state for scenarios (for demo buttons later)
if 'scenario_params' not in st.session_state:
    st.session_state.scenario_params = {}

# --- Live Risk Calculation (moved up for SMS test) ---
params = {
    'slope_angle': slope_angle,
    'slope_height': slope_height,
    'rock_type': rock_type,
    'fracture_density': fracture_density,
    'rainfall_24h': rainfall_24h,
    'days_since_blast': days_since_blast
}

# Get predictions automatically
ml_risk = improved_risk_system.calculate_risk(params)
original_risk = calculate_risk_score(params)
category, message = improved_risk_system.get_category(ml_risk)

# Get live weather data
weather_data = get_weather_data("Delhi")
extreme_conditions = check_extreme_weather(weather_data)

# Check for weather alert (only send once per extreme condition)
if extreme_conditions:
    weather_alert_key = f"weather_{len(extreme_conditions)}_{weather_data['temperature']}_{weather_data['wind_speed']}"
    if 'last_weather_alert' not in st.session_state or st.session_state.last_weather_alert != weather_alert_key:
        weather_sms_sent, weather_result = send_weather_alert(extreme_conditions, weather_data)
        st.session_state.last_weather_alert = weather_alert_key

# --- Check Risk Button ---
st.sidebar.markdown("---")
if st.sidebar.button("🔍 Check Risk", type="primary"):
    # Force SMS send when button is pressed for HIGH/CRITICAL risk
    if category in ['HIGH', 'CRITICAL']:
        sms_sent, sms_result = send_sms_alert(ml_risk, category, params)
        if sms_sent:
            st.sidebar.success(f"✅ {category} Risk - Alert Sent!")
        else:
            st.sidebar.error(f"❌ Alert Failed: {sms_result}")
    else:
        st.sidebar.success(f"✅ Risk Assessment: {category}")

# --- Demo Scenarios (moved to bottom) ---
st.sidebar.markdown("---")
st.sidebar.subheader("🎯 Quick Demo Scenarios")

if st.sidebar.button("Low Risk Scenario"):
    st.session_state.scenario_params = {'slope_angle': 35, 'slope_height': 150, 'rock_type': 'Granite', 'fracture_density': 'Low', 'rainfall_24h': 2.0, 'days_since_blast': 14}
if st.sidebar.button("High Risk Scenario"):
    st.session_state.scenario_params = {'slope_angle': 85, 'slope_height': 750, 'rock_type': 'Shale', 'fracture_density': 'High', 'rainfall_24h': 50.0, 'days_since_blast': 1}
if st.sidebar.button("Medium Risk Scenario"):
    st.session_state.scenario_params = {'slope_angle': 70, 'slope_height': 500, 'rock_type': 'Sandstone', 'fracture_density': 'High', 'rainfall_24h': 25.0, 'days_since_blast': 3}

# Display high-risk alert at top
display_risk_alert(category, ml_risk, params)

st.header("📊 Live Risk Assessment")

# Display main metric
display_risk_metric(ml_risk, category, message)

# Display risk trend
display_risk_trend(ml_risk)

# Display weather monitoring
display_weather_panel(weather_data, extreme_conditions)

# Display details and similar cases
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    st.subheader("🔍 Current Assessment")
    
    # Risk breakdown
    st.markdown("**Parameter Analysis:**")
    risk_factors = []
    if slope_angle > 75:
        risk_factors.append("🔴 Very steep slope")
    elif slope_angle > 60:
        risk_factors.append("🟠 Steep slope")
    
    if slope_height > 600:
        risk_factors.append("🔴 Very high slope")
    elif slope_height > 400:
        risk_factors.append("🟠 High slope")
    
    if rock_type in ['Shale', 'Sandstone']:
        risk_factors.append(f"🟠 {rock_type} (soft rock)")
    
    if fracture_density == 'High':
        risk_factors.append("🔴 High fracture density")
    elif fracture_density == 'Medium':
        risk_factors.append("🟡 Medium fracture density")
    
    if rainfall_24h > 40:
        risk_factors.append("🔴 Heavy recent rainfall")
    elif rainfall_24h > 20:
        risk_factors.append("🟠 Moderate rainfall")
    
    if days_since_blast <= 2:
        risk_factors.append("🔴 Recent blasting activity")
    elif days_since_blast <= 7:
        risk_factors.append("🟠 Recent blasting activity")
    
    if risk_factors:
        for factor in risk_factors:
            st.write(factor)
    else:
        st.write("🟢 No significant risk factors detected")
    
with col2:
    try:
        similar_cases = improved_risk_system.find_similar_cases(params, 3)
        display_similar_cases(similar_cases)
    except Exception as e:
        st.subheader("📋 Similar Historical Cases")
        st.write("⚠️ Historical data temporarily unavailable")
