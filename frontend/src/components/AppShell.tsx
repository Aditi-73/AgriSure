import { Outlet } from 'react-router-dom';

import { TopNav } from './TopNav';

export const AppShell = () => (
  <div className="min-h-screen">
    <TopNav />
    <main className="mx-auto max-w-7xl px-4 py-6 md:px-8">
      <Outlet />
    </main>
  </div>
);
