from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import CropPrediction, User
from app.models.schemas import CropRecommendationInput
from app.services.advisory_service import build_advisory
from app.services.ml_service import model_registry
from app.utils.database import get_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.post("/recommend")
async def recommend_crop(
    payload: CropRecommendationInput,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    features = [
        payload.n,
        payload.p,
        payload.k,
        payload.temperature,
        payload.humidity,
        payload.rainfall,
        payload.ph,
    ]

    result = model_registry.predict_crop(features)
    top_crop = result["recommendations"][0]["crop"]
    advisory = build_advisory(top_crop, payload.season, "Medium")

    db_entry = CropPrediction(
        user_id=current_user.id,
        input_data=payload.model_dump(),
        recommended_crops={"top_3": [r["crop"] for r in result["recommendations"]]},
        confidence_scores={r["crop"]: r["confidence"] for r in result["recommendations"]},
    )
    db.add(db_entry)
    await db.commit()

    return api_response(
        data={
            "top_recommendations": result["recommendations"],
            "reasoning": "Model matched nutrient profile, climate compatibility, and seasonal suitability.",
            "smart_advisory": advisory,
        },
        message="Crop recommendations generated",
    )
