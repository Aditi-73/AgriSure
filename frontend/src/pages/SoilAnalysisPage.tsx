import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';
import { PolarAngleAxis, PolarGrid, Radar, RadarChart, ResponsiveContainer } from 'recharts';

import { api } from '../services/api';

export const SoilAnalysisPage = () => {
  const [result, setResult] = useState<any>(null);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const payload = Object.fromEntries(new FormData(e.currentTarget).entries());
    try {
      const res = await api.post('/api/soil/analyze', payload);
      setResult(res.data.data);
    } catch {
      toast.error('Soil analysis failed');
    }
  };

  const chartData = [
    { key: 'N', value: Number((result?.soil_health_score || 0) * 0.85) },
    { key: 'P', value: Number((result?.soil_health_score || 0) * 0.75) },
    { key: 'K', value: Number((result?.soil_health_score || 0) * 0.8) },
    { key: 'OC', value: Number((result?.soil_health_score || 0) * 0.6) },
    { key: 'pH', value: Number((result?.soil_health_score || 0) * 0.9) },
  ];

  return (
    <div className="grid gap-6 lg:grid-cols-2">
      <form className="card grid gap-3 p-5" onSubmit={onSubmit}>
        <h2 className="font-serif text-2xl text-field">Soil Health Analysis</h2>
        {['n', 'p', 'k', 'ph', 'moisture', 'organic_carbon'].map((field) => <input key={field} className="input" name={field} type="number" step="0.1" placeholder={field.toUpperCase()} required />)}
        <button className="btn-primary">Analyze Soil</button>
      </form>

      {result && (
        <div className="card p-5">
          <h3 className="font-serif text-2xl text-field">Soil Dashboard</h3>
          <p className="text-sm">Health Score: <b>{result.soil_health_score}</b> ({result.health_category})</p>
          <div className="h-56">
            <ResponsiveContainer>
              <RadarChart data={chartData}><PolarGrid /><PolarAngleAxis dataKey="key" /><Radar dataKey="value" fill="#2F7D9A" fillOpacity={0.5} /></RadarChart>
            </ResponsiveContainer>
          </div>
          <p className="text-sm mt-2"><b>Deficiencies:</b> {(result.deficiencies || []).join(', ') || 'None'}</p>
        </div>
      )}
    </div>
  );
};
