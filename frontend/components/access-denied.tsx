"use client";

import Link from "next/link";

import type { Role } from "../lib/api";

type Props = {
  requiredRoles: Role[];
  userRole: Role;
};

export function AccessDenied({ requiredRoles, userRole }: Props) {
  return (
    <main className="page-shell">
      <section className="panel access-denied">
        <span className="pill pill-danger">Access denied</span>
        <h1>You don&apos;t have access to this page.</h1>
        <p className="muted">
          Your role is{" "}
          <span className="role-badge" data-role={userRole}>
            {userRole}
          </span>
          . This page requires one of:{" "}
          {requiredRoles.map((role, idx) => (
            <span key={role}>
              <span className="role-badge" data-role={role}>
                {role}
              </span>
              {idx < requiredRoles.length - 1 ? " " : null}
            </span>
          ))}
          .
        </p>
        <div className="cta-row">
          <Link className="btn btn-primary" href="/dashboard">
            Back to dashboard
          </Link>
          <Link className="btn btn-secondary" href="/logout">
            Sign out
          </Link>
        </div>
      </section>
    </main>
  );
}
