import { Link, useLocation, useNavigate } from 'react-router-dom';

import { useAuth } from '../hooks/useAuth';

const links = [
  ['Dashboard', '/app/dashboard'],
  ['Crop', '/app/crop-recommendation'],
  ['Disease', '/app/disease-detection'],
  ['Soil', '/app/soil-analysis'],
  ['Weather', '/app/weather-risk'],
  ['Advisory', '/app/smart-advisory'],
  ['Market', '/app/marketplace'],
  ['Shop', '/app/product-shop'],
  ['Chatbot', '/app/chatbot'],
  ['History', '/app/history'],
] as const;

export const TopNav = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { logout } = useAuth();

  return (
    <header className="sticky top-0 z-30 border-b border-white/50 bg-white/70 backdrop-blur-xl">
      <div className="mx-auto flex max-w-7xl flex-wrap items-center gap-3 px-4 py-3 md:px-8">
        <button className="font-serif text-2xl text-field" onClick={() => navigate('/app/dashboard')}>AGRISURE</button>
        <nav className="flex flex-1 flex-wrap gap-2 text-sm">
          {links.map(([label, href]) => (
            <Link
              key={href}
              to={href}
              className={`rounded-lg px-3 py-1.5 ${location.pathname === href ? 'bg-field text-white' : 'bg-white text-slate-700'}`}
            >
              {label}
            </Link>
          ))}
        </nav>
        <button className="btn-secondary" onClick={() => { logout(); navigate('/'); }}>Logout</button>
      </div>
    </header>
  );
};
