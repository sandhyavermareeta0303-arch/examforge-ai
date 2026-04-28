"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

import { getCourses, getLLMStatus, type Course, type LLMStatus } from "../lib/api";
import { useAuth } from "../lib/auth-context";

const ROLE_HOMES = {
  admin: "/admin",
  teacher: "/teacher",
  student: "/student",
  staff: "/staff",
} as const;

export default function HomePage() {
  const router = useRouter();
  const { session, loaded } = useAuth();
  const [courses, setCourses] = useState<Course[]>([]);
  const [llmStatus, setLlmStatus] = useState<LLMStatus | null>(null);

  useEffect(() => {
    if (loaded && session) {
      router.replace(ROLE_HOMES[session.user.role]);
    }
  }, [loaded, session, router]);

  useEffect(() => {
    getCourses().then(setCourses).catch(() => setCourses([]));
    getLLMStatus().then(setLlmStatus).catch(() => setLlmStatus(null));
  }, []);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">ExamForge AI</span>
          <h1 className="headline">Turn source material into credible practice exams.</h1>
          <p className="muted">
            ExamForge ingests your documents, fetches missing sources, and generates grounded question sets through a
            retrieval-first pipeline. Access is gated by role-based permissions — admins, teachers, students, and staff
            each unlock the slice of the workspace that fits their job.
          </p>
          <div className="cta-row">
            <Link className="btn btn-primary" href="/login">
              Sign in
            </Link>
            <a className="btn btn-secondary" href="http://localhost:8000/docs">
              API Docs
            </a>
          </div>
        </div>

        <div className="stats">
          <div className="stat-card">
            <strong>Role-based access</strong>
            <p className="muted">Admin, teacher, student, and staff each see only the actions they own.</p>
          </div>
          <div className="stat-card">
            <strong>RAG-first generation</strong>
            <p className="muted">Questions are grounded in retrieved chunks instead of free-form prompts.</p>
          </div>
          <div className="stat-card">
            <strong>Multi-format ingestion</strong>
            <p className="muted">PDF, DOCX, TXT, plus OCR fallback for scanned material.</p>
          </div>
          <div className="stat-card">
            <strong>LLM runtime</strong>
            <p className="muted">
              {llmStatus ? `${llmStatus.provider} using ${llmStatus.model}` : "Loading model status..."}
            </p>
          </div>
        </div>
      </section>

      <section className="panel">
        <span className="pill">Public catalog ({courses.length} courses)</span>
        <p className="muted">Anyone can browse the catalog. Sign in to act on it.</p>
        <div className="table-shell">
          <table className="admin-table">
            <thead>
              <tr>
                <th>Course</th>
                <th>Code</th>
                <th>Subjects</th>
              </tr>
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
      </section>
    </main>
  );
}
