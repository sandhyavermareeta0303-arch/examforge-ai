"use client";

import { Suspense, useEffect, useState, useTransition } from "react";
import { useRouter, useSearchParams } from "next/navigation";

import { useAuth } from "../../lib/auth-context";
import type { Role } from "../../lib/api";

const PRESETS: Array<{ label: string; username: string; password: string; role: Role; tagline: string }> = [
  { label: "Admin", username: "admin", password: "ExamForge@123", role: "admin", tagline: "Full control + user management" },
  { label: "Teacher", username: "teacher", password: "Teacher@123", role: "teacher", tagline: "Manage content + generate papers" },
  { label: "Student", username: "student", password: "Student@123", role: "student", tagline: "Practice papers + revision" },
  { label: "Staff", username: "staff", password: "Staff@123", role: "staff", tagline: "Document ingestion ops" },
];

const ROLE_HOMES: Record<Role, string> = {
  admin: "/admin",
  teacher: "/teacher",
  student: "/student",
  staff: "/staff",
};

function LoginInner() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const { session, loaded, signIn } = useAuth();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const nextParam = searchParams?.get("next") || "";
  const loggedOut = searchParams?.get("loggedOut") === "1";

  useEffect(() => {
    if (loaded && session) {
      const target = nextParam && nextParam.startsWith("/") ? nextParam : ROLE_HOMES[session.user.role];
      router.replace(target);
    }
  }, [loaded, session, router, nextParam]);

  const submit = () => {
    if (!username || !password) {
      setError("Please enter username and password.");
      return;
    }
    setError(null);
    startTransition(async () => {
      try {
        const next = await signIn(username, password);
        const target = nextParam && nextParam.startsWith("/") ? nextParam : ROLE_HOMES[next.user.role];
        router.replace(target);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Login failed");
      }
    });
  };

  return (
    <main className="page-shell auth-shell">
      <section className="login-card panel">
        <div className="login-header">
          <span className="eyebrow">Sign in</span>
          <h1 className="login-title">Welcome to ExamForge AI</h1>
          <p className="muted">
            Role-based access. Sign in to unlock your workspace.
          </p>
        </div>

        {loggedOut ? (
          <p className="info-box">You&apos;ve been signed out. See you next time.</p>
        ) : null}
        {nextParam ? (
          <p className="info-box">
            Sign in to continue to <code>{decodeURIComponent(nextParam)}</code>.
          </p>
        ) : null}

        <div className="login-form">
          <label className="field">
            <span>Username or email</span>
            <input
              className="input"
              autoComplete="username"
              value={username}
              onChange={(event) => setUsername(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter") submit();
              }}
            />
          </label>
          <label className="field">
            <span>Password</span>
            <input
              className="input"
              type="password"
              autoComplete="current-password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter") submit();
              }}
            />
          </label>
          <button className="btn btn-primary btn-full" disabled={isPending} onClick={submit}>
            {isPending ? "Signing in..." : "Sign in"}
          </button>
          {error ? <p className="error-box">{error}</p> : null}
        </div>
      </section>

      <section className="panel">
        <div className="presets-header">
          <div>
            <span className="pill">Demo accounts</span>
            <h2 className="presets-title">Try any role in one click</h2>
            <p className="muted">
              Click a card to autofill the form, then press <strong>Sign in</strong>.
            </p>
          </div>
        </div>
        <div className="preset-grid">
          {PRESETS.map((preset) => (
            <button
              key={preset.label}
              type="button"
              className="preset-card"
              onClick={() => {
                setUsername(preset.username);
                setPassword(preset.password);
              }}
            >
              <div className="preset-card-head">
                <h3>{preset.label}</h3>
                <span className="role-badge" data-role={preset.role}>
                  {preset.role}
                </span>
              </div>
              <p className="muted small">{preset.tagline}</p>
              <div className="preset-creds">
                <span className="creds-label">User</span>
                <span className="mono-line">{preset.username}</span>
                <span className="creds-label">Pass</span>
                <span className="mono-line">{preset.password}</span>
              </div>
            </button>
          ))}
        </div>
      </section>
    </main>
  );
}

export default function LoginPage() {
  return (
    <Suspense
      fallback={
        <main className="page-shell">
          <div className="panel center-content">
            <p className="muted">Loading sign-in...</p>
          </div>
        </main>
      }
    >
      <LoginInner />
    </Suspense>
  );
}
