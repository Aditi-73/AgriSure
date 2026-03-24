import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';

import { api } from '../services/api';

export const DiseaseDetectionPage = () => {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const onSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!file) return toast.error('Please upload an image');
    const formData = new FormData();
    formData.append('file', file);

    setLoading(true);
    try {
      const res = await api.post('/api/disease/detect', formData, { headers: { 'Content-Type': 'multipart/form-data' } });
      setResult(res.data.data);
    } catch {
      toast.error('Detection failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid gap-6 lg:grid-cols-2">
      <form onSubmit={onSubmit} className="card p-6 space-y-4">
        <h2 className="font-serif text-2xl text-field">Leaf Disease Detection</h2>
        <label className="flex min-h-44 cursor-pointer items-center justify-center rounded-2xl border-2 border-dashed border-field/40 bg-white">
          <input type="file" accept="image/*" className="hidden" onChange={(e) => setFile(e.target.files?.[0] || null)} />
          <span className="text-sm">{file ? file.name : 'Drag and drop or click to upload leaf image'}</span>
        </label>
        <button className="btn-primary" disabled={loading}>{loading ? 'Analyzing image...' : 'Detect Disease'}</button>
      </form>

      {result && (
        <div className="card p-6 space-y-3">
          <h3 className="font-serif text-2xl text-field">Detection Result</h3>
          <p><b>Disease:</b> {result.disease_name}</p>
          <p><b>Confidence:</b> {(result.confidence * 100).toFixed(1)}%</p>
          <p><b>Description:</b> {result.description}</p>
          <ul className="list-disc pl-5 text-sm">
            {result.treatment.map((t: string) => <li key={t}>{t}</li>)}
          </ul>
          <img src={`${import.meta.env.VITE_API_BASE_URL}${result.highlighted_image_url}`} alt="highlighted" className="rounded-xl border" />
        </div>
      )}
    </div>
  );
};
