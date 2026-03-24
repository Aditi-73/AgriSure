import { useEffect, useState } from 'react';
import { Bar, BarChart, ResponsiveContainer, XAxis, YAxis } from 'recharts';

import { Loader } from '../components/Loader';
import { api } from '../services/api';

export const DashboardPage = () => {
  const [loading, setLoading] = useState(true);
  const [profile, setProfile] = useState<any>(null);

  useEffect(() => {
    const run = async () => {
      try {
        const res = await api.get('/api/farmer/profile');
        setProfile(res.data.data);
      } finally {
        setLoading(false);
      }
    };
    run();
  }, []);

  if (loading) return <Loader label="Loading dashboard" />;

  const chartData = [
    { name: 'Soil', value: 76 },
    { name: 'Disease', value: 82 },
    { name: 'Weather', value: 61 },
    { name: 'Market', value: 88 },
  ];

  return (
    <div className="space-y-6">
      <div className="card p-6">
        <h1 className="font-serif text-3xl text-field">Welcome, {profile?.user?.name || 'Farmer'}</h1>
        <p className="mt-2 text-sm text-slate-700">State: {profile?.user?.state || '-'} | District: {profile?.user?.district || '-'}</p>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        <div className="card p-4"><p className="text-sm">Farm Size</p><h3 className="text-2xl font-bold text-field">{profile?.farm_profile?.farm_size || '0'} acres</h3></div>
        <div className="card p-4"><p className="text-sm">Primary Crops</p><h3 className="text-2xl font-bold text-field">{profile?.farm_profile?.primary_crops || 'Not set'}</h3></div>
        <div className="card p-4"><p className="text-sm">Irrigation</p><h3 className="text-2xl font-bold text-field">{profile?.farm_profile?.irrigation_type || 'Not set'}</h3></div>
      </div>
      <div className="card p-6">
        <h2 className="mb-4 font-serif text-2xl text-field">Farm Health Snapshot</h2>
        <div className="h-64">
          <ResponsiveContainer>
            <BarChart data={chartData}><XAxis dataKey="name" /><YAxis /><Bar dataKey="value" fill="#2E5A2E" radius={[8, 8, 0, 0]} /></BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};
