import { useEffect, useState } from 'react';

import { api } from '../services/api';

export const ProductShopPage = () => {
  const [products, setProducts] = useState<any[]>([]);

  useEffect(() => {
    const load = async () => {
      const res = await api.get('/api/marketplace/listings');
      setProducts(res.data.data.product_shop || []);
    };
    load();
  }, []);

  return (
    <div className="space-y-6">
      <div className="card p-5">
        <h2 className="font-serif text-3xl text-field">Agricultural Product Shop</h2>
      </div>
      <div className="grid gap-4 md:grid-cols-3">
        {products.map((p) => (
          <div key={p.name} className="card p-4">
            <p className="text-xs uppercase text-slate-500">{p.category}</p>
            <h3 className="font-semibold text-field">{p.name}</h3>
            <p className="mt-1 text-sm">Rs.{p.price}</p>
            <button className="btn-secondary mt-3">Add to Inquiry</button>
          </div>
        ))}
      </div>
    </div>
  );
};
