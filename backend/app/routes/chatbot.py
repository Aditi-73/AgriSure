from fastapi import APIRouter, Depends

from app.models.db_models import User
from app.models.schemas import ChatMessageIn
from app.services.chatbot_service import format_chat_record, generate_chat_reply
from app.utils.database import get_mongo_db
from app.utils.dependencies import get_current_user
from app.utils.response import api_response

router = APIRouter()


@router.post("/message")
async def chatbot_message(payload: ChatMessageIn, current_user: User = Depends(get_current_user)) -> dict:
    reply = await generate_chat_reply(payload.message, payload.language)

    mongo = get_mongo_db()
    record = format_chat_record(current_user.id, payload.message, reply, payload.language)
    await mongo["chat_history"].insert_one(record)

    return api_response(data={"response": reply, "language": payload.language}, message="Chatbot response generated")


@router.get("/history")
async def chatbot_history(current_user: User = Depends(get_current_user)) -> dict:
    mongo = get_mongo_db()
    cursor = mongo["chat_history"].find({"user_id": current_user.id}).sort("timestamp", -1).limit(50)
    history = []
    async for item in cursor:
        item["_id"] = str(item["_id"])
        history.append(item)

    return api_response(data={"history": history}, message="Chat history fetched")
