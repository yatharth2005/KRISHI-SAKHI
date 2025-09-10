# Krishi Sakhi AI/ML API Specifications

## Overview
This document provides comprehensive API specifications for the AI/ML services powering the Krishi Sakhi farming assistant. These APIs enable the backend to integrate intelligent features for personalized farming advice, activity tracking, and predictive analytics.

## Base API Configuration
```
Base URL: https://api.krishisakhi.com/v1
Authentication: Bearer token (JWT)
Content-Type: application/json
```

## 1. Natural Language Processing API

### 1.1 Text Processing Endpoint
**POST** `/nlp/process-text`

Process Malayalam/English farmer input and extract structured information.

**Request Body:**
```json
{
  "text": "ഞാൻ ഇന്ന് പാടത്തിൽ വളം ഇട്ടു, മഴ വരുമോ?",
  "language": "ml", // ml for Malayalam, en for English
  "farmer_id": "farmer_123",
  "context": "activity_logging" // or "general_query"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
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
}
```

### 1.2 Voice Processing Endpoint
**POST** `/nlp/process-voice`

Convert Malayalam voice input to text and extract information.

**Request Body:**
```json
{
  "audio_data": "base64_encoded_audio",
  "format": "wav",
  "farmer_id": "farmer_123",
  "context": "general_query"
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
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
}
```

## 2. Farmer Profile Management API

### 2.1 Create/Update Farmer Profile
**POST** `/profile/farmer`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "personal_info": {
    "name": "രാജു കുമാർ",
    "phone": "+918765432109",
    "village": "കുമാരകം",
    "district": "കോട്ടയം",
    "state": "Kerala"
  },
  "farm_details": {
    "total_area": 2.5,
    "area_unit": "acres",
    "soil_type": "clay_loam",
    "irrigation_method": "drip",
    "coordinates": {
      "latitude": 9.6080,
      "longitude": 76.3388
    }
  },
  "crops": [
    {
      "crop_name": "rice",
      "variety": "jyothi",
      "area": 1.5,
      "sowing_date": "2024-06-15",
      "expected_harvest": "2024-10-15"
    }
  ]
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "farmer_id": "farmer_123",
    "profile_score": 85,
    "completeness": "high",
    "recommendations": [
      "Consider adding soil pH information for better crop recommendations"
    ]
  }
}
```

### 2.2 Get Farmer Profile
**GET** `/profile/farmer/{farmer_id}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "farmer_id": "farmer_123",
    "profile": {
      // Full farmer profile data
    },
    "crop_calendar": [
      {
        "crop": "rice",
        "current_stage": "flowering",
        "days_since_sowing": 75,
        "next_activities": ["pest_monitoring", "water_management"]
      }
    ]
  }
}
```

## 3. Activity Tracking API

### 3.1 Log Farming Activity
**POST** `/activity/log`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "activity": {
    "type": "fertilizer_application",
    "crop": "rice",
    "details": {
      "fertilizer_type": "urea",
      "quantity": 25,
      "unit": "kg",
      "area_covered": 1.5,
      "cost": 750
    },
    "timestamp": "2024-09-07T10:30:00Z",
    "location": {
      "field_id": "field_001",
      "coordinates": {
        "latitude": 9.6080,
        "longitude": 76.3388
      }
    },
    "notes": "Applied during morning hours before expected rain"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "activity_id": "act_789",
    "validation": {
      "timing_optimal": true,
      "quantity_appropriate": true,
      "cost_reasonable": true
    },
    "recommendations": [
      "Good timing before rain. Monitor for leaching in next 48 hours.",
      "Next fertilizer application recommended after 21 days."
    ],
    "impacts_on_schedule": []
  }
}
```

### 3.2 Get Activity History
**GET** `/activity/history/{farmer_id}?crop={crop_name}&start_date={date}&end_date={date}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "activities": [
      {
        "activity_id": "act_789",
        "type": "fertilizer_application",
        "date": "2024-09-07",
        "crop": "rice",
        "summary": "Urea application - 25kg",
        "cost": 750,
        "effectiveness_score": 85
      }
    ],
    "summary": {
      "total_activities": 15,
      "total_cost": 12500,
      "most_frequent_activity": "irrigation",
      "productivity_trend": "improving"
    }
  }
}
```

## 4. Personalized Advisory API

