import { Link } from 'react-router-dom';

const features = [
  'AI crop recommendation',
  'Plant disease detection',
  'Weather risk prediction',
  'Soil health analysis',
  'Smart farm advisory',
  'Marketplace and product shop',
  'Multilingual AI chatbot',
];

export const LandingPage = () => (
  <div className="min-h-screen bg-hero-grid">
    <section className="mx-auto grid max-w-7xl gap-8 px-4 pb-16 pt-14 md:grid-cols-2 md:px-8">
      <div className="space-y-6 animate-rise">
        <p className="inline-block rounded-full bg-field/10 px-3 py-1 text-xs font-bold uppercase tracking-widest text-field">Smart Farming Platform</p>
        <h1 className="font-serif text-5xl leading-tight text-field">AGRISURE for Indian Farmers</h1>
        <p className="text-lg text-slate-700">AI-powered decision support from soil to market. Plan crops, detect diseases, manage risk, and grow better yields.</p>
        <div className="flex gap-3">
          <Link className="btn-primary" to="/register">Get Started</Link>
          <Link className="btn-secondary" to="/login">Login</Link>
        </div>
      </div>
      <div className="card grid gap-3 p-5 animate-rise" style={{ animationDelay: '120ms' }}>
        {features.map((item, idx) => (
          <div key={item} className="rounded-xl bg-white px-4 py-3 text-sm font-semibold text-slate-700 shadow-sm" style={{ animationDelay: `${150 + idx * 80}ms` }}>
            {item}
          </div>
        ))}
      </div>
    </section>

    <section className="mx-auto max-w-7xl px-4 pb-16 md:px-8">
      <div className="card grid gap-6 p-6 md:grid-cols-3">
        <div>
          <h3 className="font-serif text-2xl text-field">How It Works</h3>
          <p className="mt-2 text-sm text-slate-700">Input your farm profile, run AI recommendations, and execute field-ready actions.</p>
        </div>
        <div>
          <h3 className="font-serif text-2xl text-field">Trusted by Farmers</h3>
          <p className="mt-2 text-sm text-slate-700">"Weather alerts helped us save our tomato crop in heavy rain week."</p>
        </div>
        <div>
          <h3 className="font-serif text-2xl text-field">Built for Mobile</h3>
          <p className="mt-2 text-sm text-slate-700">Responsive interface designed for village-level smartphone usage.</p>
        </div>
      </div>
    </section>
  </div>
);
