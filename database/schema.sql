CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    state VARCHAR(100) NOT NULL,
    district VARCHAR(100) NOT NULL,
    preferred_language VARCHAR(50) DEFAULT 'en',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS farm_profiles (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    farm_size FLOAT NOT NULL,
    soil_type VARCHAR(100),
    irrigation_type VARCHAR(100),
    primary_crops TEXT,
    location_lat FLOAT,
    location_lng FLOAT
);

CREATE TABLE IF NOT EXISTS soil_data (
    id SERIAL PRIMARY KEY,
    farm_id INTEGER NOT NULL REFERENCES farm_profiles(id) ON DELETE CASCADE,
    n FLOAT NOT NULL,
    p FLOAT NOT NULL,
    k FLOAT NOT NULL,
    ph FLOAT NOT NULL,
    moisture FLOAT NOT NULL,
    organic_carbon FLOAT NOT NULL,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS crop_predictions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    input_data JSONB NOT NULL,
    recommended_crops JSONB NOT NULL,
    confidence_scores JSONB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS weather_records (
    id SERIAL PRIMARY KEY,
    location VARCHAR(255) NOT NULL,
    forecast_data JSONB NOT NULL,
    risk_level VARCHAR(20) NOT NULL,
    risk_score FLOAT NOT NULL,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS marketplace_listings (
    id SERIAL PRIMARY KEY,
    seller_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    crop_name VARCHAR(120) NOT NULL,
    quantity FLOAT NOT NULL,
    price FLOAT NOT NULL,
    location VARCHAR(150) NOT NULL,
    image_url VARCHAR(500),
    status VARCHAR(30) DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- MongoDB collections (create implicitly on first insert):
-- disease_reports: id, user_id, image_url, disease_name, confidence, treatment, created_at
-- chat_history: id, user_id, message, response, language, timestamp
