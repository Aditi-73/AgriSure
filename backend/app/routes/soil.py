from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import FarmProfile, SoilData, User
from app.models.schemas import SoilAnalysisInput
from app.services.soil_service import analyze_soil
from app.utils.database import get_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.post("/analyze")
async def soil_analyze(
    payload: SoilAnalysisInput,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    farm = await db.execute(select(FarmProfile).where(FarmProfile.user_id == current_user.id))
    farm_profile = farm.scalar_one_or_none()

    if farm_profile:
        soil_row = SoilData(
            farm_id=farm_profile.id,
            n=payload.n,
            p=payload.p,
            k=payload.k,
            ph=payload.ph,
            moisture=payload.moisture,
            organic_carbon=payload.organic_carbon,
        )
        db.add(soil_row)
        await db.commit()

    analysis = analyze_soil(payload.model_dump())
    return api_response(data=analysis, message="Soil health analysis complete")
