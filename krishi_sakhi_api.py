# from fastapi import FastAPI, HTTPException, Depends
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# from pydantic import BaseModel
# from typing import List, Optional, Dict, Any
# import numpy as np
# import pickle
# import joblib
# from datetime import datetime
# import os


# app = FastAPI(
#     title="Krishi Sakhi AI/ML API",
#     description="AI-powered farming assistant APIs for Kerala farmers",
#     version="1.0.0"
# )


# # Security
# security = HTTPBearer()


# # Data Models
# class FarmerProfile(BaseModel):
#     farmer_id: str
#     name: str
#     location: Dict[str, Any]
#     farm_details: Dict[str, Any]
#     crops: List[Dict[str, Any]]


# class NLPRequest(BaseModel):
#     text: str
#     language: str = "ml"  # supports 'ml', 'hi', 'en' now
#     farmer_id: str
#     context: str = "general_query"


# class VoiceRequest(BaseModel):
#     audio_data: str  # base64 encoded
#     format: str = "wav"
#     farmer_id: str
#     context: str = "general_query"


# class ActivityLog(BaseModel):
#     farmer_id: str
#     activity: Dict[str, Any]


# class AdvisoryRequest(BaseModel):
#     farmer_id: str
#     query_type: str = "proactive"
#     context: Dict[str, Any]


# class YieldPredictionRequest(BaseModel):
#     farmer_id: str
#     crop: str
#     current_data: Dict[str, Any]


# class PestRiskRequest(BaseModel):
#     farmer_id: str
#     crop: str
#     location: Dict[str, float]
#     crop_stage: str
#     weather_forecast: Dict[str, Any]


# # Mock ML Models (replace with actual trained models)
# class MLModels:
#     def __init__(self):
#         # In production, load actual trained models
#         self.malayalam_nlp_model = None
#         self.hindi_nlp_model = None
#         self.crop_recommendation_model = None
#         self.yield_prediction_model = None
#         self.pest_risk_model = None
#         self.disease_classification_model = None

#     def load_models(self):
#         """Load pre-trained models"""
#         try:
#             # self.malayalam_nlp_model = joblib.load('models/malayalam_nlp_model.pkl')
#             # self.hindi_nlp_model = joblib.load('models/hindi_nlp_model.pkl')  # hypothetical
#             # self.crop_recommendation_model = joblib.load('models/crop_recommendation_model.pkl')
#             # self.yield_prediction_model = joblib.load('models/yield_prediction_model.pkl')
#             # self.pest_risk_model = joblib.load('models/pest_risk_model.pkl')
#             print("Models loaded successfully")
#         except Exception as e:
#             print(f"Error loading models: {e}")


# # Initialize ML models
# ml_models = MLModels()
# ml_models.load_models()


# # Helper functions
# def authenticate_farmer(credentials: HTTPAuthorizationCredentials = Depends(security)):
#     """Authenticate farmer using JWT token"""
#     # In production, validate JWT token and extract farmer_id
#     return {"farmer_id": "farmer_123", "permissions": ["read", "write"]}


# def process_malayalam_text(text: str, context: str) -> Dict[str, Any]:
#     """Process Malayalam text using NLP model"""
#     mock_response = {
#         "detected_language": "ml",
#         "translated_text": "I applied fertilizer in the field today, will it rain?",
#         "intent": "weather_query",
#         "entities": {
#             "activity": "fertilizer_application",
#             "location": "field",
#             "time": "today",
#             "concern": "rain_forecast"
#         },
#         "confidence": 0.92,
#         "suggested_response": "Rain is expected tomorrow evening. Avoid spraying pesticides for next 24 hours."
#     }
#     return mock_response


# def process_hindi_text(text: str, context: str) -> Dict[str, Any]:
#     """Process Hindi text using NLP model"""
#     mock_response = {
#         "detected_language": "hi",
#         "translated_text": "मैंने आज खेत में उर्वरक लगाया, क्या बारिश होगी?",
#         "intent": "weather_query",
#         "entities": {
#             "activity": "fertilizer_application",
#             "location": "field",
#             "time": "today",
#             "concern": "rain_forecast"
#         },
#         "confidence": 0.91,
#         "suggested_response": "कल शाम भारी बारिश होने की संभावना है। अगले 24 घंटे कीटनाशक छिड़काव से बचें।"
#     }
#     return mock_response


