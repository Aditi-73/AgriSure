# AGRISURE

AGRISURE is an AI-powered smart farming platform for Indian farmers, designed as a full-stack production-style project with crop recommendation, plant disease detection, weather risk analytics, soil analysis, advisory, marketplace, multilingual chatbot, and complete user history.

## Features

- AI crop recommendation (Top 3 crops with confidence and reasoning)
- Plant disease detection with image upload and highlighted affected regions
- Weather-based crop risk prediction with timeline
- Soil health analysis dashboard
- Smart farming advisory (fertilizer, irrigation, pest control)
- Farmer marketplace (buy/sell flow with listing filters)
- Export advice section
- Agricultural product shop module
- Multilingual AI chatbot with session history
- JWT auth and protected frontend routes
- Responsive mobile-first UI

No micro-loan, financial lending, or credit scoring feature is included.

## Tech Stack

### Frontend
- React + TypeScript + Vite
- Tailwind CSS
- Recharts
- Axios

### Backend
- FastAPI (REST)
- SQLAlchemy (PostgreSQL)
- Motor (MongoDB)
- JWT authentication

### ML
- RandomForest-style crop recommendation artifact (`.pkl`)
- XGBoost-style risk prediction artifact (`.pkl`)
- CNN disease model path (`.h5`) scaffolded for PlantVillage deployment
- LangChain integration for chatbot pipeline

### Database
- PostgreSQL: users, farm profiles, soil data, crop predictions, weather records, marketplace listings
- MongoDB: disease reports, chat history

## Project Structure

```text
agrisure/
├── frontend/
├── backend/
├── ml_models/
├── database/
├── docker-compose.yml
└── README.md
```

## Environment Variables

### Backend (`backend/.env`)
Copy `backend/.env.example` and update values:

```env
APP_NAME=AGRISURE API
APP_ENV=development
DEBUG=true
POSTGRES_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/agrisure
MONGODB_URL=mongodb://localhost:27017
MONGODB_DB_NAME=agrisure
JWT_SECRET_KEY=replace-with-secure-secret
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=1440
OPENWEATHER_API_KEY=your-openweather-key
OPENWEATHER_BASE_URL=https://api.openweathermap.org/data/2.5
OPENAI_API_KEY=your-openai-key
MODEL_CROP_PATH=ml_models/crop_recommendation/crop_rf.pkl
MODEL_RISK_PATH=ml_models/risk_prediction/risk_xgb.pkl
MODEL_DISEASE_PATH=ml_models/disease_detection/disease_cnn.h5
FRONTEND_ORIGIN=http://localhost:5173
```

### Frontend (`frontend/.env`)
Copy `frontend/.env.example`:

```env
VITE_API_BASE_URL=http://localhost:8000
```

## Local Setup

## 1. Generate ML Artifacts
From workspace parent where virtual env was configured:

```bash
python AgriSure/ml_models/generate_artifacts.py
```

This creates:
- `ml_models/crop_recommendation/crop_rf.pkl`
- `ml_models/risk_prediction/risk_xgb.pkl`
- `ml_models/disease_detection/disease_cnn.h5` (placeholder path for trained CNN weights)

## 2. Start Databases (Docker)

```bash
docker compose up -d postgres mongodb
```

## 3. Run Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload --port 8000
```

## 4. Run Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Frontend: `http://localhost:5173`
Backend: `http://localhost:8000`

## 5. Optional Full Stack with Docker Compose

```bash
docker compose up --build
```

## API Endpoints

- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/farmer/profile`
- `PUT /api/farmer/profile`
- `POST /api/crop/recommend`
- `POST /api/disease/detect`
- `POST /api/soil/analyze`
- `GET /api/weather/risk`
- `GET /api/weather/forecast`
- `GET /api/marketplace/listings`
- `POST /api/marketplace/listings`
- `DELETE /api/marketplace/listings/{id}`
- `POST /api/chatbot/message`
- `GET /api/chatbot/history`
- `GET /api/history`

All successful and error responses use:

```json
{
  "status": "success | error",
  "data": {},
  "message": "text"
}
```

## Deployment Notes

### Frontend (Vercel)
- Configure project root as `frontend`
- Add `VITE_API_BASE_URL` in Vercel env vars

### Backend (AWS EC2 / Railway)
- Deploy from `backend`
- Set all backend env vars
- Attach PostgreSQL and MongoDB instances
- Ensure `ml_models` artifacts are available at configured paths

## Model Replacement for Production

- Replace `ml_models/crop_recommendation/crop_rf.pkl` with trained RandomForest model.
- Replace `ml_models/risk_prediction/risk_xgb.pkl` with trained XGBoost model.
- Replace `ml_models/disease_detection/disease_cnn.h5` with trained PlantVillage CNN weights.

The backend loads model files on startup through `app/services/ml_service.py`.
