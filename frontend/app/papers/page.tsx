"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { downloadPaper, listGeneratedPapers, type GeneratedPaperRow } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function PapersInner() {
  const { session } = useAuth();
  const [papers, setPapers] = useState<GeneratedPaperRow[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!session) return;
    listGeneratedPapers(session.token)
      .then(setPapers)
      .catch((err) => setError(err instanceof Error ? err.message : "Failed to load papers"));
  }, [session]);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Generated papers</span>
          <h1 className="headline">All sample papers</h1>
          <p className="muted">
            Every paper produced by the platform appears here. Download the PDF or copy the slug for sharing.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/generate">Generate a new paper</Link>
          </div>
        </div>
        <div className="panel">
          <span className="pill">You</span>
          <p>
            <span className="role-badge" data-role={session!.user.role}>{session!.user.role}</span>{" "}
            {session!.user.full_name || session!.user.username}
          </p>
        </div>
      </section>

      {error ? <p className="error-box">{error}</p> : null}

      <section className="panel">
        <span className="pill">Papers ({papers.length})</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead>
              <tr><th>ID</th><th>Title</th><th>Slug</th><th>Created</th><th>Action</th></tr>
            </thead>
            <tbody>
              {papers.map((p) => (
                <tr key={p.id}>
                  <td>{p.id}</td>
                  <td>{p.title}</td>
                  <td>{p.slug}</td>
                  <td>{new Date(p.created_at).toLocaleString()}</td>
                  <td>
                    <button
                      className="btn btn-sm btn-primary"
                      onClick={async () => {
                        try {
                          await downloadPaper(session!.token, p.id, `${p.slug}.pdf`);
                        } catch (err) {
                          setError(err instanceof Error ? err.message : "Download failed");
                        }
                      }}
                    >
                      Download PDF
                    </button>
                  </td>
                </tr>
              ))}
              {papers.length === 0 ? (
                <tr><td colSpan={5} className="muted">No papers yet. <Link href="/generate">Generate the first one</Link>.</td></tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

export default function PapersPage() {
  return (
    <RouteGuard>
      <PapersInner />
    </RouteGuard>
  );
}
