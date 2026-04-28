"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { useAuth } from "../lib/auth-context";
import type { Role } from "../lib/api";

type NavLink = { href: string; label: string };

const ROLE_NAV: Record<Role, NavLink[]> = {
  admin: [
    { href: "/admin", label: "Dashboard" },
    { href: "/admin/users", label: "Users" },
    { href: "/courses", label: "Courses" },
    { href: "/documents", label: "Documents" },
    { href: "/papers", label: "Papers" },
    { href: "/generate", label: "Generate" },
  ],
  teacher: [
    { href: "/teacher", label: "Workspace" },
    { href: "/courses", label: "Courses" },
    { href: "/documents", label: "Documents" },
    { href: "/papers", label: "Papers" },
    { href: "/generate", label: "Generate" },
  ],
  student: [
    { href: "/student", label: "Workspace" },
    { href: "/courses", label: "Catalog" },
    { href: "/papers", label: "My Papers" },
    { href: "/generate", label: "Generate" },
  ],
  staff: [
    { href: "/staff", label: "Workspace" },
    { href: "/courses", label: "Catalog" },
    { href: "/documents", label: "Documents" },
  ],
};

export function NavBar() {
  const { session, loaded } = useAuth();
  const pathname = usePathname() || "/";
  const onAuthPage = pathname.startsWith("/login") || pathname.startsWith("/logout");

  return (
    <nav className="navbar">
      <Link href={session ? "/dashboard" : "/"} className="brand">
        ExamForge AI
      </Link>

      <div className="nav-links">
        {!session ? (
          <>
            {!onAuthPage ? <Link href="/">Home</Link> : null}
            {!onAuthPage && loaded ? (
              <Link href="/login" className="btn btn-primary btn-sm">
                Sign in
              </Link>
            ) : null}
          </>
        ) : (
          <>
            {ROLE_NAV[session.user.role].map((link) => (
              <Link
                key={link.href}
                href={link.href}
                className={`nav-link ${pathname === link.href ? "active" : ""}`}
              >
                {link.label}
              </Link>
            ))}
            <span className="nav-divider" aria-hidden />
            <span className="nav-user">
              <span className="role-badge" data-role={session.user.role}>
                {session.user.role}
              </span>
              <span className="muted">{session.user.full_name || session.user.username}</span>
            </span>
            <Link href="/logout" className="btn btn-secondary btn-sm">
              Sign out
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