### 4.1 Get Real-time Advisory
**POST** `/advisory/generate`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "query_type": "proactive", // or "reactive"
  "context": {
    "current_weather": {
      "temperature": 28,
      "humidity": 85,
      "rainfall_forecast": 15,
      "wind_speed": 8
    },
    "crop_stage": "flowering",
    "last_activity": "fertilizer_application",
    "days_since_last_activity": 3
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "advisories": [
      {
        "priority": "high",
        "category": "weather_alert",
        "title": "Heavy Rain Alert",
        "message_ml": "അടുത്ത 24 മണിക്കൂറിൽ കനത്ത മഴ പ്രതീക്ഷിക്കുന്നു. കീടനാശിനി തളിക്കൽ ഒഴിവാക്കുക.",
        "message_en": "Heavy rainfall expected in next 24 hours. Avoid pesticide spraying.",
        "action_required": true,
        "urgency": "immediate"
      },
      {
        "priority": "medium",
        "category": "crop_care",
        "title": "Flowering Stage Care",
        "message_ml": "നെല്ല് പൂവിടുന്ന ഘട്ടത്തിൽ വെള്ളം കുറയാൻ ശ്രദ്ധിക്കുക",
        "message_en": "During rice flowering stage, maintain optimal water level",
        "action_required": false,
        "urgency": "within_week"
      }
    ],
    "next_check_time": "2024-09-08T06:00:00Z"
  }
}
```

### 4.2 Get Crop-Specific Recommendations
**GET** `/advisory/crop-recommendations/{farmer_id}/{crop_name}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "crop": "rice",
    "current_stage": "flowering",
    "recommendations": {
      "irrigation": {
        "frequency": "every_2_days",
        "amount": "2_inches",
        "timing": "early_morning",
        "notes_ml": "പൂവിടുന്ന സമയത്ത് വെള്ളക്കുറവ് ഉണ്ടാകരുത്"
      },
      "fertilization": {
        "next_application": "2024-09-20",
        "type": "potash",
        "quantity": "15kg_per_acre",
        "notes_ml": "പൂവിടുന്ന സമയത്ത് പൊട്ടാഷ് പ്രധാനം"
      },
      "pest_monitoring": {
        "watch_for": ["brown_planthopper", "rice_blast"],
        "inspection_frequency": "twice_weekly",
        "critical_period": "next_15_days"
      }
    }
  }
}
```

## 5. Predictive Analytics API

### 5.1 Yield Prediction
**POST** `/prediction/yield`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "crop": "rice",
  "current_data": {
    "days_since_sowing": 75,
    "weather_history": {
      "avg_temperature": 27,
      "total_rainfall": 450,
      "sunshine_hours": 180
    },
    "soil_health": {
      "ph": 6.2,
      "organic_matter": 2.8,
      "nitrogen": 280,
      "phosphorus": 45,
      "potassium": 320
    },
    "management_practices": {
      "fertilizer_applications": 3,
      "pest_control_measures": 2,
      "irrigation_frequency": "optimal"
    }
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "predicted_yield": {
      "value": 4200,
      "unit": "kg_per_hectare",
      "confidence": 0.87,
      "range": {
        "min": 3800,
        "max": 4600
      }
    },
    "factors_analysis": {
      "positive_factors": [
        "optimal_rainfall",
        "good_soil_ph",
        "timely_fertilization"
      ],
      "risk_factors": [
        "slight_nitrogen_deficiency",
        "pest_pressure_expected"
      ]
    },
    "recommendations": [
      "Apply additional nitrogen fertilizer to maximize yield potential",
      "Increase pest monitoring frequency in next 2 weeks"
    ]
  }
}
```

