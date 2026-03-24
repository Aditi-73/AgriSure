import { Toaster } from 'react-hot-toast';
import { Navigate, Route, Routes } from 'react-router-dom';

import { AppShell } from './components/AppShell';
import { ProtectedRoute } from './components/ProtectedRoute';
import { ChatbotPage } from './pages/ChatbotPage';
import { CropRecommendationPage } from './pages/CropRecommendationPage';
import { DashboardPage } from './pages/DashboardPage';
import { DiseaseDetectionPage } from './pages/DiseaseDetectionPage';
import { HistoryPage } from './pages/HistoryPage';
import { LandingPage } from './pages/LandingPage';
import { LoginPage } from './pages/LoginPage';
import { MarketplacePage } from './pages/MarketplacePage';
import { ProductShopPage } from './pages/ProductShopPage';
import { RegisterPage } from './pages/RegisterPage';
import { SmartAdvisoryPage } from './pages/SmartAdvisoryPage';
import { SoilAnalysisPage } from './pages/SoilAnalysisPage';
import { WeatherRiskPage } from './pages/WeatherRiskPage';

function App() {
  return (
    <>
      <Toaster position="top-right" />
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />

        <Route element={<ProtectedRoute />}>
          <Route path="/app" element={<AppShell />}>
            <Route index element={<Navigate to="dashboard" replace />} />
            <Route path="dashboard" element={<DashboardPage />} />
            <Route path="crop-recommendation" element={<CropRecommendationPage />} />
            <Route path="disease-detection" element={<DiseaseDetectionPage />} />
            <Route path="soil-analysis" element={<SoilAnalysisPage />} />
            <Route path="weather-risk" element={<WeatherRiskPage />} />
            <Route path="smart-advisory" element={<SmartAdvisoryPage />} />
            <Route path="marketplace" element={<MarketplacePage />} />
            <Route path="product-shop" element={<ProductShopPage />} />
            <Route path="chatbot" element={<ChatbotPage />} />
            <Route path="history" element={<HistoryPage />} />
          </Route>
        </Route>
      </Routes>
    </>
  );
}

export default App;
