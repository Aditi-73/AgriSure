from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AGRISURE API"
    app_env: str = "development"
    debug: bool = True

    postgres_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/agrisure"
    mongodb_url: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "agrisure"

    jwt_secret_key: str = "change-this-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 1440

    openweather_api_key: str = ""
    openweather_base_url: str = "https://api.openweathermap.org/data/2.5"

    openai_api_key: str = ""
    model_crop_path: str = "ml_models/crop_recommendation/crop_rf.pkl"
    model_risk_path: str = "ml_models/risk_prediction/risk_xgb.pkl"
    model_disease_path: str = "ml_models/disease_detection/disease_cnn.h5"

    frontend_origin: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
