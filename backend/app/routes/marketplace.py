from fastapi import APIRouter, Depends, Query
from sqlalchemy import and_, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import MarketplaceListing, User
from app.models.schemas import MarketplaceListingIn
from app.utils.database import get_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.get("/listings")
async def get_listings(
    crop_name: str | None = Query(None),
    location: str | None = Query(None),
    min_price: float | None = Query(None),
    max_price: float | None = Query(None),
    db: AsyncSession = Depends(get_db),
) -> dict:
    stmt = select(MarketplaceListing).where(MarketplaceListing.status == "active")

    filters = []
    if crop_name:
        filters.append(MarketplaceListing.crop_name.ilike(f"%{crop_name}%"))
    if location:
        filters.append(MarketplaceListing.location.ilike(f"%{location}%"))
    if min_price is not None:
        filters.append(MarketplaceListing.price >= min_price)
    if max_price is not None:
        filters.append(MarketplaceListing.price <= max_price)
    if filters:
        stmt = stmt.where(and_(*filters))

    rows = (await db.execute(stmt.order_by(MarketplaceListing.created_at.desc()))).scalars().all()

    listings = [
        {
            "id": r.id,
            "seller_id": r.seller_id,
            "crop_name": r.crop_name,
            "quantity": r.quantity,
            "price": r.price,
            "location": r.location,
            "image_url": r.image_url,
            "status": r.status,
            "created_at": r.created_at,
        }
        for r in rows
    ]

    export_advice = [
        {"crop": "Basmati Rice", "demand_markets": ["UAE", "Saudi Arabia", "UK"]},
        {"crop": "Mango", "demand_markets": ["UAE", "Qatar", "Singapore"]},
        {"crop": "Spices", "demand_markets": ["USA", "Germany", "Canada"]},
    ]

    products = [
        {"name": "Urea 46%", "category": "fertilizers", "price": 266},
        {"name": "DAP", "category": "fertilizers", "price": 1350},
        {"name": "Neem Based Pesticide", "category": "chemicals", "price": 540},
        {"name": "Hybrid Maize Seed", "category": "seeds", "price": 380},
        {"name": "Knapsack Sprayer", "category": "tools", "price": 2150},
    ]

    return api_response(
        data={"listings": listings, "export_advice": export_advice, "product_shop": products},
        message="Marketplace listings fetched",
    )


@router.post("/listings")
async def create_listing(
    payload: MarketplaceListingIn,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    listing = MarketplaceListing(
        seller_id=current_user.id,
        crop_name=payload.crop_name,
        quantity=payload.quantity,
        price=payload.price,
        location=payload.location,
        image_url=payload.image_url,
    )
    db.add(listing)
    await db.commit()
    await db.refresh(listing)

    return api_response(data={"id": listing.id}, message="Listing created")


@router.delete("/listings/{listing_id}")
async def delete_listing(
    listing_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    stmt = delete(MarketplaceListing).where(
        MarketplaceListing.id == listing_id,
        MarketplaceListing.seller_id == current_user.id,
    )
    result = await db.execute(stmt)
    await db.commit()

    deleted = result.rowcount > 0
    return api_response(data={"deleted": deleted}, message="Listing removed" if deleted else "Listing not found")