# def predict_crop_yield(farmer_data: Dict[str, Any]) -> Dict[str, Any]:
#     mock_prediction = {
#         "predicted_yield": {
#             "value": 4200,
#             "unit": "kg_per_hectare",
#             "confidence": 0.87,
#             "range": {"min": 3800, "max": 4600}
#         },
#         "factors_analysis": {
#             "positive_factors": ["optimal_rainfall", "good_soil_ph", "timely_fertilization"],
#             "risk_factors": ["slight_nitrogen_deficiency", "pest_pressure_expected"]
#         },
#         "recommendations": [
#             "Apply additional nitrogen fertilizer to maximize yield potential",
#             "Increase pest monitoring frequency in next 2 weeks"
#         ]
#     }
#     return mock_prediction


# def assess_pest_risk(location: Dict[str, float], crop: str, weather: Dict[str, Any]) -> Dict[str, Any]:
#     mock_assessment = {
#         "risk_assessment": [{
#             "pest_disease": "brown_planthopper",
#             "risk_level": "high",
#             "probability": 0.78,
#             "peak_risk_period": "2024-09-10 to 2024-09-20",
#             "symptoms_to_watch": ["yellowing_of_leaves", "stunted_growth", "hopperburn"],
#             "prevention_measures": [
#                 "Drain field water for 2-3 days",
#                 "Apply recommended insecticide if population exceeds threshold"
#             ]
#         }],
#         "regional_outbreaks": [{
#             "location": "കുമാരകം പ്രദേശം",
#             "pest": "rice_blast",
#             "severity": "moderate",
#             "distance_km": 5.2
#         }]
#     }
#     return mock_assessment


# def generate_advisory(farmer_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
#     mock_advisory = {
#         "advisories": [
#             {
#                 "priority": "high",
#                 "category": "weather_alert",
#                 "title": "Heavy Rain Alert",
#                 "message_ml": "അടുത്ത 24 മണിക്കൂറിൽ കനത്ത മഴ പ്രതീക്ഷിക്കുന്നു. കീടനാശിനി തളിക്കൽ ഒഴിവാക്കുക.",
#                 "message_en": "Heavy rainfall expected in next 24 hours. Avoid pesticide spraying.",
#                 "message_hi": "अगले 24 घंटों में भारी बारिश की संभावना है। कीटनाशक छिड़काव से बचें।",
#                 "action_required": True,
#                 "urgency": "immediate"
#             }
#         ],
#         "next_check_time": "2024-09-08T06:00:00Z"
#     }
#     return mock_advisory


# # API Endpoints


# # API Endpoints

# @app.get("/")
# async def health_check():
#     """Health check endpoint"""
#     return {"status": "healthy", "service": "krishi_sakhi_ai_ml", "version": "1.0.0"}

# @app.post("/nlp/process-text")
# async def process_text(request: NLPRequest, auth=Depends(authenticate_farmer)):
#     """Process text input supporting Malayalam, Hindi, and English"""
#     try:
#         lang = request.language.lower()
#         if lang == "ml":
#             result = process_malayalam_text(request.text, request.context)
#         elif lang == "hi":
#             result = process_hindi_text(request.text, request.context)
#         else:
#             # Default or English processing can reuse malayalam or implement English processor
#             result = process_malayalam_text(request.text, request.context)
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Text processing error: {str(e)}")

# @app.post("/nlp/process-voice")
# async def process_voice(request: VoiceRequest, auth=Depends(authenticate_farmer)):
#     """Process Malayalam voice input"""
#     try:
#         # Mock voice processing - in production, use speech-to-text service
#         mock_result = {
#             "transcribed_text": "എന്റെ വഴുതന ചെടിയിൽ ഇലപ്പൻ വന്നിട്ടുണ്ട്",
#             "translated_text": "My brinjal plant has aphids",
#             "intent": "pest_identification",
#             "entities": {
#                 "crop": "brinjal",
#                 "issue": "aphids",
#                 "urgency": "medium"
#             },
#             "confidence": 0.89
#         }
#         return {"status": "success", "data": mock_result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Voice processing error: {str(e)}")

# @app.post("/profile/farmer")
# async def create_update_farmer_profile(profile: FarmerProfile, auth=Depends(authenticate_farmer)):
#     """Create or update farmer profile"""
#     try:
#         # Mock profile processing
#         result = {
#             "farmer_id": profile.farmer_id,
#             "profile_score": 85,
#             "completeness": "high",
#             "recommendations": ["Consider adding soil pH information for better crop recommendations"]
#         }
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Profile update error: {str(e)}")

