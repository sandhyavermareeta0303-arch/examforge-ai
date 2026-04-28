"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

import { useAuth } from "../../lib/auth-context";

const ROLE_HOMES = {
  admin: "/admin",
  teacher: "/teacher",
  student: "/student",
  staff: "/staff",
} as const;

export default function DashboardPage() {
  const router = useRouter();
  const { session, loaded } = useAuth();

  useEffect(() => {
    if (!loaded) return;
    if (!session) {
      router.replace("/login?next=%2Fdashboard");
      return;
    }
    router.replace(ROLE_HOMES[session.user.role]);
  }, [loaded, session, router]);

  return (
    <main className="page-shell">
      <section className="panel center-content">
        <p className="muted">Routing to your workspace...</p>
      </section>
    </main>
  );
}
