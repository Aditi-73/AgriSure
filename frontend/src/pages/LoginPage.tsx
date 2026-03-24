import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';
import { Link, useNavigate } from 'react-router-dom';

import { useAuth } from '../hooks/useAuth';
import { api } from '../services/api';

export const LoginPage = () => {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [loading, setLoading] = useState(false);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    setLoading(true);
    try {
      const res = await api.post('/api/auth/login', {
        email: form.get('email'),
        password: form.get('password'),
      });
      login(res.data.data.access_token, res.data.data.user);
      toast.success('Login successful');
      navigate('/app/dashboard');
    } catch {
      toast.error('Invalid credentials');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto mt-16 max-w-md card p-6">
      <h1 className="font-serif text-3xl text-field">Farmer Login</h1>
      <form className="mt-6 space-y-3" onSubmit={onSubmit}>
        <input className="input" name="email" type="email" required placeholder="Email" />
        <input className="input" name="password" type="password" required minLength={8} placeholder="Password" />
        <button className="btn-primary w-full" disabled={loading}>{loading ? 'Signing in...' : 'Login'}</button>
      </form>
      <p className="mt-3 text-sm">New user? <Link className="text-field font-semibold" to="/register">Register here</Link></p>
    </div>
  );
};
