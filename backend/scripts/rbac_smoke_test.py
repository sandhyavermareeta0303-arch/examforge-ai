"""End-to-end RBAC smoke test against a running backend.

Usage:
    python scripts/rbac_smoke_test.py [BASE_URL]

Default BASE_URL is http://127.0.0.1:8000/api.
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request


def request(
    method: str,
    url: str,
    *,
    token: str | None = None,
    body: dict | None = None,
) -> tuple[int, dict | str]:
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url=url, method=method, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            raw = response.read().decode("utf-8")
            return response.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8") if exc.fp else ""
        try:
            return exc.code, json.loads(raw) if raw else {}
        except Exception:
            return exc.code, raw


def expect(label: str, status: int, expected_status: int, *, payload: dict | str | None = None) -> bool:
    ok = status == expected_status
    icon = "PASS" if ok else "FAIL"
    print(f"[{icon}] {label}: HTTP {status} (expected {expected_status})")
    if not ok and payload is not None:
        print(f"       payload: {payload}")
    return ok


def main() -> int:
    base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8000/api"
    print(f"Smoke testing RBAC against {base}\n")

    creds = {
        "admin": {"username": "admin", "password": "ExamForge@123"},
        "teacher": {"username": "teacher", "password": "Teacher@123"},
        "student": {"username": "student", "password": "Student@123"},
        "staff": {"username": "staff", "password": "Staff@123"},
    }
    tokens: dict[str, str] = {}
    failures = 0

    print("== Login flows ==")
    for role, body in creds.items():
        status, payload = request("POST", f"{base}/auth/login", body=body)
        if not expect(f"login {role}", status, 200, payload=payload):
            failures += 1
            continue
        if not isinstance(payload, dict):
            print(f"       expected dict payload, got {payload!r}")
            failures += 1
            continue
        tokens[role] = payload["access_token"]
        actual_role = payload["user"]["role"]
        if actual_role != role:
            print(f"[FAIL] login {role}: returned role {actual_role}")
            failures += 1
        else:
            print(f"       role={actual_role}, user_id={payload['user']['id']}")

    print("\n== Login negatives ==")
    status, payload = request("POST", f"{base}/auth/login", body={"username": "admin", "password": "WRONG"})
    if not expect("login admin with wrong password", status, 401, payload=payload):
        failures += 1
    status, payload = request("POST", f"{base}/auth/login", body={"username": "ghost", "password": "x"})
    if not expect("login non-existent user", status, 401, payload=payload):
        failures += 1

    if "admin" not in tokens:
        print("\nMissing admin token — aborting role checks.")
        return 1

    print("\n== /auth/me for each role ==")
    for role, token in tokens.items():
        status, payload = request("GET", f"{base}/auth/me", token=token)
        if not expect(f"me {role}", status, 200, payload=payload):
            failures += 1
        elif isinstance(payload, dict) and payload.get("role") != role:
            print(f"[FAIL] me {role}: returned role {payload.get('role')}")
            failures += 1

    status, payload = request("GET", f"{base}/auth/me")
    if not expect("me without token", status, 401, payload=payload):
        failures += 1

    print("\n== /auth/users (admin only) ==")
    status, payload = request("GET", f"{base}/auth/users", token=tokens["admin"])
    if not expect("admin lists users", status, 200, payload=payload):
        failures += 1
    elif isinstance(payload, list):
        roles_seen = sorted({u["role"] for u in payload})
        print(f"       roles seen: {roles_seen}")

    for role in ("teacher", "student", "staff"):
        status, payload = request("GET", f"{base}/auth/users", token=tokens[role])
        if not expect(f"{role} blocked from listing users", status, 403, payload=payload):
            failures += 1

    print("\n== Course mutations (admin/teacher only) ==")
    status, payload = request(
        "POST",
        f"{base}/courses",
        token=tokens["student"],
        body={"name": "Forbidden Course", "code": "FORBID", "description": "should fail"},
    )
    if not expect("student blocked from creating course", status, 403, payload=payload):
        failures += 1

    status, payload = request(
        "POST",
        f"{base}/courses",
        token=tokens["teacher"],
        body={"name": "Smoke Test Course", "code": "SMOKE-RBAC-1", "description": "Smoke test"},
    )
    if not expect("teacher creates course", status, 201, payload=payload):
        failures += 1

    status, payload = request("GET", f"{base}/courses")
    if not expect("public catalog still readable", status, 200, payload=payload):
        failures += 1

    print("\n== Document scan/upload (no student) ==")
    status, payload = request(
        "POST",
        f"{base}/documents/scan",
        token=tokens["student"],
        body={"course_id": 1, "subject_id": 1, "directory_path": "/tmp/xyz", "recursive": True},
    )
    if not expect("student blocked from scanning", status, 403, payload=payload):
        failures += 1

    print("\n== Admin user CRUD ==")
    new_user = {
        "username": "tester1",
        "email": "tester1@examforge.local",
        "password": "Tester@123",
        "full_name": "Smoke Tester",
        "role": "student",
    }
    status, payload = request("POST", f"{base}/auth/users", token=tokens["admin"], body=new_user)
    if not expect("admin creates user", status, 201, payload=payload):
        failures += 1
    user_id = payload["id"] if isinstance(payload, dict) and "id" in payload else None

    if user_id is not None:
        status, payload = request(
            "PATCH",
            f"{base}/auth/users/{user_id}",
            token=tokens["admin"],
            body={"role": "teacher", "is_active": True},
        )
        if not expect("admin updates user role", status, 200, payload=payload):
            failures += 1

        status, payload = request("DELETE", f"{base}/auth/users/{user_id}", token=tokens["admin"])
        if not expect("admin deletes user", status, 204, payload=payload):
            failures += 1

    print("\n== Generation endpoints ==")
    status, payload = request(
        "POST",
        f"{base}/generate-questions",
        token=tokens["staff"],
        body={"course_id": 1, "subject_id": 1, "topic": "anything", "difficulty": "easy", "count": 1},
    )
    if not expect("staff blocked from generating", status, 403, payload=payload):
        failures += 1

    status, payload = request("GET", f"{base}/admin/overview", token=tokens["teacher"])
    if not expect("teacher blocked from admin overview", status, 403, payload=payload):
        failures += 1

    status, payload = request("GET", f"{base}/admin/overview", token=tokens["admin"])
    if not expect("admin reads overview", status, 200, payload=payload):
        failures += 1
    elif isinstance(payload, dict):
        print(f"       totals keys: {sorted(payload.get('totals', {}).keys())}")

    print()
    if failures:
        print(f"FAILED: {failures} check(s) failed.")
        return 1
    print("All RBAC smoke checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
