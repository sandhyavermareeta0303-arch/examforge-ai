"use client";

import { useEffect, useMemo, useState, useTransition } from "react";

import {
  getCourses,
  listDocuments,
  scanDocuments,
  uploadDocument,
  type Course,
  type DocumentRow,
} from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

function DocumentsInner() {
  const { session } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [documents, setDocuments] = useState<DocumentRow[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [info, setInfo] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const [courseId, setCourseId] = useState<number>(0);
  const [subjectId, setSubjectId] = useState<number>(0);
  const [file, setFile] = useState<File | null>(null);
  const [scanPath, setScanPath] = useState("");

  const refresh = () => {
    if (!session) return;
    listDocuments(session.token).then(setDocuments).catch(() => setDocuments([]));
  };

  useEffect(() => {
    getCourses().then(setCourses).catch(() => setCourses([]));
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [session?.token]);

  useEffect(() => {
    if (courses.length && !courseId) {
      setCourseId(courses[0].id);
      setSubjectId(courses[0].subjects[0]?.id ?? 0);
    }
  }, [courses, courseId]);

  const subjects = useMemo(() => {
    return courses.find((c) => c.id === courseId)?.subjects ?? [];
  }, [courses, courseId]);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Documents</span>
          <h1 className="headline">Source library</h1>
          <p className="muted">
            Upload PDFs, DOCX, or TXT files, or scan a local folder. Each document is parsed, chunked, and embedded
            for retrieval-grounded generation.
          </p>
        </div>
        <div className="panel">
          <span className="pill">Status</span>
          <div className="ops-grid">
            <div className="subpanel"><h3 className="metric">{documents.length}</h3><p className="muted small">Total</p></div>
            <div className="subpanel">
              <h3 className="metric">{documents.filter((d) => d.status === "indexed").length}</h3>
              <p className="muted small">Indexed</p>
            </div>
            <div className="subpanel">
              <h3 className="metric">{documents.filter((d) => d.status !== "indexed").length}</h3>
              <p className="muted small">Pending</p>
            </div>
          </div>
        </div>
      </section>

      {error ? <p className="error-box">{error}</p> : null}
      {info ? <p className="info-box">{info}</p> : null}

      <section className="panel">
        <span className="pill">Route ingestion to</span>
        <div className="form-grid">
          <label className="field">
            <span>Course</span>
            <select
              className="select"
              value={courseId}
              onChange={(e) => {
                const id = Number(e.target.value);
                setCourseId(id);
                const next = courses.find((c) => c.id === id);
                setSubjectId(next?.subjects[0]?.id ?? 0);
              }}
            >
              {courses.map((c) => (
                <option key={c.id} value={c.id}>{c.name}</option>
              ))}
            </select>
          </label>
          <label className="field">
            <span>Subject</span>
            <select className="select" value={subjectId} onChange={(e) => setSubjectId(Number(e.target.value))}>
              {subjects.map((s) => (
                <option key={s.id} value={s.id}>{s.name}</option>
              ))}
            </select>
          </label>
        </div>
      </section>

      <section className="grid-two">
        <div className="panel">
          <span className="pill">Upload one document</span>
          <label className="field full">
            <span>PDF, DOCX, or TXT</span>
            <input
              className="input"
              type="file"
              accept=".pdf,.docx,.txt"
              onChange={(e) => setFile(e.target.files?.[0] ?? null)}
            />
          </label>
          <div className="cta-row">
            <button
              className="btn btn-primary"
              disabled={isPending || !file || !courseId || !subjectId}
              onClick={() => {
                setError(null);
                setInfo(null);
                if (!file) return;
                startTransition(async () => {
                  try {
                    const data = await uploadDocument(session!.token, {
                      courseId,
                      subjectId,
                      file,
                    });
                    setInfo(`Uploaded "${data.title}".`);
                    setFile(null);
                    refresh();
                  } catch (err) {
                    setError(err instanceof Error ? err.message : "Upload failed");
                  }
                });
              }}
            >
              Upload and index
            </button>
          </div>
        </div>

        <div className="panel">
          <span className="pill">Scan local folder</span>
          <label className="field full">
            <span>Directory path on the backend host</span>
            <input
              className="input"
              value={scanPath}
              onChange={(e) => setScanPath(e.target.value)}
              placeholder="C:/path/to/folder"
            />
          </label>
          <div className="cta-row">
            <button
              className="btn btn-secondary"
              disabled={isPending || !scanPath || !courseId || !subjectId}
              onClick={() => {
                setError(null);
                setInfo(null);
                startTransition(async () => {
                  try {
                    const data = await scanDocuments(session!.token, {
                      courseId,
                      subjectId,
                      directoryPath: scanPath,
                    });
                    setInfo(`Indexed ${data.indexed} document(s) from local scan.`);
                    refresh();
                  } catch (err) {
                    setError(err instanceof Error ? err.message : "Scan failed");
                  }
                });
              }}
            >
              Scan and index
            </button>
          </div>
        </div>
      </section>

      <section className="panel">
        <span className="pill">All documents ({documents.length})</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead>
              <tr><th>ID</th><th>Title</th><th>Source</th><th>Status</th><th>Created</th></tr>
            </thead>
            <tbody>
              {documents.map((d) => (
                <tr key={d.id}>
                  <td>{d.id}</td>
                  <td>{d.title}</td>
                  <td>{d.source_type}</td>
                  <td><span className="status-pill">{d.status}</span></td>
                  <td>{new Date(d.created_at).toLocaleString()}</td>
                </tr>
              ))}
              {documents.length === 0 ? (
                <tr><td colSpan={5} className="muted">No documents yet — upload one above.</td></tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

export default function DocumentsPage() {
  return (
    <RouteGuard roles={["admin", "teacher", "staff"]}>
      <DocumentsInner />
    </RouteGuard>
  );
}
