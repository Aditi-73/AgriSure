import { createContext, useContext, useMemo, useState } from 'react';

type User = { id: number; name: string } | null;

type AuthContextType = {
  token: string | null;
  user: User;
  login: (token: string, user: { id: number; name: string }) => void;
  logout: () => void;
};

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider = ({ children }: { children: React.ReactNode }) => {
  const [token, setToken] = useState<string | null>(localStorage.getItem('agrisure_token'));
  const [user, setUser] = useState<User>(
    localStorage.getItem('agrisure_user') ? JSON.parse(localStorage.getItem('agrisure_user') || 'null') : null,
  );

  const value = useMemo(
    () => ({
      token,
      user,
      login: (newToken: string, loggedInUser: { id: number; name: string }) => {
        setToken(newToken);
        setUser(loggedInUser);
        localStorage.setItem('agrisure_token', newToken);
        localStorage.setItem('agrisure_user', JSON.stringify(loggedInUser));
      },
      logout: () => {
        setToken(null);
        setUser(null);
        localStorage.removeItem('agrisure_token');
        localStorage.removeItem('agrisure_user');
      },
    }),
    [token, user],
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuth = () => {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
};
