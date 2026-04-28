"use client";

import Link from "next/link";
import { Suspense, useEffect, useMemo, useState, useTransition } from "react";
import { useSearchParams } from "next/navigation";

import { downloadPaper, generatePaper, getCourses, getLLMStatus, type Course, type LLMStatus } from "../../lib/api";
import { useAuth } from "../../lib/auth-context";
import { RouteGuard } from "../../components/route-guard";

type PaperResult = { download_url?: string; paper?: { id?: number; title?: string; output_path?: string } } | null;

function GenerateInner() {
  const { session } = useAuth();
  const searchParams = useSearchParams();
  const initialCourse = Number(searchParams?.get("course")) || 0;

  const [courses, setCourses] = useState<Course[]>([]);
  const [llm, setLlm] = useState<LLMStatus | null>(null);

  const [courseId, setCourseId] = useState<number>(initialCourse);
  const [subjectId, setSubjectId] = useState<number>(0);
  const [topic, setTopic] = useState("Binary Trees");
  const [difficulty, setDifficulty] = useState("medium");
  const [title, setTitle] = useState("Practice Paper");
  const [instructions, setInstructions] = useState("Attempt all questions.");
  const [mcq, setMcq] = useState(10);
  const [short, setShort] = useState(5);
  const [long, setLong] = useState(3);
  const [result, setResult] = useState<PaperResult>(null);
  const [error, setError] = useState<string | null>(null);
  const [activity, setActivity] = useState("Configure the paper, then click Generate.");
  const [isPending, startTransition] = useTransition();

  useEffect(() => {
    getCourses().then(setCourses).catch(() => setCourses([]));
    getLLMStatus().then(setLlm).catch(() => setLlm(null));
  }, []);

  useEffect(() => {
    if (courses.length === 0) return;
    if (!courseId || !courses.find((c) => c.id === courseId)) {
      setCourseId(courses[0].id);
      setSubjectId(courses[0].subjects[0]?.id ?? 0);
    } else if (!subjectId) {
      const next = courses.find((c) => c.id === courseId);
      setSubjectId(next?.subjects[0]?.id ?? 0);
    }
  }, [courses, courseId, subjectId]);

  const subjects = useMemo(() => {
    return courses.find((c) => c.id === courseId)?.subjects ?? [];
  }, [courses, courseId]);

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">Generate</span>
          <h1 className="headline">Build a sample paper</h1>
          <p className="muted">
            Pick a course, subject, and topic. The pipeline retrieves grounded chunks from your indexed documents and
            asks the LLM to compose a paper with MCQs, short, and long questions.
          </p>
        </div>
        <div className="panel">
          <span className="pill">LLM</span>
          <p className="muted small">
            {llm ? `${llm.provider} · ${llm.model}` : "loading..."}
          </p>
          <p className="muted small">{llm?.base_url || "Offline fallback"}</p>
          <span className={`status-dot ${llm?.configured ? "online" : "offline"}`}>
            {llm?.configured ? "Configured" : "Fallback"}
          </span>
        </div>
      </section>

      <section className="panel">
        <span className="pill">Paper configuration</span>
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
          <label className="field">
            <span>Topic</span>
            <input className="input" value={topic} onChange={(e) => setTopic(e.target.value)} />
          </label>
          <label className="field">
            <span>Difficulty</span>
            <select className="select" value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </label>
          <label className="field">
            <span>Paper title</span>
            <input className="input" value={title} onChange={(e) => setTitle(e.target.value)} />
          </label>
          <label className="field">
            <span>MCQ count</span>
            <input className="input" type="number" min={0} max={50} value={mcq} onChange={(e) => setMcq(Number(e.target.value))} />
          </label>
          <label className="field">
            <span>Short questions</span>
            <input className="input" type="number" min={0} max={30} value={short} onChange={(e) => setShort(Number(e.target.value))} />
          </label>
          <label className="field">
            <span>Long questions</span>
            <input className="input" type="number" min={0} max={20} value={long} onChange={(e) => setLong(Number(e.target.value))} />
          </label>
          <label className="field full">
            <span>Instructions</span>
            <textarea className="textarea" value={instructions} onChange={(e) => setInstructions(e.target.value)} />
          </label>
        </div>

        <div className="cta-row">
          <button
            className="btn btn-primary"
            disabled={isPending || !courseId || !subjectId}
            onClick={() => {
              setError(null);
              startTransition(async () => {
                try {
                  setActivity("Generating paper...");
                  const data = await generatePaper(session!.token, {
                    course_id: courseId,
                    subject_id: subjectId,
                    topic,
                    difficulty,
                    title,
                    instructions,
                    mcq_count: mcq,
                    short_count: short,
                    long_count: long,
                  });
                  setResult(data);
                  setActivity(`Generated: ${data.paper?.title || title}`);
                } catch (err) {
                  setError(err instanceof Error ? err.message : "Generation failed");
                  setActivity("Generation failed.");
                }
              });
            }}
          >
            {isPending ? "Working..." : "Generate paper"}
          </button>
          <Link className="btn btn-secondary" href="/papers">View all papers</Link>
        </div>

        <p className="muted">{activity}</p>
        {error ? <p className="error-box">{error}</p> : null}
      </section>

      {result?.paper ? (
        <section className="panel">
          <span className="pill">Latest output</span>
          <h2>{result.paper.title}</h2>
          {result.paper.id ? (
            <div className="cta-row">
              <button
                className="btn btn-primary"
                onClick={async () => {
                  try {
                    await downloadPaper(
                      session!.token,
                      result.paper!.id!,
                      `${result.paper!.title || "paper"}.pdf`
                    );
                  } catch (err) {
                    setError(err instanceof Error ? err.message : "Download failed");
                  }
                }}
              >
                Download PDF
              </button>
            </div>
          ) : null}
          {result.paper.output_path ? <p className="mono-line">{result.paper.output_path}</p> : null}
        </section>
      ) : null}
    </main>
  );
}

export default function GeneratePage() {
  return (
    <Suspense
      fallback={
        <main className="page-shell">
          <div className="panel center-content">
            <p className="muted">Loading workspace...</p>
          </div>
        </main>
      }
    >
      <RouteGuard roles={["admin", "teacher", "student"]}>
        <GenerateInner />
      </RouteGuard>
    </Suspense>
  );
}
