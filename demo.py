import streamlit as st
import requests

st.title("Krishi Sakhi AI/ML Backend Demo")

st.header("Farmer Advisory - Malayalam/English Query")
query = st.text_input("Enter your farming question:", value="മഴ വരുമോ?")
farmer_id = st.text_input("Farmer ID:", value="farmer_123")

if st.button("Ask"):
    payload = {
        "text": query,
        "language": "ml",
        "farmer_id": farmer_id,
        "context": "general_query"
    }
    try:
        response = requests.post("http://localhost:8000/nlp/process-text", json=payload)
        st.write("Response:", response.json())
    except Exception as e:
        st.error(f"API error: {e}")

st.header("Log Activity")
activity = st.text_input("Activity Type:", value="fertilizer_application")
crop = st.text_input("Crop:", value="rice")
if st.button("Log Activity"):
    act_payload = {
        "farmer_id": farmer_id,
        "activity": {
            "type": activity,
            "crop": crop,
            "details": {"fertilizer_type": "urea", "quantity": 25, "unit": "kg", "area_covered": 1.5, "cost": 750},
            "timestamp": "2025-09-09T18:00:00Z",
            "location": {"field_id": "field_001", "coordinates": {"latitude": 9.608, "longitude": 76.3388}},
            "notes": "Applied before rain"
        }
    }
    try:
        resp = requests.post("http://localhost:8000/activity/log", json=act_payload)
        st.write("Response:", resp.json())
    except Exception as e:
        st.error(f"API error: {e}")

st.header("Get Advisory")
if st.button("Get Advisory"):
    advisory_payload = {
        "farmer_id": farmer_id,
        "query_type": "proactive",
        "context": {
            "current_weather": {"temperature": 28, "humidity": 85, "rainfall_forecast": 15, "wind_speed": 8},
            "crop_stage": "flowering",
            "last_activity": "fertilizer_application",
            "days_since_last_activity": 2
        }
    }
    try:
        adv_resp = requests.post("http://localhost:8000/advisory/generate", json=advisory_payload)
        st.write("Response:", adv_resp.json())
    except Exception as e:
        st.error(f"API error: {e}")