### 5.2 Pest/Disease Risk Assessment
**POST** `/prediction/pest-risk`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "crop": "rice",
  "location": {
    "latitude": 9.6080,
    "longitude": 76.3388
  },
  "crop_stage": "flowering",
  "weather_forecast": {
    "temperature_range": [25, 32],
    "humidity": 85,
    "rainfall": 15
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "risk_assessment": [
      {
        "pest_disease": "brown_planthopper",
        "risk_level": "high",
        "probability": 0.78,
        "peak_risk_period": "2024-09-10 to 2024-09-20",
        "symptoms_to_watch": [
          "yellowing_of_leaves",
          "stunted_growth",
          "hopperburn"
        ],
        "prevention_measures": [
          "Drain field water for 2-3 days",
          "Apply recommended insecticide if population exceeds threshold"
        ]
      }
    ],
    "regional_outbreaks": [
      {
        "location": "കുമാരകം പ്രദേശം",
        "pest": "rice_blast",
        "severity": "moderate",
        "distance_km": 5.2
      }
    ]
  }
}
```

## 6. Knowledge Engine API

### 6.1 Query Knowledge Base
**POST** `/knowledge/query`

**Request Body:**
```json
{
  "query": "വഴുതനയിൽ ഇലപ്പൻ വന്നാൽ എന്ത് ചെയ്യണം?",
  "language": "ml",
  "farmer_id": "farmer_123",
  "context": {
    "crop": "brinjal",
    "location": "kerala",
    "season": "monsoon"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "answer": {
      "malayalam": "വഴുതനയിൽ ഇലപ്പൻ നിയന്ത്രിക്കാൻ നീം എണ്ണ അല്ലെങ്കിൽ സോപ്പ് വെള്ളം തളിക്കുക. ഇമിഡാക്ലോപ്രിഡ് അടിസ്ഥാനമാക്കിയ കീടനാശിനിയും ഉപയോഗിക്കാം.",
      "english": "To control aphids in brinjal, spray neem oil or soap solution. Imidacloprid-based insecticide can also be used."
    },
    "detailed_solution": {
      "organic_methods": [
        "Neem oil spray (5ml per liter)",
        "Soap solution (5g per liter)",
        "Introduce ladybird beetles"
      ],
      "chemical_methods": [
        "Imidacloprid 17.8% SL @ 0.5ml/L",
        "Thiamethoxam 25% WG @ 0.2g/L"
      ],
      "preventive_measures": [
        "Remove infected plants",
        "Maintain field cleanliness",
        "Avoid over-fertilization with nitrogen"
      ]
    },
    "source_reliability": 0.94,
    "local_expertise": true
  }
}
```

### 6.2 Get Crop Calendar
**GET** `/knowledge/crop-calendar/{crop}/{location}?month={month}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "crop": "rice",
    "location": "kerala",
    "month": "september",
    "activities": [
      {
        "activity": "fertilizer_application",
        "timing": "first_week",
        "details": {
          "type": "potash",
          "quantity": "15kg_per_acre",
          "notes_ml": "പൂവിടൽ ഘട്ടത്തിൽ പൊട്ടാഷ് പ്രധാനം"
        }
      },
      {
        "activity": "pest_monitoring",
        "timing": "throughout_month",
        "details": {
          "focus": ["brown_planthopper", "rice_blast"],
          "frequency": "twice_weekly"
        }
      }
    ],
    "weather_considerations": {
      "expected_rainfall": "300-400mm",
      "temperature_range": "24-30°C",
      "cautions": ["heavy_rain_periods", "high_humidity"]
    }
  }
}
```

## 7. Reminders and Alerts API

### 7.1 Set Reminder
**POST** `/reminders/create`

**Request Body:**
```json
{
  "farmer_id": "farmer_123",
  "reminder": {
    "type": "activity_reminder",
    "title": "വള പ്രയോഗം",
    "description": "നെല്ലിൽ പൊട്ടാഷ് വള ഇടേണ്ട സമയം",
    "scheduled_time": "2024-09-20T07:00:00Z",
    "repeat": "none",
    "priority": "high",
    "crop": "rice",
    "activity_type": "fertilizer_application"
  }
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "reminder_id": "rem_456",
    "scheduled_time": "2024-09-20T07:00:00Z",
    "notification_methods": ["sms", "voice_call", "app_notification"]
  }
}
```

### 7.2 Get Active Reminders
**GET** `/reminders/active/{farmer_id}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "reminders": [
      {
        "reminder_id": "rem_456",
        "title": "വള പ്രയോഗം",
        "scheduled_time": "2024-09-20T07:00:00Z",
        "priority": "high",
        "crop": "rice"
      }
    ],
    "count": 1
  }
}
```

## 8. Market Intelligence API

### 8.1 Get Price Trends
**GET** `/market/prices/{crop}?location={location}&days={days}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "crop": "rice",
    "location": "kerala",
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
}
```

## 9. Integration Endpoints

### 9.1 Weather Data Integration
**GET** `/weather/current/{farmer_id}`

**Response:**
```json
{
  "status": "success",
  "data": {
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
      "irrigation_needed": false,
      "spray_conditions": "poor",
      "field_work_suitability": "moderate"
    }
  }
}
```

### 9.2 Government Scheme Integration
**GET** `/schemes/eligible/{farmer_id}`

**Response:**
```json
{
  "status": "success",
  "data": {
    "eligible_schemes": [
      {
        "scheme_name": "PM-KISAN",
        "benefit_amount": 6000,
        "frequency": "annual",
        "next_installment": "2024-12-01",
        "status": "active"
      },
      {
        "scheme_name": "Crop Insurance",
        "application_deadline": "2024-09-30",
        "coverage": "weather_risk",
        "premium": 1200
      }
    ],
    "application_deadlines": [
      {
        "scheme": "Kisan Credit Card",
        "deadline": "2024-10-15",
        "priority": "high"
      }
    ]
  }
}
```

## Error Handling

All APIs follow consistent error response format:

```json
{
  "status": "error",
  "error": {
    "code": "INVALID_INPUT",
    "message": "Invalid farmer ID provided",
    "details": {
      "field": "farmer_id",
      "reason": "not_found"
    }
  },
  "request_id": "req_123456"
}
```

## Rate Limiting

- Standard endpoints: 100 requests per minute per farmer
- Heavy computation endpoints (predictions): 10 requests per minute per farmer
- Authentication failures: 5 attempts per hour per IP

## Authentication

All endpoints require JWT token in Authorization header:
```
Authorization: Bearer <jwt_token>
```

Token contains farmer_id and permission scopes.

## Webhook Support

Register webhooks for real-time notifications:

**POST** `/webhooks/register`

```json
{
  "farmer_id": "farmer_123",
  "webhook_url": "https://your-app.com/webhook",
  "events": ["weather_alert", "pest_warning", "market_price_change"],
  "secret": "your_webhook_secret"
}
```

This completes the comprehensive API specification for your Krishi Sakhi AI/ML backend integration.