# @app.post("/activity/log")
# async def log_activity(activity: ActivityLog, auth=Depends(authenticate_farmer)):
#     """Log farming activity"""
#     try:
#         # Mock activity validation and logging
#         result = {
#             "activity_id": "act_789",
#             "validation": {
#                 "timing_optimal": True,
#                 "quantity_appropriate": True,
#                 "cost_reasonable": True
#             },
#             "recommendations": [
#                 "Good timing before rain. Monitor for leaching in next 48 hours.",
#                 "Next fertilizer application recommended after 21 days."
#             ],
#             "impacts_on_schedule": []
#         }
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Activity logging error: {str(e)}")

# @app.post("/advisory/generate")
# async def generate_personalized_advisory(request: AdvisoryRequest, auth=Depends(authenticate_farmer)):
#     """Generate personalized farming advisory"""
#     try:
#         result = generate_advisory(request.farmer_id, request.context)
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Advisory generation error: {str(e)}")

# @app.post("/prediction/yield")
# async def predict_yield(request: YieldPredictionRequest, auth=Depends(authenticate_farmer)):
#     """Predict crop yield"""
#     try:
#         result = predict_crop_yield(request.current_data)
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Yield prediction error: {str(e)}")

# @app.post("/prediction/pest-risk")
# async def assess_pest_disease_risk(request: PestRiskRequest, auth=Depends(authenticate_farmer)):
#     """Assess pest and disease risk"""
#     try:
#         result = assess_pest_risk(request.location, request.crop, request.weather_forecast)
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Pest risk assessment error: {str(e)}")

# @app.get("/weather/current/{farmer_id}")
# async def get_current_weather(farmer_id: str, auth=Depends(authenticate_farmer)):
#     """Get current weather data for farmer location"""
#     try:
#         # Mock weather data - integrate with actual weather API
#         result = {
#             "current": {
#                 "temperature": 28,
#                 "humidity": 85,
#                 "rainfall": 0,
#                 "wind_speed": 8,
#                 "uv_index": 6
#             },
#             "forecast_24h": {
#                 "temperature_max": 31,
#                 "temperature_min": 24,
#                 "rainfall_probability": 80,
#                 "rainfall_amount": 15
#             },
#             "agricultural_impact": {
#                 "irrigation_needed": False,
#                 "spray_conditions": "poor",
#                 "field_work_suitability": "moderate"
#             }
#         }
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Weather data error: {str(e)}")

# @app.get("/market/prices/{crop}")
# async def get_market_prices(crop: str, location: str = "kerala", days: int = 7, auth=Depends(authenticate_farmer)):
#     """Get market price trends"""
#     try:
#         # Mock market data - integrate with actual market price APIs
#         result = {
#             "crop": crop,
#             "location": location,
#             "current_price": {
#                 "value": 2800,
#                 "unit": "per_quintal",
#                 "currency": "INR",
#                 "market": "kottayam_mandi"
#             },
#             "price_trend": {
#                 "trend": "increasing",
#                 "percentage_change": 5.2,
#                 "period": "last_7_days"
#             },
#             "forecast": {
#                 "next_week_prediction": 2900,
#                 "confidence": 0.76,
#                 "factors": ["harvest_season", "demand_increase"]
#             },
#             "recommendations": {
#                 "selling_advice": "Wait for 1 week for better prices",
#                 "optimal_selling_time": "2024-09-15 to 2024-09-25"
#             }
#         }
#         return {"status": "success", "data": result}
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Market data error: {str(e)}")

# # Run the application
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)





from fastapi import FastAPI, HTTPException
# Removed: from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import numpy as np
import pickle
import joblib
from datetime import datetime
import os

app = FastAPI(
    title="Krishi Sakhi AI/ML API",
    description="AI-powered farming assistant APIs for Kerala farmers",
    version="1.0.0"
)

# Removed Security and JWT authentication

# Data Models
class FarmerProfile(BaseModel):
    farmer_id: str
    name: str
    location: Dict[str, Any]
    farm_details: Dict[str, Any]
    crops: List[Dict[str, Any]]

class NLPRequest(BaseModel):
    text: str
    language: str = "ml"  # supports 'ml', 'hi', 'en' now
    farmer_id: str
    context: str = "general_query"

class VoiceRequest(BaseModel):
    audio_data: str  # base64 encoded
    format: str = "wav"
    farmer_id: str
    context: str = "general_query"

class ActivityLog(BaseModel):
    farmer_id: str
    activity: Dict[str, Any]

class AdvisoryRequest(BaseModel):
    farmer_id: str
    query_type: str = "proactive"
    context: Dict[str, Any]

class YieldPredictionRequest(BaseModel):
    farmer_id: str
    crop: str
    current_data: Dict[str, Any]

