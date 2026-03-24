import json
import os
import tempfile
import time

import requests
from PIL import Image

base = "http://127.0.0.1:8000"
results = []


def rec(name, ok, status=None, detail=""):
    results.append({"endpoint": name, "pass": ok, "status_code": status, "detail": detail})


email = f"smoke_{int(time.time())}@test.com"
password = "TestPass123!"

try:
    r = requests.post(
        base + "/api/auth/register",
        json={
            "name": "Smoke User",
            "email": email,
            "password": password,
            "phone": "9999999999",
            "state": "Karnataka",
            "district": "Bengaluru",
            "preferred_language": "en",
        },
        timeout=20,
    )
    rec("POST /api/auth/register", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("POST /api/auth/register", False, None, str(e))

TOKEN = None
try:
    r = requests.post(base + "/api/auth/login", json={"email": email, "password": password}, timeout=20)
    ok = r.status_code == 200
    if ok:
        TOKEN = r.json().get("data", {}).get("access_token")
    rec("POST /api/auth/login", ok, r.status_code, r.text[:200])
except Exception as e:
    rec("POST /api/auth/login", False, None, str(e))

headers = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}

calls = [
    ("GET /api/farmer/profile", lambda: requests.get(base + "/api/farmer/profile", headers=headers, timeout=20)),
    (
        "PUT /api/farmer/profile",
        lambda: requests.put(
            base + "/api/farmer/profile",
            headers=headers,
            json={
                "farm_size": 4.5,
                "soil_type": "loamy",
                "irrigation_type": "drip",
                "primary_crops": "rice,wheat",
                "location_lat": 12.97,
                "location_lng": 77.59,
            },
            timeout=20,
        ),
    ),
    (
        "POST /api/crop/recommend",
        lambda: requests.post(
            base + "/api/crop/recommend",
            headers=headers,
            json={
                "n": 80,
                "p": 40,
                "k": 40,
                "temperature": 28,
                "humidity": 70,
                "rainfall": 120,
                "ph": 6.8,
                "season": "kharif",
                "state": "Karnataka",
            },
            timeout=20,
        ),
    ),
    (
        "POST /api/soil/analyze",
        lambda: requests.post(
            base + "/api/soil/analyze",
            headers=headers,
            json={"n": 35, "p": 18, "k": 22, "ph": 6.4, "moisture": 31, "organic_carbon": 0.45},
            timeout=20,
        ),
    ),
    (
        "GET /api/weather/forecast",
        lambda: requests.get(base + "/api/weather/forecast", headers=headers, params={"lat": 12.97, "lng": 77.59}, timeout=20),
    ),
    (
        "GET /api/weather/risk",
        lambda: requests.get(
            base + "/api/weather/risk",
            headers=headers,
            params={"lat": 12.97, "lng": 77.59, "crop": "rice", "soil_n": 40, "soil_p": 20, "soil_k": 20},
            timeout=20,
        ),
    ),
    ("GET /api/marketplace/listings", lambda: requests.get(base + "/api/marketplace/listings", timeout=20)),
]

for name, fn in calls:
    try:
        r = fn()
        rec(name, r.status_code == 200, r.status_code, r.text[:200])
    except Exception as e:
        rec(name, False, None, str(e))

listing_id = None
try:
    r = requests.post(
        base + "/api/marketplace/listings",
        headers=headers,
        json={"crop_name": "Rice", "quantity": 120, "price": 2400, "location": "Bengaluru", "image_url": ""},
        timeout=20,
    )
    ok = r.status_code == 200
    if ok:
        listing_id = r.json().get("data", {}).get("id")
    rec("POST /api/marketplace/listings", ok, r.status_code, r.text[:200])
except Exception as e:
    rec("POST /api/marketplace/listings", False, None, str(e))

try:
    if listing_id is None:
        raise RuntimeError("listing id not available")
    r = requests.delete(base + f"/api/marketplace/listings/{listing_id}", headers=headers, timeout=20)
    rec("DELETE /api/marketplace/listings/{id}", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("DELETE /api/marketplace/listings/{id}", False, None, str(e))

try:
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    img = Image.new("RGB", (224, 224), (120, 180, 90))
    img.save(tmp.name)
    with open(tmp.name, "rb") as f:
        r = requests.post(base + "/api/disease/detect", headers=headers, files={"file": ("leaf.jpg", f, "image/jpeg")}, timeout=25)
    rec("POST /api/disease/detect", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("POST /api/disease/detect", False, None, str(e))
finally:
    try:
        os.unlink(tmp.name)
    except Exception:
        pass

try:
    r = requests.post(
        base + "/api/chatbot/message",
        headers=headers,
        json={"message": "Best fertilizer for rice?", "language": "en"},
        timeout=25,
    )
    rec("POST /api/chatbot/message", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("POST /api/chatbot/message", False, None, str(e))

try:
    r = requests.get(base + "/api/chatbot/history", headers=headers, timeout=25)
    rec("GET /api/chatbot/history", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("GET /api/chatbot/history", False, None, str(e))

try:
    r = requests.get(base + "/api/history", headers=headers, timeout=25)
    rec("GET /api/history", r.status_code == 200, r.status_code, r.text[:200])
except Exception as e:
    rec("GET /api/history", False, None, str(e))

print(json.dumps(results, indent=2))
print("PASS", sum(1 for x in results if x["pass"]), "/", len(results))
