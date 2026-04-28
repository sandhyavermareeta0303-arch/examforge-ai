"use client";

import type { AuthUser, Role } from "./api";
import { useAuth } from "./auth-context";

export type Session = { token: string; user: AuthUser };

export function useSession() {
  const { session, loaded, signOut } = useAuth();
  return {
    session,
    loaded,
    setSession: (next: Session | null) => {
      if (!next) signOut();
    },
  };
}

export function hasRole(session: { user: { role: Role } } | null | undefined, ...roles: Role[]): boolean {
  return Boolean(session && roles.includes(session.user.role));
}
