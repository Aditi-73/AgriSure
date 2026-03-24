from typing import Any

import httpx

from app.utils.config import settings


async def get_weather_forecast(lat: float, lng: float) -> dict[str, Any]:
    if not settings.openweather_api_key:
        # Offline fallback forecast for local development.
        return {
            "daily": [
                {"day": i + 1, "temp": 29 - (i % 3), "humidity": 65 + i, "rain": 10 + i * 2}
                for i in range(7)
            ]
        }

    url = f"{settings.openweather_base_url}/forecast"
    params = {"lat": lat, "lon": lng, "appid": settings.openweather_api_key, "units": "metric"}
    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        payload = response.json()

    daily = []
    for item in payload.get("list", [])[:7]:
        daily.append(
            {
                "timestamp": item.get("dt_txt"),
                "temp": item.get("main", {}).get("temp"),
                "humidity": item.get("main", {}).get("humidity"),
                "rain": item.get("rain", {}).get("3h", 0),
                "wind": item.get("wind", {}).get("speed", 0),
            }
        )
    return {"daily": daily}
