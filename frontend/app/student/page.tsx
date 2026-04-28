"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { downloadPaper, getCourses, listGeneratedPapers, type Course, type GeneratedPaperRow } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function StudentInner() {
  const { session } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [papers, setPapers] = useState<GeneratedPaperRow[]>([]);
  const [downloadError, setDownloadError] = useState<string | null>(null);

  useEffect(() => {
    if (!session) return;
    getCourses().then(setCourses).catch(() => setCourses([]));
    listGeneratedPapers(session.token).then(setPapers).catch(() => setPapers([]));
  }, [session]);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Student Workspace</span>
          <h1 className="headline">Hi {session?.user.full_name || session?.user.username} — ready to revise?</h1>
          <p className="muted">
            Pick a topic and generate a practice paper grounded in your course material. Download the PDF when it&apos;s
            ready.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/generate">Generate practice paper</Link>
            <Link className="btn btn-secondary" href="/courses">Browse catalog</Link>
            <Link className="btn btn-secondary" href="/papers">My papers</Link>
          </div>
        </div>
        <div className="panel">
          <span className="pill">What you can do</span>
          <ul className="role-list">
            <li>Browse the course + subject catalog.</li>
            <li>Generate practice papers on any topic.</li>
            <li>Download papers as PDFs to study offline.</li>
          </ul>
          <p className="muted small">
            Uploading documents and creating courses is reserved for teachers and staff.
          </p>
        </div>
      </section>

      <section className="panel">
        <span className="pill">Available courses ({courses.length})</span>
        <div className="ops-grid">
          {courses.slice(0, 6).map((course) => (
            <div className="subpanel" key={course.id}>
              <h3>{course.name}</h3>
              <p className="muted small">{course.code} — {course.subjects.length} subjects</p>
              <Link className="btn btn-sm btn-secondary" href={`/generate?course=${course.id}`}>
                Generate for this course
              </Link>
            </div>
          ))}
        </div>
      </section>

      <section className="panel">
        <span className="pill">Recently generated papers</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead><tr><th>Title</th><th>Created</th><th>Action</th></tr></thead>
            <tbody>
              {papers.slice(0, 8).map((p) => (
                <tr key={p.id}>
                  <td>{p.title}</td>
                  <td>{new Date(p.created_at).toLocaleString()}</td>
                  <td>
                    <button
                      className="btn btn-sm btn-primary"
                      onClick={async () => {
                        try {
                          await downloadPaper(session!.token, p.id, `${p.slug}.pdf`);
                        } catch (err) {
                          setDownloadError(err instanceof Error ? err.message : "Download failed");
                        }
                      }}
                    >
                      Download
                    </button>
                  </td>
                </tr>
              ))}
              {papers.length === 0 ? (
                <tr><td colSpan={3} className="muted">No papers yet. <Link href="/generate">Generate one</Link>.</td></tr>
              ) : null}
            </tbody>
          </table>
        </div>
        {downloadError ? <p className="error-box">{downloadError}</p> : null}
      </section>
    </main>
  );
}

export default function StudentPage() {
  return (
    <RouteGuard roles={["student"]}>
      <StudentInner />
    </RouteGuard>
  );
}
