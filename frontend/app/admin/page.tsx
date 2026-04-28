"use client";

import Link from "next/link";
import { useEffect, useState, useTransition } from "react";

import {
  getAdminCourses,
  getAdminDocuments,
  getAdminGeneratedPapers,
  getAdminOverview,
  type AdminOverview,
  type Course,
} from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

type AdminDocument = { id: number; title: string; source_type: string; status: string };
type AdminPaper = { id: number; title: string; slug: string; output_path: string };

function AdminInner() {
  const { session } = useAuth();
  const [overview, setOverview] = useState<AdminOverview | null>(null);
  const [courses, setCourses] = useState<Course[]>([]);
  const [documents, setDocuments] = useState<AdminDocument[]>([]);
  const [papers, setPapers] = useState<AdminPaper[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  useEffect(() => {
    if (!session) return;
    startTransition(async () => {
      try {
        const [o, c, d, p] = await Promise.all([
          getAdminOverview(session.token),
          getAdminCourses(session.token),
          getAdminDocuments(session.token),
          getAdminGeneratedPapers(session.token),
        ]);
        setOverview(o);
        setCourses(c);
        setDocuments(d);
        setPapers(p);
        setError(null);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load admin data");
      }
    });
  }, [session]);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Admin Console</span>
          <h1 className="headline">Run the platform.</h1>
          <p className="muted">
            You have full control. Manage users, content, and inspect every artifact the system has produced.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/admin/users">Manage users</Link>
            <Link className="btn btn-secondary" href="/courses">Manage courses</Link>
            <Link className="btn btn-secondary" href="/documents">Manage documents</Link>
            <Link className="btn btn-secondary" href="/generate">Generate paper</Link>
          </div>
        </div>
        <div className="panel">
          <span className="pill">Signed in</span>
          <p>
            <strong>{session?.user.full_name || session?.user.username}</strong>
          </p>
          <p className="muted mono-line">{session?.user.email}</p>
          <p>
            <span className="role-badge" data-role="admin">admin</span>
          </p>
        </div>
      </section>

      {error ? <p className="error-box">{error}</p> : null}
      {isPending ? <p className="muted">Loading...</p> : null}

      <section className="panel">
        <span className="pill">Platform totals</span>
        <div className="ops-grid">
          {Object.entries(overview?.totals || {}).map(([key, value]) => (
            <div className="subpanel" key={key}>
              <h3 className="metric">{value}</h3>
              <p className="muted small">{key.replaceAll("_", " ")}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="grid-two">
        <div className="panel">
          <span className="pill">Courses ({courses.length})</span>
          <div className="table-shell">
            <table className="admin-table">
              <thead>
                <tr><th>Name</th><th>Code</th><th>Subjects</th></tr>
              </thead>
              <tbody>
                {courses.slice(0, 8).map((course) => (
                  <tr key={course.id}>
                    <td>{course.name}</td>
                    <td>{course.code}</td>
                    <td>{course.subjects.length}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="panel">
          <span className="pill">Documents ({documents.length})</span>
          <div className="table-shell">
            <table className="admin-table">
              <thead>
                <tr><th>Title</th><th>Source</th><th>Status</th></tr>
              </thead>
              <tbody>
                {documents.slice(0, 8).map((doc) => (
                  <tr key={doc.id}>
                    <td>{doc.title}</td>
                    <td>{doc.source_type}</td>
                    <td><span className="status-pill">{doc.status}</span></td>
                  </tr>
                ))}
                {documents.length === 0 ? (
                  <tr><td colSpan={3} className="muted">No documents indexed yet.</td></tr>
                ) : null}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <section className="panel">
        <span className="pill">Generated papers ({papers.length})</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead>
              <tr><th>Title</th><th>Slug</th><th>Path</th></tr>
            </thead>
            <tbody>
              {papers.slice(0, 10).map((paper) => (
                <tr key={paper.id}>
                  <td>{paper.title}</td>
                  <td>{paper.slug}</td>
                  <td className="mono-cell">{paper.output_path}</td>
                </tr>
              ))}
              {papers.length === 0 ? (
                <tr><td colSpan={3} className="muted">No papers generated yet.</td></tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

export default function AdminPage() {
  return (
    <RouteGuard roles={["admin"]}>
      <AdminInner />
    </RouteGuard>
  );
}
