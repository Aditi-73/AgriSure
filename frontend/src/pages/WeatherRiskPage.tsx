import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';
import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';

import { api } from '../services/api';

export const WeatherRiskPage = () => {
  const [timeline, setTimeline] = useState<any[]>([]);
  const [summary, setSummary] = useState<any>(null);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const payload = {
      lat: Number(f.get('lat')),
      lng: Number(f.get('lng')),
      crop: String(f.get('crop')),
      soil_n: Number(f.get('soil_n')),
      soil_p: Number(f.get('soil_p')),
      soil_k: Number(f.get('soil_k')),
    };

    try {
      const [riskRes, forecastRes] = await Promise.all([
        api.get('/api/weather/risk', { params: payload }),
        api.get('/api/weather/forecast', { params: { lat: payload.lat, lng: payload.lng } }),
      ]);
      const risk = riskRes.data.data;
      const forecast = forecastRes.data.data.daily;
      setSummary(risk);
      setTimeline(
        risk.timeline.map((r: any, i: number) => ({ day: i + 1, risk: r.risk_score * 100, rain: forecast[i]?.rain || 0 })),
      );
    } catch {
      toast.error('Unable to compute weather risk');
    }
  };

  return (
    <div className="space-y-6">
      <form className="card grid gap-3 p-5 md:grid-cols-3" onSubmit={onSubmit}>
        <input className="input" name="lat" type="number" step="0.0001" placeholder="Latitude" required />
        <input className="input" name="lng" type="number" step="0.0001" placeholder="Longitude" required />
        <input className="input" name="crop" placeholder="Crop" required />
        <input className="input" name="soil_n" type="number" placeholder="Soil N" defaultValue={40} required />
        <input className="input" name="soil_p" type="number" placeholder="Soil P" defaultValue={20} required />
        <input className="input" name="soil_k" type="number" placeholder="Soil K" defaultValue={20} required />
        <button className="btn-primary md:col-span-3">Predict Risk</button>
      </form>

      {summary && (
        <div className="card p-5">
          <h3 className="font-serif text-2xl text-field">Current Risk: {summary.risk_level} ({(summary.risk_score * 100).toFixed(1)}%)</h3>
          <div className="h-64 mt-3">
            <ResponsiveContainer>
              <LineChart data={timeline}><XAxis dataKey="day" /><YAxis /><Tooltip /><Line type="monotone" dataKey="risk" stroke="#2E5A2E" strokeWidth={3} /><Line type="monotone" dataKey="rain" stroke="#2F7D9A" /></LineChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}
    </div>
  );
};
