"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { getCourses, listDocuments, listGeneratedPapers, type Course, type DocumentRow, type GeneratedPaperRow } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function TeacherInner() {
  const { session } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [documents, setDocuments] = useState<DocumentRow[]>([]);
  const [papers, setPapers] = useState<GeneratedPaperRow[]>([]);

  useEffect(() => {
    if (!session) return;
    getCourses().then(setCourses).catch(() => setCourses([]));
    listDocuments(session.token).then(setDocuments).catch(() => setDocuments([]));
    listGeneratedPapers(session.token).then(setPapers).catch(() => setPapers([]));
  }, [session]);

  const subjectsCount = courses.reduce((acc, c) => acc + c.subjects.length, 0);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Teacher Workspace</span>
          <h1 className="headline">Hi {session?.user.full_name || session?.user.username} — let&apos;s make a paper.</h1>
          <p className="muted">
            Maintain the course catalog, ingest the source material your class needs, and generate grounded sample
            papers in a few clicks.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/generate">Generate paper</Link>
            <Link className="btn btn-secondary" href="/documents">Manage documents</Link>
            <Link className="btn btn-secondary" href="/courses">Manage courses</Link>
          </div>
        </div>
        <div className="panel">
          <span className="pill">At a glance</span>
          <div className="ops-grid">
            <div className="subpanel"><h3 className="metric">{courses.length}</h3><p className="muted small">Courses</p></div>
            <div className="subpanel"><h3 className="metric">{subjectsCount}</h3><p className="muted small">Subjects</p></div>
            <div className="subpanel"><h3 className="metric">{documents.length}</h3><p className="muted small">Documents</p></div>
            <div className="subpanel"><h3 className="metric">{papers.length}</h3><p className="muted small">Papers</p></div>
          </div>
        </div>
      </section>

      <section className="grid-two">
        <div className="panel">
          <span className="pill">Recent papers</span>
          <div className="table-shell">
            <table className="admin-table">
              <thead><tr><th>Title</th><th>Slug</th><th>Created</th></tr></thead>
              <tbody>
                {papers.slice(0, 5).map((p) => (
                  <tr key={p.id}>
                    <td>{p.title}</td>
                    <td>{p.slug}</td>
                    <td>{new Date(p.created_at).toLocaleString()}</td>
                  </tr>
                ))}
                {papers.length === 0 ? (
                  <tr><td colSpan={3} className="muted">No papers yet. <Link href="/generate">Generate one</Link>.</td></tr>
                ) : null}
              </tbody>
            </table>
          </div>
        </div>

        <div className="panel">
          <span className="pill">Recent documents</span>
          <div className="table-shell">
            <table className="admin-table">
              <thead><tr><th>Title</th><th>Type</th><th>Status</th></tr></thead>
              <tbody>
                {documents.slice(0, 5).map((d) => (
                  <tr key={d.id}>
                    <td>{d.title}</td>
                    <td>{d.source_type}</td>
                    <td><span className="status-pill">{d.status}</span></td>
                  </tr>
                ))}
                {documents.length === 0 ? (
                  <tr><td colSpan={3} className="muted">No documents yet. <Link href="/documents">Upload one</Link>.</td></tr>
                ) : null}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </main>
  );
}

export default function TeacherPage() {
  return (
    <RouteGuard roles={["teacher"]}>
      <TeacherInner />
    </RouteGuard>
  );
}
