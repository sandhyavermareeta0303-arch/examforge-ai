"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { getCourses, listDocuments, type Course, type DocumentRow } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function StaffInner() {
  const { session } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [documents, setDocuments] = useState<DocumentRow[]>([]);

  useEffect(() => {
    if (!session) return;
    getCourses().then(setCourses).catch(() => setCourses([]));
    listDocuments(session.token).then(setDocuments).catch(() => setDocuments([]));
  }, [session]);

  const indexed = documents.filter((d) => d.status === "indexed").length;
  const pending = documents.filter((d) => d.status !== "indexed").length;

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Staff Workspace</span>
          <h1 className="headline">Keep the source library fresh.</h1>
          <p className="muted">
            Upload PDFs, scan local folders, or fetch sources from the web. Everything you ingest is chunked and
            embedded for the question-generation pipeline.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/documents">Manage documents</Link>
            <Link className="btn btn-secondary" href="/courses">Browse catalog</Link>
          </div>
        </div>
        <div className="panel">
          <span className="pill">Document status</span>
          <div className="ops-grid">
            <div className="subpanel"><h3 className="metric">{documents.length}</h3><p className="muted small">Total</p></div>
            <div className="subpanel"><h3 className="metric">{indexed}</h3><p className="muted small">Indexed</p></div>
            <div className="subpanel"><h3 className="metric">{pending}</h3><p className="muted small">Pending</p></div>
            <div className="subpanel"><h3 className="metric">{courses.length}</h3><p className="muted small">Courses</p></div>
          </div>
        </div>
      </section>

      <section className="panel">
        <span className="pill">What you can do</span>
        <ul className="role-list">
          <li>Upload PDF, DOCX, or TXT documents and route them to a course/subject.</li>
          <li>Scan a local folder and ingest every supported file in one step.</li>
          <li>Fetch documents from the web via the agent.</li>
        </ul>
        <p className="muted small">Generating papers is reserved for teachers and students.</p>
      </section>

      <section className="panel">
        <span className="pill">Recent documents</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead><tr><th>Title</th><th>Source</th><th>Status</th><th>Created</th></tr></thead>
            <tbody>
              {documents.slice(0, 10).map((d) => (
                <tr key={d.id}>
                  <td>{d.title}</td>
                  <td>{d.source_type}</td>
                  <td><span className="status-pill">{d.status}</span></td>
                  <td>{new Date(d.created_at).toLocaleString()}</td>
                </tr>
              ))}
              {documents.length === 0 ? (
                <tr><td colSpan={4} className="muted">No documents yet. <Link href="/documents">Upload one</Link>.</td></tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

export default function StaffPage() {
  return (
    <RouteGuard roles={["staff"]}>
      <StaffInner />
    </RouteGuard>
  );
}
