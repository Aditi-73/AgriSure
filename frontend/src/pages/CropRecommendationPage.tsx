import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';
import { Cell, Pie, PieChart, ResponsiveContainer, Tooltip } from 'recharts';

import { Loader } from '../components/Loader';
import { api } from '../services/api';
import { CropRecommendation } from '../utils/types';

export const CropRecommendationPage = () => {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState<CropRecommendation[]>([]);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const payload = Object.fromEntries(f.entries());
    setLoading(true);
    try {
      const res = await api.post('/api/crop/recommend', payload);
      setResults(res.data.data.top_recommendations);
    } catch {
      toast.error('Unable to generate recommendation');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid gap-6 lg:grid-cols-2">
      <form className="card grid gap-3 p-5" onSubmit={onSubmit}>
        <h2 className="font-serif text-2xl text-field">Crop Recommendation</h2>
        {['n', 'p', 'k', 'temperature', 'humidity', 'rainfall', 'ph'].map((field) => <input key={field} name={field} className="input" required placeholder={field.toUpperCase()} type="number" step="0.1" />)}
        <input className="input" name="season" required placeholder="Season" />
        <input className="input" name="state" required placeholder="State" />
        <button className="btn-primary" disabled={loading}>{loading ? 'Analyzing...' : 'Recommend Crops'}</button>
      </form>

      <div className="space-y-4">
        {loading && <Loader label="Running model" />}
        {results.length > 0 && (
          <div className="card p-5">
            <h3 className="mb-4 font-serif text-2xl text-field">Top 3 Crops</h3>
            <div className="h-52">
              <ResponsiveContainer>
                <PieChart>
                  <Pie data={results.map((r) => ({ name: r.crop, value: r.confidence * 100 }))} dataKey="value" nameKey="name" outerRadius={80}>
                    {results.map((_, i) => <Cell key={i} fill={['#2E5A2E', '#B1842E', '#2F7D9A'][i]} />)}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            </div>
            <div className="grid gap-2">
              {results.map((item) => (
                <div key={item.crop} className="rounded-xl bg-white p-3 shadow">
                  <p className="font-semibold">{item.crop} ({(item.confidence * 100).toFixed(1)}%)</p>
                  <p className="text-sm">Yield: {item.expected_yield}</p>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
