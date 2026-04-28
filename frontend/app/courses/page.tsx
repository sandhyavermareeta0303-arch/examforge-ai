"use client";

import { useEffect, useState, useTransition } from "react";

import { createCourse, createSubject, getCourses, type Course } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function CoursesInner() {
  const { session, hasRole } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [info, setInfo] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const [courseName, setCourseName] = useState("");
  const [courseCode, setCourseCode] = useState("");
  const [courseDesc, setCourseDesc] = useState("");

  const [subjectCourseId, setSubjectCourseId] = useState<number>(0);
  const [subjectName, setSubjectName] = useState("");
  const [subjectCode, setSubjectCode] = useState("");

  const refresh = () => {
    getCourses().then(setCourses).catch(() => setCourses([]));
  };

  useEffect(() => {
    refresh();
  }, []);

  useEffect(() => {
    if (courses.length && !subjectCourseId) {
      setSubjectCourseId(courses[0].id);
    }
  }, [courses, subjectCourseId]);

  const canCreateCourse = hasRole("admin", "teacher");
  const canCreateSubject = hasRole("admin", "teacher", "staff");

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Catalog</span>
          <h1 className="headline">Courses & subjects</h1>
          <p className="muted">
            Browse the full catalog. {canCreateCourse ? "You can also add new courses and subjects." : null}
            {!canCreateCourse && canCreateSubject ? "You can also add new subjects to existing courses." : null}
            {!canCreateCourse && !canCreateSubject ? "Your role is read-only on the catalog." : null}
          </p>
        </div>
        <div className="panel">
          <span className="pill">You</span>
          <p>
            <span className="role-badge" data-role={session!.user.role}>{session!.user.role}</span>{" "}
            {session!.user.full_name || session!.user.username}
          </p>
          <ul className="role-list small">
            <li>Browse catalog: yes</li>
            <li>Create course: {canCreateCourse ? "yes" : "no"}</li>
            <li>Create subject: {canCreateSubject ? "yes" : "no"}</li>
          </ul>
        </div>
      </section>

      {error ? <p className="error-box">{error}</p> : null}
      {info ? <p className="info-box">{info}</p> : null}

      {canCreateCourse ? (
        <section className="panel">
          <span className="pill">Create course</span>
          <div className="form-grid">
            <label className="field">
              <span>Course name</span>
              <input className="input" value={courseName} onChange={(e) => setCourseName(e.target.value)} placeholder="Bachelor of ..." />
            </label>
            <label className="field">
              <span>Course code</span>
              <input className="input" value={courseCode} onChange={(e) => setCourseCode(e.target.value)} placeholder="BSC-XYZ" />
            </label>
            <label className="field full">
              <span>Description</span>
              <textarea className="textarea" value={courseDesc} onChange={(e) => setCourseDesc(e.target.value)} />
            </label>
          </div>
          <div className="cta-row">
            <button
              className="btn btn-primary"
              disabled={isPending || !courseName || !courseCode}
              onClick={() => {
                setError(null);
                setInfo(null);
                startTransition(async () => {
                  try {
                    const c = await createCourse(session!.token, {
                      name: courseName,
                      code: courseCode,
                      description: courseDesc || undefined,
                    });
                    setInfo(`Created course ${c.name} (${c.code}).`);
                    setCourseName("");
                    setCourseCode("");
                    setCourseDesc("");
                    refresh();
                  } catch (err) {
                    setError(err instanceof Error ? err.message : "Failed to create course");
                  }
                });
              }}
            >
              Create course
            </button>
          </div>
        </section>
      ) : null}

      {canCreateSubject ? (
        <section className="panel">
          <span className="pill">Add subject</span>
          <div className="form-grid">
            <label className="field">
              <span>Course</span>
              <select className="select" value={subjectCourseId} onChange={(e) => setSubjectCourseId(Number(e.target.value))}>
                {courses.map((c) => (
                  <option key={c.id} value={c.id}>{c.name}</option>
                ))}
              </select>
            </label>
            <label className="field">
              <span>Subject name</span>
              <input className="input" value={subjectName} onChange={(e) => setSubjectName(e.target.value)} placeholder="Algorithms" />
            </label>
            <label className="field">
              <span>Subject code</span>
              <input className="input" value={subjectCode} onChange={(e) => setSubjectCode(e.target.value)} placeholder="ALGO" />
            </label>
          </div>
          <div className="cta-row">
            <button
              className="btn btn-primary"
              disabled={isPending || !subjectCourseId || !subjectName || !subjectCode}
              onClick={() => {
                setError(null);
                setInfo(null);
                startTransition(async () => {
                  try {
                    const s = await createSubject(session!.token, {
                      course_id: subjectCourseId,
                      name: subjectName,
                      code: subjectCode,
                    });
                    setInfo(`Created subject ${s.name} (${s.code}).`);
                    setSubjectName("");
                    setSubjectCode("");
                    refresh();
                  } catch (err) {
                    setError(err instanceof Error ? err.message : "Failed to create subject");
                  }
                });
              }}
            >
              Add subject
            </button>
          </div>
        </section>
      ) : null}

      <section className="panel">
        <span className="pill">All courses ({courses.length})</span>
        <div className="ops-grid">
          {courses.map((course) => (
            <div className="subpanel" key={course.id}>
              <div className="preset-head">
                <h3>{course.name}</h3>
                <span className="status-pill">{course.code}</span>
              </div>
              <p className="muted small">{course.subjects.length} subjects</p>
              <ul className="subject-list">
                {course.subjects.map((s) => (
                  <li key={s.id}>
                    <span>{s.name}</span>
                    <span className="muted small mono-line">{s.code}</span>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}

export default function CoursesPage() {
  return (
    <RouteGuard>
      <CoursesInner />
    </RouteGuard>
  );
}
