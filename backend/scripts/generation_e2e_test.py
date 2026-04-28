"""End-to-end generation test that exercises the full paper-generation pipeline."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request


BASE = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:8000/api"


def call(method: str, path: str, *, token: str | None = None, body: dict | None = None) -> tuple[int, dict | str]:
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url=f"{BASE}{path}", method=method, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            raw = response.read().decode("utf-8")
            return response.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8") if exc.fp else ""
        try:
            return exc.code, json.loads(raw) if raw else {}
        except Exception:
            return exc.code, raw


def login(username: str, password: str) -> str:
    status, payload = call("POST", "/auth/login", body={"username": username, "password": password})
    assert status == 200, f"login {username} failed: {payload}"
    return payload["access_token"]


def section(text: str) -> None:
    print(f"\n=== {text} ===")


def check(label: str, ok: bool, detail: str = "") -> bool:
    icon = "PASS" if ok else "FAIL"
    print(f"  [{icon}] {label}{('  ' + detail) if detail else ''}")
    return ok


failures = 0

section("Login flows for generators")
admin = login("admin", "ExamForge@123")
teacher = login("teacher", "Teacher@123")
student = login("student", "Student@123")
staff = login("staff", "Staff@123")
print("  All four users logged in.")


section("Pick an existing course/subject")
status, courses = call("GET", "/courses")
assert status == 200 and courses, "no courses available"
course = courses[0]
subject = course["subjects"][0]
print(f"  using {course['name']} (id={course['id']}) / {subject['name']} (id={subject['id']})")


section("Teacher generates a paper from scratch (no indexed docs needed)")
status, payload = call(
    "POST",
    "/generate-paper",
    token=teacher,
    body={
        "course_id": course["id"],
        "subject_id": subject["id"],
        "topic": "Smoke Test Topic",
        "difficulty": "medium",
        "title": "Generation E2E - Teacher",
        "instructions": "Attempt all questions.",
        "mcq_count": 3,
        "short_count": 2,
        "long_count": 1,
    },
)
failures += 0 if check("teacher /generate-paper", status == 200, f"HTTP {status}") else 1
if status == 200:
    paper = payload["paper"]
    sections = paper["output_payload"].get("sections", [])
    failures += 0 if check("paper has sections", len(sections) >= 3) else 1
    failures += 0 if check("section A has questions", len(sections[0].get("questions", [])) == 3) else 1
    failures += 0 if check("section B has questions", len(sections[1].get("questions", [])) == 2) else 1
    failures += 0 if check("section C has questions", len(sections[2].get("questions", [])) == 1) else 1
    failures += 0 if check("download_url present", bool(payload.get("download_url"))) else 1
    teacher_paper_id = paper["id"]


section("Student generates a practice paper")
status, payload = call(
    "POST",
    "/generate-paper",
    token=student,
    body={
        "course_id": course["id"],
        "subject_id": subject["id"],
        "topic": "Recursion",
        "difficulty": "easy",
        "title": "Generation E2E - Student",
        "instructions": "Solve all.",
        "mcq_count": 4,
        "short_count": 2,
        "long_count": 1,
    },
)
failures += 0 if check("student /generate-paper", status == 200, f"HTTP {status}") else 1
if status == 200:
    student_paper_id = payload["paper"]["id"]


section("Staff is BLOCKED from generating")
status, payload = call(
    "POST",
    "/generate-paper",
    token=staff,
    body={
        "course_id": course["id"],
        "subject_id": subject["id"],
        "topic": "x",
        "difficulty": "easy",
        "title": "x",
        "instructions": "x",
    },
)
failures += 0 if check("staff /generate-paper denied", status == 403, f"HTTP {status}") else 1


section("Anonymous request is BLOCKED")
status, payload = call(
    "POST",
    "/generate-paper",
    body={
        "course_id": course["id"],
        "subject_id": subject["id"],
        "topic": "x",
        "difficulty": "easy",
        "title": "x",
        "instructions": "x",
    },
)
failures += 0 if check("anonymous /generate-paper denied", status == 401, f"HTTP {status}") else 1


section("Generated paper is downloadable")
import urllib.request as ur
import urllib.error as ue

req = ur.Request(f"{BASE}/generated-papers/{teacher_paper_id}/download", headers={"Authorization": f"Bearer {teacher}"})
try:
    with ur.urlopen(req, timeout=30) as response:
        body = response.read()
        is_pdf = body[:4] == b"%PDF"
        failures += 0 if check("PDF download HTTP 200", response.status == 200) else 1
        failures += 0 if check("PDF magic bytes %PDF", is_pdf, f"first 4 bytes: {body[:4]!r}") else 1
        failures += 0 if check("PDF size > 1KB", len(body) > 1024, f"{len(body)} bytes") else 1
except ue.HTTPError as exc:
    print(f"  [FAIL] download: HTTP {exc.code}")
    failures += 1


section("Listing endpoints reflect new papers")
status, papers = call("GET", "/generated-papers", token=admin)
failures += 0 if check("admin sees papers", status == 200 and isinstance(papers, list) and len(papers) >= 2) else 1

status, papers = call("GET", "/generated-papers", token=student)
failures += 0 if check("student sees papers", status == 200 and isinstance(papers, list)) else 1


section("Generation request validation")
status, payload = call(
    "POST",
    "/generate-paper",
    token=teacher,
    body={
        "course_id": course["id"],
        "subject_id": subject["id"],
        "topic": "x",
        "difficulty": "wrong-difficulty",
        "title": "x",
        "instructions": "x",
    },
)
failures += 0 if check("invalid difficulty rejected", status == 422, f"HTTP {status}") else 1


print()
if failures:
    print(f"FAILED: {failures} generation check(s) failed.")
    sys.exit(1)
print("All generation checks passed.")