class PestRiskRequest(BaseModel):
    farmer_id: str
    crop: str
    location: Dict[str, float]
    crop_stage: str
    weather_forecast: Dict[str, Any]

# Mock ML Models (replace with actual trained models)
class MLModels:
    def __init__(self):
        # In production, load actual trained models
        self.malayalam_nlp_model = None
        self.hindi_nlp_model = None
        self.crop_recommendation_model = None
        self.yield_prediction_model = None
        self.pest_risk_model = None
        self.disease_classification_model = None

    def load_models(self):
        """Load pre-trained models"""
        try:
            # self.malayalam_nlp_model = joblib.load('models/malayalam_nlp_model.pkl')
            # self.hindi_nlp_model = joblib.load('models/hindi_nlp_model.pkl')  # hypothetical
            # self.crop_recommendation_model = joblib.load('models/crop_recommendation_model.pkl')
            # self.yield_prediction_model = joblib.load('models/yield_prediction_model.pkl')
            # self.pest_risk_model = joblib.load('models/pest_risk_model.pkl')
            print("Models loaded successfully")
        except Exception as e:
            print(f"Error loading models: {e}")

# Initialize ML models
ml_models = MLModels()
ml_models.load_models()

# Removed authenticate_farmer and JWT logic

def process_malayalam_text(text: str, context: str) -> Dict[str, Any]:
    """Process Malayalam text using NLP model"""
    mock_response = {
        "detected_language": "ml",
        "translated_text": "I applied fertilizer in the field today, will it rain?",
        "intent": "weather_query",
        "entities": {
            "activity": "fertilizer_application",
            "location": "field",
            "time": "today",
            "concern": "rain_forecast"
        },
        "confidence": 0.92,
        "suggested_response": "Rain is expected tomorrow evening. Avoid spraying pesticides for next 24 hours."
    }
    return mock_response

def process_hindi_text(text: str, context: str) -> Dict[str, Any]:
    """Process Hindi text using NLP model"""
    mock_response = {
        "detected_language": "hi",
        "translated_text": "मैंने आज खेत में उर्वरक लगाया, क्या बारिश होगी?",
        "intent": "weather_query",
        "entities": {
            "activity": "fertilizer_application",
            "location": "field",
            "time": "today",
            "concern": "rain_forecast"
        },
        "confidence": 0.91,
        "suggested_response": "कल शाम भारी बारिश होने की संभावना है। अगले 24 घंटे कीटनाशक छिड़काव से बचें।"
    }
    return mock_response

def predict_crop_yield(farmer_data: Dict[str, Any]) -> Dict[str, Any]:
    mock_prediction = {
        "predicted_yield": {
            "value": 4200,
            "unit": "kg_per_hectare",
            "confidence": 0.87,
            "range": {"min": 3800, "max": 4600}
        },
        "factors_analysis": {
            "positive_factors": ["optimal_rainfall", "good_soil_ph", "timely_fertilization"],
            "risk_factors": ["slight_nitrogen_deficiency", "pest_pressure_expected"]
        },
        "recommendations": [
            "Apply additional nitrogen fertilizer to maximize yield potential",
            "Increase pest monitoring frequency in next 2 weeks"
        ]
    }
    return mock_prediction

def assess_pest_risk(location: Dict[str, float], crop: str, weather: Dict[str, Any]) -> Dict[str, Any]:
    mock_assessment = {
        "risk_assessment": [{
            "pest_disease": "brown_planthopper",
            "risk_level": "high",
            "probability": 0.78,
            "peak_risk_period": "2024-09-10 to 2024-09-20",
            "symptoms_to_watch": ["yellowing_of_leaves", "stunted_growth", "hopperburn"],
            "prevention_measures": [
                "Drain field water for 2-3 days",
                "Apply recommended insecticide if population exceeds threshold"
            ]
        }],
        "regional_outbreaks": [{
            "location": "കുമാരകം പ്രദേശം",
            "pest": "rice_blast",
            "severity": "moderate",
            "distance_km": 5.2
        }]
    }
    return mock_assessment

def generate_advisory(farmer_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
    mock_advisory = {
        "advisories": [
            {
                "priority": "high",
                "category": "weather_alert",
                "title": "Heavy Rain Alert",
                "message_ml": "അടുത്ത 24 മണിക്കൂറിൽ കനത്ത മഴ പ്രതീക്ഷിക്കുന്നു. കീടനാശിനി തളിക്കൽ ഒഴിവാക്കുക.",
                "message_en": "Heavy rainfall expected in next 24 hours. Avoid pesticide spraying.",
                "message_hi": "अगले 24 घंटों में भारी बारिश की संभावना है। कीटनाशक छिड़काव से बचें।",
                "action_required": True,
                "urgency": "immediate"
            }
        ],
        "next_check_time": "2024-09-08T06:00:00Z"
    }
    return mock_advisory

# API Endpoints

@app.get("/")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "krishi_sakhi_ai_ml", "version": "1.0.0"}

