from fastapi import APIRouter, Depends
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import CropPrediction, MarketplaceListing, User, WeatherRecord
from app.utils.database import get_db, get_mongo_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.get("/history")
async def get_history(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    crop_rows = (
        await db.execute(select(CropPrediction).where(CropPrediction.user_id == current_user.id).order_by(desc(CropPrediction.created_at)).limit(30))
    ).scalars().all()
    listings = (
        await db.execute(select(MarketplaceListing).where(MarketplaceListing.seller_id == current_user.id).order_by(desc(MarketplaceListing.created_at)).limit(30))
    ).scalars().all()
    weather_rows = (
        await db.execute(select(WeatherRecord).order_by(desc(WeatherRecord.recorded_at)).limit(30))
    ).scalars().all()

    mongo = get_mongo_db()
    disease_cursor = mongo["disease_reports"].find({"user_id": current_user.id}).sort("created_at", -1).limit(30)
    disease_reports = []
    async for row in disease_cursor:
        row["_id"] = str(row["_id"])
        disease_reports.append(row)

    return api_response(
        data={
            "crop_predictions": [
                {
                    "id": r.id,
                    "input_data": r.input_data,
                    "recommended_crops": r.recommended_crops,
                    "confidence_scores": r.confidence_scores,
                    "created_at": r.created_at,
                }
                for r in crop_rows
            ],
            "disease_reports": disease_reports,
            "weather_records": [
                {
                    "id": w.id,
                    "location": w.location,
                    "risk_level": w.risk_level,
                    "risk_score": w.risk_score,
                    "recorded_at": w.recorded_at,
                }
                for w in weather_rows
            ],
            "marketplace_listings": [
                {
                    "id": l.id,
                    "crop_name": l.crop_name,
                    "quantity": l.quantity,
                    "price": l.price,
                    "location": l.location,
                    "status": l.status,
                    "created_at": l.created_at,
                }
                for l in listings
            ],
        },
        message="History fetched",
    )
