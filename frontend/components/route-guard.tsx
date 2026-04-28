"use client";

import { useRouter, usePathname } from "next/navigation";
import { useEffect, type ReactNode } from "react";

import { useAuth } from "../lib/auth-context";
import type { Role } from "../lib/api";
import { AccessDenied } from "./access-denied";

type Props = {
  roles?: Role[];
  children: ReactNode;
};

export function RouteGuard({ roles, children }: Props) {
  const { session, loaded } = useAuth();
  const router = useRouter();
  const pathname = usePathname();

  useEffect(() => {
    if (!loaded) return;
    if (!session) {
      const next = encodeURIComponent(pathname || "/dashboard");
      router.replace(`/login?next=${next}`);
    }
  }, [loaded, session, router, pathname]);

  if (!loaded) {
    return (
      <main className="page-shell">
        <div className="panel center-content">
          <p className="muted">Loading session...</p>
        </div>
      </main>
    );
  }

  if (!session) {
    return null;
  }

  if (roles && !roles.includes(session.user.role)) {
    return <AccessDenied requiredRoles={roles} userRole={session.user.role} />;
  }

  return <>{children}</>;
}
