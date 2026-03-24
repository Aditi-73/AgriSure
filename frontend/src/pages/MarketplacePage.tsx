import { FormEvent, useEffect, useState } from 'react';
import toast from 'react-hot-toast';

import { api } from '../services/api';

export const MarketplacePage = () => {
  const [listings, setListings] = useState<any[]>([]);
  const [exportAdvice, setExportAdvice] = useState<any[]>([]);

  const load = async () => {
    const res = await api.get('/api/marketplace/listings');
    setListings(res.data.data.listings);
    setExportAdvice(res.data.data.export_advice);
  };

  useEffect(() => {
    load();
  }, []);

  const createListing = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const payload = Object.fromEntries(new FormData(e.currentTarget).entries());
    try {
      await api.post('/api/marketplace/listings', payload);
      toast.success('Listing added');
      e.currentTarget.reset();
      load();
    } catch {
      toast.error('Unable to create listing');
    }
  };

  return (
    <div className="space-y-6">
      <form className="card grid gap-3 p-5 md:grid-cols-5" onSubmit={createListing}>
        <input className="input" name="crop_name" placeholder="Crop Name" required />
        <input className="input" name="quantity" type="number" placeholder="Quantity" required />
        <input className="input" name="price" type="number" placeholder="Price" required />
        <input className="input" name="location" placeholder="Location" required />
        <input className="input" name="image_url" placeholder="Image URL" />
        <button className="btn-primary md:col-span-5">Sell Crop</button>
      </form>

      <div className="grid gap-4 md:grid-cols-3">
        {listings.map((item) => (
          <article key={item.id} className="card p-4">
            <h3 className="text-lg font-bold text-field">{item.crop_name}</h3>
            <p className="text-sm">Qty: {item.quantity}</p>
            <p className="text-sm">Price: Rs.{item.price}</p>
            <p className="text-sm">Location: {item.location}</p>
          </article>
        ))}
      </div>

      <div className="card p-5">
        <h3 className="font-serif text-2xl text-field">Export Advice</h3>
        <div className="mt-3 grid gap-3 md:grid-cols-3">
          {exportAdvice.map((ex) => <div key={ex.crop} className="rounded-xl bg-white p-3 text-sm"><b>{ex.crop}</b><p>{ex.demand_markets.join(', ')}</p></div>)}
        </div>
      </div>
    </div>
  );
};
