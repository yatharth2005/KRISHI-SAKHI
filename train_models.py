# Krishi Sakhi ML Model Training Pipeline
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import joblib
import pickle
from datetime import datetime
import os


class KrishiSakhiMLPipeline:
    def __init__(self):
        self.models = {}
        self.encoders = {}
        self.scalers = {}

    def train_crop_recommendation_model(self, data_path='crop_recommendation.csv'):
        """Train crop recommendation model"""
        print("🌾 Training Crop Recommendation Model...")

        # Sample data structure for crop recommendation
        sample_data = {
            'N': np.random.normal(50, 20, 1000),  # Nitrogen
            'P': np.random.normal(60, 15, 1000),  # Phosphorus
            'K': np.random.normal(45, 18, 1000),  # Potassium
            'temperature': np.random.normal(25, 5, 1000),
            'humidity': np.random.normal(70, 15, 1000),
            'ph': np.random.normal(6.5, 1, 1000),
            'rainfall': np.random.normal(200, 80, 1000),
            'crop': np.random.choice(['rice', 'wheat', 'cotton', 'sugarcane', 'maize',
                                      'coconut', 'pepper', 'cardamom', 'rubber'], 1000)
        }

        df = pd.DataFrame(sample_data)

        # Prepare features and target
        features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        X = df[features]
        y = df['crop']

        # Encode target variable
        le_crop = LabelEncoder()
        y_encoded = le_crop.fit_transform(y)

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42
        )

        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)

        # Evaluate
        y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Crop Recommendation Accuracy: {accuracy:.3f}")

        # Save model and encoders
        self.models['crop_recommendation'] = model
        self.encoders['crop_label_encoder'] = le_crop
        self.scalers['crop_feature_scaler'] = scaler

        return accuracy

    def train_yield_prediction_model(self):
        """Train yield prediction model"""
        print("📊 Training Yield Prediction Model...")

        # Sample data for yield prediction
        sample_data = {
            'days_since_sowing': np.random.randint(30, 120, 800),
            'avg_temperature': np.random.normal(27, 3, 800),
            'total_rainfall': np.random.normal(450, 150, 800),
            'sunshine_hours': np.random.normal(180, 40, 800),
            'soil_ph': np.random.normal(6.2, 0.8, 800),
            'organic_matter': np.random.normal(2.8, 0.5, 800),
            'nitrogen': np.random.normal(280, 50, 800),
            'phosphorus': np.random.normal(45, 15, 800),
            'potassium': np.random.normal(320, 60, 800),
            'fertilizer_applications': np.random.randint(1, 5, 800),
            'pest_control_measures': np.random.randint(0, 4, 800),
            'yield': np.random.normal(4200, 800, 800)  # kg per hectare
        }

        df = pd.DataFrame(sample_data)

        # Prepare features and target
        feature_cols = [col for col in df.columns if col != 'yield']
        X = df[feature_cols]
        y = df['yield']

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        # Train model
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)

        # Evaluate
        y_pred = model.predict(X_test_scaled)
        r2_score = model.score(X_test_scaled, y_test)
        print(f"Yield Prediction R² Score: {r2_score:.3f}")

        # Save model and scaler
        self.models['yield_prediction'] = model
        self.scalers['yield_feature_scaler'] = scaler

        return r2_score

    def train_pest_risk_model(self):
        """Train pest and disease risk assessment model"""
        print("🐛 Training Pest Risk Assessment Model...")

        # Sample data for pest risk
        sample_data = {
            'temperature_avg': np.random.normal(28, 4, 600),
            'humidity': np.random.normal(82, 12, 600),
            'rainfall': np.random.normal(15, 10, 600),
            'wind_speed': np.random.normal(8, 3, 600),
            'crop_stage': np.random.choice(['seedling', 'vegetative', 'flowering', 'fruiting'], 600),
            'previous_outbreak': np.random.choice([0, 1], 600),  # Binary
            'neighboring_farms_affected': np.random.randint(0, 5, 600),
            'pest_risk_level': np.random.choice(['low', 'medium', 'high'], 600)
        }

        df = pd.DataFrame(sample_data)

        # Encode categorical variables
        le_stage = LabelEncoder()
        df['crop_stage_encoded'] = le_stage.fit_transform(df['crop_stage'])

        le_risk = LabelEncoder()
        y_encoded = le_risk.fit_transform(df['pest_risk_level'])

        # Prepare features
        feature_cols = ['temperature_avg', 'humidity', 'rainfall', 'wind_speed',
                        'crop_stage_encoded', 'previous_outbreak', 'neighboring_farms_affected']
        X = df[feature_cols]

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42
        )

        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        # Train model
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)

        # Evaluate
        y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Pest Risk Assessment Accuracy: {accuracy:.3f}")

        # Save model and encoders
        self.models['pest_risk'] = model
        self.encoders['crop_stage_encoder'] = le_stage
        self.encoders['risk_level_encoder'] = le_risk
        self.scalers['pest_risk_scaler'] = scaler

        return accuracy

    def train_malayalam_intent_classifier(self):
        """Train Malayalam intent classification model"""
        print("🗣️ Training Malayalam Intent Classifier...")

        malayalam_intents = {
            'weather_query': ['മഴ വരുമോ', 'കാലാവസ്ഥ എങ്ങനെയാണ്', 'വെയിൽ കൂടുമോ'],
            'pest_identification': ['ഇലപ്പൻ വന്നു', 'കീടബാധ ഉണ്ട്', 'രോഗം കണ്ടു'],
            'fertilizer_query': ['വള ഇടണമോ', 'എന്ത് വള ഇടണം', 'വള എത്ര ഇടണം'],
            'irrigation_query': ['വെള്ളം ഇടണമോ', 'നനയ്ക്കണമോ', 'ജലസേചനം'],
            'market_price': ['വില എത്രയാണ്', 'മാർക്കറ്റ് റേറ്റ്', 'വില വർധിച്ചോ'],
            'activity_logging': ['വള ഇട്ടു', 'വിത്ത് ഇട്ടു', 'കളഞ്ഞു']
        }

        texts, labels = [], []
        for intent, examples in malayalam_intents.items():
            texts.extend(examples)
            labels.extend([intent] * len(examples))

        def extract_features(text):
            features = [
                len(text),
                text.count('മഴ'),
                text.count('വള'),
                text.count('വെള്ളം'),
                text.count('വില'),
                text.count('കീട'),
            ]
            return features

        X = [extract_features(text) for text in texts]

        le_intent = LabelEncoder()
        y_encoded = le_intent.fit_transform(labels)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42
        )

        model = RandomForestClassifier(n_estimators=50, random_state=42)
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)
        if len(y_test) > 0:
            accuracy = accuracy_score(y_test, y_pred)
            print(f"Malayalam Intent Classification Accuracy: {accuracy:.3f}")
        else:
            accuracy = 1.0
            print("Malayalam Intent Classifier trained (small dataset)")

        self.models['malayalam_intent'] = model
        self.encoders['intent_label_encoder'] = le_intent

        return accuracy

    def train_hindi_intent_classifier(self):
        """Train Hindi intent classification model"""
        print("🗣️ Training Hindi Intent Classifier...")

        hindi_intents = {
            'weather_query': ['क्या बारिश होगी', 'मौसम कैसा है', 'बारिश कितनी होगी'],
            'pest_identification': ['फसल में कीट लग गए', 'पौधों में बीमारी है', 'पतझड़ हो रहा है'],
            'fertilizer_query': ['उर्वरक कब डालना है', 'कौन सा उर्वरक बेहतर है', 'मिट्टी के लिए कौन सा उर्वरक'],
            'irrigation_query': ['पानी देना है', 'सिंचाई कब करनी है', 'कितना पानी चाहिए'],
            'market_price': ['फसल की कीमत क्या है', 'बाजार रेट क्या है', 'कीमत बढ़ी या घटी'],
            'activity_logging': ['उर्वरक डाला', 'बुवाई की', 'फसल काटी']
        }

        texts, labels = [], []
        for intent, examples in hindi_intents.items():
            texts.extend(examples)
            labels.extend([intent] * len(examples))

        def extract_features(text):
            features = [
                len(text),
                text.count('बारिश'),
                text.count('कीट'),
                text.count('उर्वरक'),
                text.count('पानी'),
                text.count('कीमत'),
            ]
            return features

        X = [extract_features(text) for text in texts]

        le_intent = LabelEncoder()
        y_encoded = le_intent.fit_transform(labels)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42
        )

        model = RandomForestClassifier(n_estimators=50, random_state=42)
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Hindi Intent Classification Accuracy: {accuracy:.3f}")

        self.models['hindi_intent'] = model
        self.encoders['hindi_intent_label_encoder'] = le_intent

        return accuracy

    def save_models(self, model_dir='models'):
        """Save all trained models"""
        os.makedirs(model_dir, exist_ok=True)

        print(f"💾 Saving models to {model_dir}/")

        for name, model in self.models.items():
            joblib.dump(model, f"{model_dir}/{name}_model.pkl")
            print(f"  ✅ Saved {name}_model.pkl")

        for name, encoder in self.encoders.items():
            joblib.dump(encoder, f"{model_dir}/{name}.pkl")
            print(f"  ✅ Saved {name}.pkl")

        for name, scaler in self.scalers.items():
            joblib.dump(scaler, f"{model_dir}/{name}.pkl")
            print(f"  ✅ Saved {name}.pkl")

        print("🎉 All models saved successfully!")

    def train_all_models(self):
        """Train all models in the pipeline"""
        print("🚀 Starting Krishi Sakhi ML Training Pipeline...")
        print("=" * 50)

        results = {}

        results['crop_recommendation'] = self.train_crop_recommendation_model()
        results['yield_prediction'] = self.train_yield_prediction_model()
        results['pest_risk'] = self.train_pest_risk_model()
        results['malayalam_intent'] = self.train_malayalam_intent_classifier()
        results['hindi_intent'] = self.train_hindi_intent_classifier()

        self.save_models()

        print("\n📋 Training Summary:")
        print("=" * 30)
        for model_name, score in results.items():
            print(f"{model_name}: {score:.3f}")

        return results


# Usage example
if __name__ == "__main__":
    pipeline = KrishiSakhiMLPipeline()
    results = pipeline.train_all_models()

    print("\n🎯 Next Steps:")
    print("1. Replace sample data with real agricultural datasets")
    print("2. Implement proper NLP pipeline using transformers")
    print("3. Add cross-validation and hyperparameter tuning")
    print("4. Set up model monitoring and retraining pipeline")
    print("5. Deploy models using the FastAPI endpoints")
