"""End-to-end workflow test simulating each role's expected journey."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request


def call(method: str, url: str, *, token: str | None = None, body: dict | None = None) -> tuple[int, dict | str]:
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
            return exc.code, (json.loads(raw) if raw else {})
        except Exception:
            return exc.code, raw


BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8000/api"


def login(username: str, password: str) -> str:
    status, payload = call("POST", f"{BASE}/auth/login", body={"username": username, "password": password})
    assert status == 200, f"login {username} -> {status}: {payload}"
    return payload["access_token"]


def header(text: str) -> None:
    print(f"\n=== {text} ===")


def show(label: str, status: int, ok_codes: tuple[int, ...] = (200, 201, 204)) -> bool:
    ok = status in ok_codes
    print(f"  {'OK' if ok else 'XX'}  HTTP {status}  {label}")
    return ok


failures = 0

header("Public endpoints (no auth)")
status, payload = call("GET", f"{BASE}/courses")
failures += 0 if show("GET /courses", status) else 1
print(f"      catalog has {len(payload) if isinstance(payload, list) else 0} courses")

status, _ = call("GET", f"{BASE}/system/llm-status")
failures += 0 if show("GET /system/llm-status", status) else 1


header("Admin journey")
admin_token = login("admin", "ExamForge@123")
print("  Logged in as admin")

status, payload = call("GET", f"{BASE}/auth/me", token=admin_token)
failures += 0 if show("GET /auth/me", status) else 1
print(f"      role={payload.get('role')}, email={payload.get('email')}")

status, payload = call("GET", f"{BASE}/admin/overview", token=admin_token)
failures += 0 if show("GET /admin/overview", status) else 1
print(f"      totals: {payload.get('totals')}")

status, payload = call(
    "POST",
    f"{BASE}/auth/users",
    token=admin_token,
    body={
        "username": "alice",
        "email": "alice@school.edu",
        "password": "Alice@123",
        "full_name": "Alice Teacher",
        "role": "teacher",
    },
)
failures += 0 if show("POST /auth/users (create alice as teacher)", status, (200, 201, 409)) else 1
alice_id = payload.get("id") if isinstance(payload, dict) else None

if alice_id:
    status, _ = call(
        "PATCH",
        f"{BASE}/auth/users/{alice_id}",
        token=admin_token,
        body={"full_name": "Alice (promoted)", "role": "admin"},
    )
    failures += 0 if show("PATCH /auth/users/{id} (promote alice to admin)", status) else 1

    status, _ = call(
        "PATCH",
        f"{BASE}/auth/users/{alice_id}",
        token=admin_token,
        body={"role": "teacher", "is_active": False},
    )
    failures += 0 if show("PATCH /auth/users/{id} (demote + disable alice)", status) else 1

    # Disabled user must not be able to login
    status, payload = call("POST", f"{BASE}/auth/login", body={"username": "alice", "password": "Alice@123"})
    failures += 0 if show("login disabled alice (should be 401)", status, (401,)) else 1

    # Re-enable then test login
    status, _ = call(
        "PATCH", f"{BASE}/auth/users/{alice_id}", token=admin_token, body={"is_active": True}
    )
    failures += 0 if show("PATCH /auth/users/{id} (re-enable alice)", status) else 1

    status, payload = call("POST", f"{BASE}/auth/login", body={"username": "alice", "password": "Alice@123"})
    failures += 0 if show("login re-enabled alice", status) else 1

    # Cleanup
    status, _ = call("DELETE", f"{BASE}/auth/users/{alice_id}", token=admin_token)
    failures += 0 if show("DELETE /auth/users/{id} (remove alice)", status) else 1


header("Teacher journey")
teacher_token = login("teacher", "Teacher@123")
print("  Logged in as teacher")

status, payload = call(
    "POST",
    f"{BASE}/courses",
    token=teacher_token,
    body={"name": "E2E Workflow Course", "code": "E2E-WF-1", "description": "Auto-created during workflow test"},
)
ok = status in (201, 409)
print(f"  {'OK' if ok else 'XX'}  HTTP {status}  POST /courses (teacher creates course)")
failures += 0 if ok else 1
new_course_id = payload.get("id") if isinstance(payload, dict) else None

if new_course_id:
    status, payload = call(
        "POST",
        f"{BASE}/subjects",
        token=teacher_token,
        body={"course_id": new_course_id, "name": "E2E Subject", "code": "E2E-SUB-1", "description": "Auto"},
    )
    failures += 0 if show("POST /subjects (teacher creates subject)", status, (201, 409)) else 1

status, _ = call("GET", f"{BASE}/admin/overview", token=teacher_token)
failures += 0 if show("GET /admin/overview (teacher should be 403)", status, (403,)) else 1


header("Student journey")
student_token = login("student", "Student@123")
print("  Logged in as student")

status, _ = call("GET", f"{BASE}/courses", token=student_token)
failures += 0 if show("GET /courses (student can list catalog)", status) else 1

status, _ = call(
    "POST",
    f"{BASE}/courses",
    token=student_token,
    body={"name": "Forbidden", "code": "NOPE", "description": "should fail"},
)
failures += 0 if show("POST /courses (student should be 403)", status, (403,)) else 1

status, _ = call(
    "POST",
    f"{BASE}/documents/scan",
    token=student_token,
    body={"course_id": 1, "subject_id": 1, "directory_path": "/tmp/x", "recursive": True},
)
failures += 0 if show("POST /documents/scan (student should be 403)", status, (403,)) else 1


header("Staff journey")
staff_token = login("staff", "Staff@123")
print("  Logged in as staff")

status, _ = call(
    "POST",
    f"{BASE}/generate-questions",
    token=staff_token,
    body={"course_id": 1, "subject_id": 1, "topic": "x", "difficulty": "easy", "count": 1},
)
failures += 0 if show("POST /generate-questions (staff should be 403)", status, (403,)) else 1

status, _ = call("GET", f"{BASE}/documents", token=staff_token)
failures += 0 if show("GET /documents (staff can list)", status) else 1


header("Token tampering negatives")
status, _ = call("GET", f"{BASE}/auth/me", token="not.a.valid.token")
failures += 0 if show("malformed token (should be 401)", status, (401,)) else 1
status, _ = call("GET", f"{BASE}/auth/me", token=admin_token[:-5] + "XXXXX")
failures += 0 if show("tampered signature (should be 401)", status, (401,)) else 1


print()
if failures:
    print(f"FAILED: {failures} check(s) failed.")
    sys.exit(1)
print("E2E workflow test: all checks passed.")
