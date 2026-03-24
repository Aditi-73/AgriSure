from datetime import datetime

from langchain_core.messages import HumanMessage, SystemMessage

from app.utils.config import settings

try:
    from googletrans import Translator
except Exception:  # pragma: no cover
    Translator = None

try:
    from langchain_openai import ChatOpenAI
except Exception:  # pragma: no cover
    ChatOpenAI = None


def _translate(text: str, dest_language: str) -> str:
    if dest_language == "en" or Translator is None:
        return text
    translator = Translator()
    return translator.translate(text, dest=dest_language).text


async def generate_chat_reply(question: str, language: str) -> str:
    system_prompt = (
        "You are AGRISURE agricultural assistant for Indian farmers. "
        "Provide practical, safe, and concise advice on crops, weather, soil, diseases, marketplace, and farm products."
    )

    if settings.openai_api_key and ChatOpenAI is not None:
        llm = ChatOpenAI(model="gpt-4o-mini", api_key=settings.openai_api_key, temperature=0.2)
        result = await llm.ainvoke([SystemMessage(content=system_prompt), HumanMessage(content=question)])
        answer = result.content if isinstance(result.content, str) else str(result.content)
    else:
        answer = (
            "Focus on soil testing, weather-aware irrigation, and weekly pest scouting. "
            "Share your crop and district for a more specific action plan."
        )

    return _translate(answer, language)


def format_chat_record(user_id: int, message: str, response: str, language: str) -> dict:
    return {
        "user_id": user_id,
        "message": message,
        "response": response,
        "language": language,
        "timestamp": datetime.utcnow(),
    }
