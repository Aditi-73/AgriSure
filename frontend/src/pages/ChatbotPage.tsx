import { FormEvent, useEffect, useState } from 'react';
import toast from 'react-hot-toast';

import { api } from '../services/api';

export const ChatbotPage = () => {
  const [messages, setMessages] = useState<any[]>([]);
  const [language, setLanguage] = useState('en');

  const load = async () => {
    try {
      const res = await api.get('/api/chatbot/history');
      setMessages(res.data.data.history || []);
    } catch {
      setMessages([]);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const send = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const message = String(new FormData(e.currentTarget).get('message') || '');
    if (!message.trim()) return;
    try {
      const res = await api.post('/api/chatbot/message', { message, language });
      setMessages((prev) => [{ message, response: res.data.data.response, language, timestamp: new Date().toISOString() }, ...prev]);
      e.currentTarget.reset();
    } catch {
      toast.error('Chatbot unavailable');
    }
  };

  return (
    <div className="grid gap-6 lg:grid-cols-2">
      <form className="card p-5 space-y-3" onSubmit={send}>
        <h2 className="font-serif text-2xl text-field">Multilingual AI Chatbot</h2>
        <select className="input" value={language} onChange={(e) => setLanguage(e.target.value)}>
          <option value="en">English</option><option value="hi">Hindi</option><option value="ta">Tamil</option><option value="te">Telugu</option><option value="bn">Bengali</option><option value="mr">Marathi</option>
        </select>
        <textarea className="input min-h-32" name="message" placeholder="Ask about crops, weather, disease, soil..." required />
        <button className="btn-primary">Send</button>
      </form>
      <div className="card p-5">
        <h3 className="font-serif text-2xl text-field">Conversation History</h3>
        <div className="mt-3 max-h-[420px] space-y-2 overflow-y-auto pr-1">
          {messages.map((msg, idx) => (
            <div key={idx} className="rounded-xl bg-white p-3 text-sm shadow">
              <p><b>Q:</b> {msg.message}</p>
              <p className="mt-1"><b>A:</b> {msg.response}</p>
              <p className="mt-1 text-xs text-slate-500">Lang: {msg.language}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
