from pathlib import Path
from typing import Any

import joblib
import numpy as np

try:
    from keras.models import load_model
except Exception:  # pragma: no cover
    load_model = None

from app.utils.config import settings

CROP_NAMES = [
    "rice", "wheat", "maize", "chickpea", "kidneybeans", "pigeonpeas", "mothbeans",
    "mungbean", "blackgram", "lentil", "pomegranate", "banana", "mango", "grapes",
    "watermelon", "muskmelon", "apple", "orange", "papaya", "coconut", "cotton",
    "jute", "coffee",
]

DISEASE_CLASSES = [
    "Apple___Apple_scab", "Apple___Black_rot", "Apple___Cedar_apple_rust",
    "Apple___healthy", "Corn___Cercospora_leaf_spot", "Corn___Common_rust",
    "Corn___Northern_Leaf_Blight", "Corn___healthy", "Grape___Black_rot",
    "Grape___Esca", "Grape___Leaf_blight", "Grape___healthy", "Potato___Early_blight",
    "Potato___Late_blight", "Potato___healthy", "Tomato___Bacterial_spot",
    "Tomato___Early_blight", "Tomato___Late_blight", "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot", "Tomato___Spider_mites", "Tomato___Target_Spot",
    "Tomato___Yellow_Leaf_Curl_Virus", "Tomato___Mosaic_virus", "Tomato___healthy",
]


class ModelRegistry:
    def __init__(self) -> None:
        self.crop_model = None
        self.risk_model = None
        self.disease_model = None

    def load_models(self) -> None:
        base_path = Path(__file__).resolve().parents[3]
        crop_path = (base_path / settings.model_crop_path).resolve()
        risk_path = (base_path / settings.model_risk_path).resolve()
        disease_path = (base_path / settings.model_disease_path).resolve()

        try:
            if crop_path.exists():
                self.crop_model = joblib.load(crop_path)
        except Exception:
            self.crop_model = None

        try:
            if risk_path.exists():
                self.risk_model = joblib.load(risk_path)
        except Exception:
            self.risk_model = None

        try:
            if disease_path.exists() and load_model is not None:
                self.disease_model = load_model(disease_path)
        except Exception:
            self.disease_model = None

    def predict_crop(self, features: list[float]) -> dict[str, Any]:
        if self.crop_model is None:
            # Fallback deterministic scores if model file is not present yet.
            baseline = ["rice", "wheat", "maize"]
            confidence = [0.72, 0.19, 0.09]
        else:
            probs = self.crop_model.predict_proba([features])[0]
            indices = np.argsort(probs)[-3:][::-1]
            baseline = [str(self.crop_model.classes_[idx]) for idx in indices]
            confidence = [float(probs[idx]) for idx in indices]

        recommendations = []
        for crop, score in zip(baseline, confidence):
            recommendations.append(
                {
                    "crop": crop,
                    "confidence": round(score, 4),
                    "expected_yield": "3.0-4.2 t/ha",
                    "ideal_conditions": "Balanced nutrients, optimal rainfall",
                    "tips": [
                        "Use certified seeds and seed treatment.",
                        "Adopt integrated nutrient management.",
                        "Monitor pest pressure every 7 days.",
                    ],
                }
            )
        return {"recommendations": recommendations}

    def predict_risk(self, features: list[float]) -> tuple[str, float]:
        if self.risk_model is None:
            score = float(np.clip(np.mean(features) / 100, 0, 1))
        else:
            if hasattr(self.risk_model, "predict_proba"):
                score = float(self.risk_model.predict_proba([features])[0][1])
            else:
                score = float(self.risk_model.predict([features])[0])

        if score < 0.35:
            level = "Low"
        elif score < 0.7:
            level = "Medium"
        else:
            level = "High"
        return level, round(score, 4)


model_registry = ModelRegistry()
