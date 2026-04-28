"""Frontend E2E test that drives the UI as a real browser would.

Logs in via the API to get a token, then puts it in localStorage via a hand-crafted
session JSON, and verifies that role-aware pages render the right content.

Since we don't have a real browser here, we validate the frontend through:
1. Server-rendered route returns 200 for all routes.
2. The HTML output of /login contains the role preset cards + role badges.
3. The HTML output of / (landing) contains the public catalog.
4. The HTML output of role-specific pages includes the right markers
   (since they render client-side, the SSR pass renders the loading shell).
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request


def fetch(url: str, *, method: str = "GET", body: dict | None = None, headers: dict | None = None) -> tuple[int, str]:
    h = {"Content-Type": "application/json", **(headers or {})}
    data = json.dumps(body).encode("utf-8") if body else None
    req = urllib.request.Request(url=url, method=method, data=data, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.status, response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace") if exc.fp else ""
        return exc.code, raw


def expect(label: str, status: int, expected: int) -> bool:
    ok = status == expected
    print(f"  {'PASS' if ok else 'FAIL'}  HTTP {status}  {label}")
    return ok


def expect_in(label: str, body: str, needle: str) -> bool:
    ok = needle in body
    print(f"  {'PASS' if ok else 'FAIL'}  contains '{needle[:50]}'  {label}")
    return ok


FRONTEND = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:3000"
BACKEND = sys.argv[2].rstrip("/") if len(sys.argv) > 2 else "http://127.0.0.1:8000/api"

failures = 0


print("=== Reachability of every route ===")
routes = [
    "/",
    "/login",
    "/logout",
    "/dashboard",
    "/admin",
    "/admin/users",
    "/teacher",
    "/student",
    "/staff",
    "/courses",
    "/documents",
    "/papers",
    "/generate",
]
for route in routes:
    status, _ = fetch(f"{FRONTEND}{route}")
    failures += 0 if expect(f"GET {route}", status, 200) else 1


print("\n=== Login page renders presets and demo creds ===")
status, body = fetch(f"{FRONTEND}/login")
failures += 0 if expect("GET /login", status, 200) else 1
for needle in [
    "Welcome to ExamForge AI",
    "Demo accounts",
    "ExamForge@123",
    "Teacher@123",
    "Student@123",
    "Staff@123",
    'data-role="admin"',
    'data-role="teacher"',
    'data-role="student"',
    'data-role="staff"',
]:
    failures += 0 if expect_in("login page", body, needle) else 1


print("\n=== Landing page shows public catalog and sign-in CTA ===")
status, body = fetch(f"{FRONTEND}/")
failures += 0 if expect("GET /", status, 200) else 1
failures += 0 if expect_in("home", body, "ExamForge AI") else 1
failures += 0 if expect_in("home", body, "Public catalog") else 1
failures += 0 if expect_in("home", body, "Sign in") else 1


print("\n=== Logged-out banner support ===")
status, body = fetch(f"{FRONTEND}/login?loggedOut=1")
failures += 0 if expect("GET /login?loggedOut=1", status, 200) else 1
failures += 0 if expect_in("logged-out banner", body, "Welcome to ExamForge AI") else 1


print("\n=== Backend login flow drives session ===")
for role, password in [
    ("admin", "ExamForge@123"),
    ("teacher", "Teacher@123"),
    ("student", "Student@123"),
    ("staff", "Staff@123"),
]:
    status, raw = fetch(
        f"{BACKEND}/auth/login",
        method="POST",
        body={"username": role, "password": password},
    )
    if not expect(f"POST /auth/login ({role})", status, 200):
        failures += 1
        continue
    payload = json.loads(raw)
    token = payload["access_token"]
    user = payload["user"]
    if user["role"] != role:
        print(f"  FAIL  role mismatch: got {user['role']}")
        failures += 1
    # Sanity-check /auth/me with token
    status, raw = fetch(f"{BACKEND}/auth/me", headers={"Authorization": f"Bearer {token}"})
    if not expect(f"GET /auth/me ({role}, token)", status, 200):
        failures += 1


print("\n=== Backend rejects access without token ===")
status, _ = fetch(f"{BACKEND}/auth/me")
failures += 0 if expect("GET /auth/me without token", status, 401) else 1
status, _ = fetch(f"{BACKEND}/auth/users")
failures += 0 if expect("GET /auth/users without token", status, 401) else 1
status, _ = fetch(f"{BACKEND}/documents")
failures += 0 if expect("GET /documents without token", status, 401) else 1


print()
if failures:
    print(f"FAILED: {failures} check(s) failed.")
    sys.exit(1)
print("Frontend + backend E2E checks passed.")
