from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import User, WeatherRecord
from app.services.advisory_service import build_advisory
from app.services.ml_service import model_registry
from app.services.weather_service import get_weather_forecast
from app.utils.database import get_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.get("/forecast")
async def weather_forecast(
    lat: float = Query(...),
    lng: float = Query(...),
    current_user: User = Depends(get_current_user),
) -> dict:
    forecast = await get_weather_forecast(lat, lng)
    return api_response(data=forecast, message="7-day weather forecast")


@router.get("/risk")
async def weather_risk(
    lat: float = Query(...),
    lng: float = Query(...),
    crop: str = Query(...),
    soil_n: float = Query(40),
    soil_p: float = Query(25),
    soil_k: float = Query(25),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    forecast = await get_weather_forecast(lat, lng)
    first_day = forecast["daily"][0]
    features = [
        float(first_day.get("temp", 28)),
        float(first_day.get("humidity", 65)),
        float(first_day.get("rain", 10)),
        soil_n,
        soil_p,
        soil_k,
    ]

    level, score = model_registry.predict_risk(features)
    advisory = build_advisory(crop, "current", level)

    record = WeatherRecord(
        location=f"{lat},{lng}",
        forecast_data=forecast,
        risk_level=level,
        risk_score=score,
        recorded_at=datetime.utcnow(),
    )
    db.add(record)
    await db.commit()

    timeline = []
    for day in forecast["daily"]:
        day_features = [day.get("temp", 28), day.get("humidity", 65), day.get("rain", 8), soil_n, soil_p, soil_k]
        day_level, day_score = model_registry.predict_risk([float(v) for v in day_features])
        timeline.append({"day": day.get("day", day.get("timestamp")), "risk_level": day_level, "risk_score": day_score})

    return api_response(
        data={"risk_level": level, "risk_score": score, "timeline": timeline, "advice": advisory},
        message="Weather-based crop risk prediction complete",
    )
