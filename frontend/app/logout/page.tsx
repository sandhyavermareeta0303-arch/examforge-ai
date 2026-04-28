"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

import { useAuth } from "../../lib/auth-context";

export default function LogoutPage() {
  const router = useRouter();
  const { signOut } = useAuth();

  useEffect(() => {
    signOut();
    router.replace("/login?loggedOut=1");
  }, [router, signOut]);

  return (
    <main className="page-shell">
      <section className="panel center-content">
        <p className="muted">Signing you out...</p>
      </section>
    </main>
  );
}
