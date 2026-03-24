import { useEffect, useState } from 'react';

import { api } from '../services/api';

export const HistoryPage = () => {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    const load = async () => {
      const res = await api.get('/api/history');
      setData(res.data.data);
    };
    load();
  }, []);

  return (
    <div className="space-y-6">
      <div className="card p-5"><h2 className="font-serif text-3xl text-field">Farm Activity History</h2></div>
      <div className="grid gap-4 md:grid-cols-3">
        <div className="card p-4"><h3 className="font-semibold">Crop Predictions</h3><p className="text-2xl font-bold text-field">{data?.crop_predictions?.length || 0}</p></div>
        <div className="card p-4"><h3 className="font-semibold">Disease Reports</h3><p className="text-2xl font-bold text-field">{data?.disease_reports?.length || 0}</p></div>
        <div className="card p-4"><h3 className="font-semibold">Market Listings</h3><p className="text-2xl font-bold text-field">{data?.marketplace_listings?.length || 0}</p></div>
      </div>
      <div className="card p-5">
        <h3 className="font-semibold text-field">Recent Crop Predictions</h3>
        <div className="mt-3 space-y-2">
          {(data?.crop_predictions || []).slice(0, 5).map((r: any) => (
            <div key={r.id} className="rounded-lg bg-white p-3 text-sm">{JSON.stringify(r.recommended_crops)}</div>
          ))}
        </div>
      </div>
    </div>
  );
};