@app.post("/nlp/process-text")
async def process_text(request: NLPRequest):
    """Process text input supporting Malayalam, Hindi, and English"""
    try:
        lang = request.language.lower()
        if lang == "ml":
            result = process_malayalam_text(request.text, request.context)
        elif lang == "hi":
            result = process_hindi_text(request.text, request.context)
        else:
            result = process_malayalam_text(request.text, request.context)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Text processing error: {str(e)}")

@app.post("/nlp/process-voice")
async def process_voice(request: VoiceRequest):
    """Process Malayalam voice input"""
    try:
        mock_result = {
            "transcribed_text": "എന്റെ വഴുതന ചെടിയിൽ ഇലപ്പൻ വന്നിട്ടുണ്ട്",
            "translated_text": "My brinjal plant has aphids",
            "intent": "pest_identification",
            "entities": {
                "crop": "brinjal",
                "issue": "aphids",
                "urgency": "medium"
            },
            "confidence": 0.89
        }
        return {"status": "success", "data": mock_result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Voice processing error: {str(e)}")

@app.post("/profile/farmer")
async def create_update_farmer_profile(profile: FarmerProfile):
    """Create or update farmer profile"""
    try:
        result = {
            "farmer_id": profile.farmer_id,
            "profile_score": 85,
            "completeness": "high",
            "recommendations": ["Consider adding soil pH information for better crop recommendations"]
        }
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Profile update error: {str(e)}")

@app.post("/activity/log")
async def log_activity(activity: ActivityLog):
    """Log farming activity"""
    try:
        result = {
            "activity_id": "act_789",
            "validation": {
                "timing_optimal": True,
                "quantity_appropriate": True,
                "cost_reasonable": True
            },
            "recommendations": [
                "Good timing before rain. Monitor for leaching in next 48 hours.",
                "Next fertilizer application recommended after 21 days."
            ],
            "impacts_on_schedule": []
        }
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Activity logging error: {str(e)}")

@app.post("/advisory/generate")
async def generate_personalized_advisory(request: AdvisoryRequest):
    """Generate personalized farming advisory"""
    try:
        result = generate_advisory(request.farmer_id, request.context)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Advisory generation error: {str(e)}")

@app.post("/prediction/yield")
async def predict_yield(request: YieldPredictionRequest):
    """Predict crop yield"""
    try:
        result = predict_crop_yield(request.current_data)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Yield prediction error: {str(e)}")

@app.post("/prediction/pest-risk")
async def assess_pest_disease_risk(request: PestRiskRequest):
    """Assess pest and disease risk"""
    try:
        result = assess_pest_risk(request.location, request.crop, request.weather_forecast)
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Pest risk assessment error: {str(e)}")

@app.get("/weather/current/{farmer_id}")
async def get_current_weather(farmer_id: str):
    """Get current weather data for farmer location"""
    try:
        result = {
            "current": {
                "temperature": 28,
                "humidity": 85,
                "rainfall": 0,
                "wind_speed": 8,
                "uv_index": 6
            },
            "forecast_24h": {
                "temperature_max": 31,
                "temperature_min": 24,
                "rainfall_probability": 80,
                "rainfall_amount": 15
            },
            "agricultural_impact": {
                "irrigation_needed": False,
                "spray_conditions": "poor",
                "field_work_suitability": "moderate"
            }
        }
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Weather data error: {str(e)}")

@app.get("/market/prices/{crop}")
async def get_market_prices(crop: str, location: str = "kerala", days: int = 7):
    """Get market price trends"""
    try:
        result = {
            "crop": crop,
            "location": location,
            "current_price": {
                "value": 2800,
                "unit": "per_quintal",
                "currency": "INR",
                "market": "kottayam_mandi"
            },
            "price_trend": {
                "trend": "increasing",
                "percentage_change": 5.2,
                "period": "last_7_days"
            },
            "forecast": {
                "next_week_prediction": 2900,
                "confidence": 0.76,
                "factors": ["harvest_season", "demand_increase"]
            },
            "recommendations": {
                "selling_advice": "Wait for 1 week for better prices",
                "optimal_selling_time": "2024-09-15 to 2024-09-25"
            }
        }
        return {"status": "success", "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Market data error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)