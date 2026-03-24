from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.db_models import User
from app.models.schemas import UserLogin, UserRegister
from app.utils.database import get_db
from app.utils.response import api_response
from app.utils.security import create_access_token, hash_password, verify_password

router = APIRouter()


@router.post("/register")
async def register(payload: UserRegister, db: AsyncSession = Depends(get_db)) -> dict:
    existing = await db.execute(select(User).where(User.email == payload.email))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        name=payload.name,
        email=payload.email,
        password_hash=hash_password(payload.password),
        phone=payload.phone,
        state=payload.state,
        district=payload.district,
        preferred_language=payload.preferred_language,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    return api_response(data={"id": user.id, "email": user.email}, message="User registered successfully")


@router.post("/login")
async def login(payload: UserLogin, db: AsyncSession = Depends(get_db)) -> dict:
    result = await db.execute(select(User).where(User.email == payload.email))
    user = result.scalar_one_or_none()

    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token(str(user.id))
    return api_response(
        data={"access_token": token, "token_type": "bearer", "user": {"id": user.id, "name": user.name}},
        message="Login successful",
    )
