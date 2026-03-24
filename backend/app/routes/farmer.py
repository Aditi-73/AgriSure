from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import FarmProfile, User
from app.models.schemas import FarmProfileIn
from app.utils.database import get_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.get("/profile")
async def get_profile(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    result = await db.execute(select(FarmProfile).where(FarmProfile.user_id == current_user.id))
    profile = result.scalar_one_or_none()

    profile_data = None
    if profile:
        profile_data = {
            "farm_size": profile.farm_size,
            "soil_type": profile.soil_type,
            "irrigation_type": profile.irrigation_type,
            "primary_crops": profile.primary_crops,
            "location_lat": profile.location_lat,
            "location_lng": profile.location_lng,
        }

    return api_response(
        data={
            "user": {
                "id": current_user.id,
                "name": current_user.name,
                "email": current_user.email,
                "state": current_user.state,
                "district": current_user.district,
                "preferred_language": current_user.preferred_language,
            },
            "farm_profile": profile_data,
        },
        message="Profile fetched",
    )


@router.put("/profile")
async def update_profile(
    payload: FarmProfileIn,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    result = await db.execute(select(FarmProfile).where(FarmProfile.user_id == current_user.id))
    profile = result.scalar_one_or_none()

    if not profile:
        profile = FarmProfile(user_id=current_user.id)
        db.add(profile)

    profile.farm_size = payload.farm_size
    profile.soil_type = payload.soil_type
    profile.irrigation_type = payload.irrigation_type
    profile.primary_crops = payload.primary_crops
    profile.location_lat = payload.location_lat
    profile.location_lng = payload.location_lng

    await db.commit()

    return api_response(data={"updated": True}, message="Farm profile updated")
