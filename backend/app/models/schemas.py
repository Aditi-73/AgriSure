from datetime import datetime
from typing import Any

from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    phone: str
    state: str
    district: str
    preferred_language: str = "en"


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class FarmProfileIn(BaseModel):
    farm_size: float
    soil_type: str
    irrigation_type: str
    primary_crops: str
    location_lat: float
    location_lng: float


class CropRecommendationInput(BaseModel):
    n: float
    p: float
    k: float
    temperature: float
    humidity: float
    rainfall: float
    ph: float
    season: str
    state: str


class DiseaseDetectionResponse(BaseModel):
    disease_name: str
    confidence: float
    description: str
    treatment: list[str]
    highlighted_image_url: str


class SoilAnalysisInput(BaseModel):
    n: float
    p: float
    k: float
    ph: float
    moisture: float
    organic_carbon: float
    crop: str | None = None


class WeatherRiskInput(BaseModel):
    lat: float
    lng: float
    crop: str
    soil_type: str


class MarketplaceListingIn(BaseModel):
    crop_name: str
    quantity: float
    price: float
    location: str
    image_url: str = ""


class ChatMessageIn(BaseModel):
    message: str
    language: str = "en"


class GenericMessage(BaseModel):
    status: str
    data: Any
    message: str


class HistoryRecord(BaseModel):
    id: int
    type: str
    payload: dict[str, Any]
    created_at: datetime
