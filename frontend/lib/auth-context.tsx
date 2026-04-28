"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";

import { getMe, login as apiLogin, type AuthUser, type Role } from "./api";

const STORAGE_KEY = "examforge-session";
const LEGACY_ADMIN_KEY = "examforge-admin-token";

type Session = { token: string; user: AuthUser };

type AuthContextValue = {
  session: Session | null;
  loaded: boolean;
  isAuthenticated: boolean;
  signIn: (username: string, password: string) => Promise<Session>;
  signOut: () => void;
  refresh: () => Promise<void>;
  hasRole: (...roles: Role[]) => boolean;
};

const AuthContext = createContext<AuthContextValue | null>(null);

function readStorage(): Session | null {
  if (typeof window === "undefined") return null;
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const parsed = JSON.parse(raw) as Session;
    if (!parsed?.token || !parsed?.user) return null;
    return parsed;
  } catch {
    return null;
  }
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const [session, setSession] = useState<Session | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    const stored = readStorage();
    if (!stored) {
      setLoaded(true);
      return;
    }
    let cancelled = false;
    getMe(stored.token)
      .then((user) => {
        if (cancelled) return;
        const next = { token: stored.token, user };
        window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
        setSession(next);
      })
      .catch(() => {
        if (cancelled) return;
        window.localStorage.removeItem(STORAGE_KEY);
        window.localStorage.removeItem(LEGACY_ADMIN_KEY);
        setSession(null);
      })
      .finally(() => {
        if (!cancelled) setLoaded(true);
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const signIn = useCallback(async (username: string, password: string) => {
    const data = await apiLogin({ username, password });
    const next: Session = { token: data.access_token, user: data.user };
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
    setSession(next);
    return next;
  }, []);

  const signOut = useCallback(() => {
    window.localStorage.removeItem(STORAGE_KEY);
    window.localStorage.removeItem(LEGACY_ADMIN_KEY);
    setSession(null);
  }, []);

  const refresh = useCallback(async () => {
    if (!session) return;
    try {
      const user = await getMe(session.token);
      const next = { token: session.token, user };
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
      setSession(next);
    } catch {
      signOut();
    }
  }, [session, signOut]);

  const hasRole = useCallback(
    (...roles: Role[]) => Boolean(session && roles.includes(session.user.role)),
    [session]
  );

  const value = useMemo<AuthContextValue>(
    () => ({
      session,
      loaded,
      isAuthenticated: Boolean(session),
      signIn,
      signOut,
      refresh,
      hasRole,
    }),
    [session, loaded, signIn, signOut, refresh, hasRole]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used inside <AuthProvider>");
  }
  return ctx;
}
