import { FormEvent, useState } from 'react';
import toast from 'react-hot-toast';
import { Link, useNavigate } from 'react-router-dom';

import { api } from '../services/api';

export const RegisterPage = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);

  const onSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = new FormData(e.currentTarget);
    const payload = Object.fromEntries(form.entries());
    setLoading(true);
    try {
      await api.post('/api/auth/register', payload);
      toast.success('Registered successfully. Please login.');
      navigate('/login');
    } catch {
      toast.error('Failed to register');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto mt-8 max-w-2xl card p-6">
      <h1 className="font-serif text-3xl text-field">Create Farmer Account</h1>
      <form className="mt-6 grid gap-3 md:grid-cols-2" onSubmit={onSubmit}>
        <input className="input" name="name" placeholder="Full Name" required />
        <input className="input" name="email" type="email" placeholder="Email" required />
        <input className="input" name="password" type="password" minLength={8} placeholder="Password" required />
        <input className="input" name="phone" placeholder="Phone" required />
        <input className="input" name="state" placeholder="State" required />
        <input className="input" name="district" placeholder="District" required />
        <input className="input md:col-span-2" name="preferred_language" placeholder="Preferred Language (en/hi/ta/bn...)" defaultValue="en" required />
        <button className="btn-primary md:col-span-2" disabled={loading}>{loading ? 'Creating account...' : 'Register'}</button>
      </form>
      <p className="mt-3 text-sm">Already registered? <Link className="text-field font-semibold" to="/login">Login</Link></p>
    </div>
  );
};
