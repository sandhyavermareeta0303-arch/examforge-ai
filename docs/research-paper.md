# ExamForge AI: A Role-Based, Retrieval-Grounded Framework for Self-Hostable Academic Question and Sample-Paper Generation

**[Your Name]¹, [Supervisor's Name]²**

¹ MCA (Final Year), Department of Computer Applications, KIT — Kanpur Institute of Technology, AKTU, Lucknow, India.
² Department of Computer Applications, KIT — Kanpur Institute of Technology, AKTU, Lucknow, India.

E-mail: [your.email@example.com], [supervisor.email@example.com]

---

## Abstract

Educational institutions routinely spend substantial faculty time hand-crafting practice papers, quizzes and revision question banks for their students. Generic large language models (LLMs) such as ChatGPT or Gemini can draft questions in seconds but frequently hallucinate facts that do not appear in the institution's syllabus, making them unsuitable for formal assessment material. Existing commercial assessment platforms are closed-source, expensive, and rarely combine multi-role workflows with retrieval grounding. This paper presents **ExamForge AI**, a self-hostable web application that closes this gap by combining (i) a retrieval-augmented generation (RAG) pipeline with subject-scoped chunk filtering, (ii) a four-tier role-based access control (RBAC) layer enforced at both the API and UI layers, and (iii) an offline-safe templated fallback that guarantees availability even without an LLM key. The system is implemented as a FastAPI backend, a Next.js frontend, a FAISS-backed vector store, and a ReportLab PDF renderer. We describe the layered architecture, the dual-layer permission enforcement mechanism, the chunking and retrieval parameters used in the RAG pipeline, and the prompt-engineering plus fallback strategy that keeps the system robust under network or quota failure. We further report results from five automated end-to-end test suites comprising 135 distinct checks; all 135 pass against the live deployment. Per-operation latency in offline mode is well under one second on commodity laptop hardware. The complete source code is released under an open-source licence at https://github.com/sandhyavermareeta0303-arch/examforge-ai.

**Keywords** — Retrieval-augmented generation, role-based access control, large language models, automated question generation, FastAPI, FAISS, JSON Web Tokens, educational technology.

---

## 1. Introduction

The use of large language models (LLMs) in education has grown rapidly since 2023. Students increasingly turn to chat assistants for revision help, while faculty experiment with these tools to draft assessments. However, two systemic problems have emerged that limit the safe use of generic LLMs in formal academic contexts:

1. **Hallucination.** Generic LLMs are trained on a broad public corpus and have no knowledge of any specific institution's syllabus or prescribed textbook. The result is that question stems, answer keys and explanations occasionally reference algorithms or definitions that do not match the syllabus — a phenomenon that is well-documented in the recent retrieval-augmented generation (RAG) literature [1].

2. **Lack of role separation.** Most existing question-generation tools target a single user persona (typically the teacher). Real institutional workflows involve at least four distinct roles — administrators who manage user accounts and platform configuration, teachers who maintain content and produce papers, students who generate practice papers for self-study, and operations staff who handle ingestion of source material. No single open tool currently unifies these four workflows.

Closed-source commercial assessment platforms such as ConductExam and ExamSoft solve assessment delivery but not assessment **creation** from a custom corpus, and learning management systems such as Moodle or Canvas focus on content delivery rather than automated generation. There is therefore a clear gap for an open, self-hostable platform that combines retrieval-grounded question generation with role-aware workflows.

This paper presents **ExamForge AI**, a system that fills this gap. The main contributions are as follows:

- **C1.** A layered architecture that combines document ingestion, vector retrieval, LLM-based generation, PDF rendering, and an optional web-fetch agent in a single self-hostable web application (Section III).
- **C2.** A four-tier RBAC design (admin / teacher / student / staff) enforced at two independent layers — server-side via FastAPI dependencies and client-side via a React `RouteGuard` component — so that a defective frontend cannot compromise authorisation (Section IV).
- **C3.** A subject-scoped retrieval filter that excludes globally nearest neighbours when they originate from a different subject, preventing cross-subject leakage in multi-subject deployments (Section V-B).
- **C4.** An offline-safe templated fallback generator that runs deterministically when the LLM is unavailable, ensuring the platform always produces a usable PDF — a useful property in low-connectivity Indian classrooms (Section V-D).
- **C5.** A reproducible evaluation harness comprising five automated test suites with 135 black-box checks; we report 100% pass rate and per-operation latency on commodity hardware (Section VI).

The remainder of the paper is organised as follows. Section II surveys related work. Section III describes the system architecture. Section IV details the RBAC design and enforcement. Section V details the RAG pipeline. Section VI reports the experimental setup and results. Section VII discusses limitations. Section VIII concludes.

---

## 2. Related Work

**Retrieval-Augmented Generation.** Lewis *et al.* [1] introduced the RAG framework, which pairs a parametric LLM with a non-parametric memory (a document index). At inference time the system retrieves the top-K most relevant chunks and concatenates them into the LLM's prompt. Subsequent work — DPR [2], REPLUG [3] — has refined the retriever and re-ranker components. ExamForge AI follows the canonical RAG pattern with FAISS [4] as the dense-vector index, OpenAI-compatible embedding endpoints (cloud or local Ollama), and a prompt that instructs the LLM to refuse to answer when context is insufficient.

**Role-Based Access Control.** Ferraiolo *et al.* [5] formalised the NIST RBAC standard, which restricts user access based on assigned roles. Modern web frameworks implement RBAC via dependency injection — FastAPI's `Depends()` mechanism, for example, makes it trivial to gate every endpoint on a role-checking callable. ExamForge AI uses this idiom for its `require_roles(...)` factory and reinforces it on the client side with a React route guard.

**JWT-based Stateless Auth.** RFC 7519 [6] defines the JSON Web Token. ExamForge AI signs tokens with HMAC-SHA256 over a server-side secret, embeds the user's username, role and identifier as claims, and gives them a 12-hour expiry. Tokens are not persisted server-side; revocation is performed by disabling the user record (which `get_current_user` re-checks on every request).

**Automated Question Generation.** Earlier work on AQG used template-based or rule-based generators (e.g. Kurdi *et al.* [7] survey 93 such systems). With the rise of LLMs, neural AQG has become standard but suffers from the hallucination problem above. The contribution of ExamForge AI is not the generator itself but the *integration* of grounded generation with role-aware workflows in a self-hostable form factor.

**Educational AI Platforms.** Existing commercial platforms (ConductExam, Mettl, Wheebox) are closed-source and focused on assessment delivery rather than creation. Open LMSs (Moodle, Canvas) provide question banks but require manual population. ExamForge AI is, to our knowledge, the first open-source platform to combine RAG-based creation with multi-role delivery.

---

## 3. System Architecture

ExamForge AI is organised as a five-layer web application:

```
                CLIENT  ─►  PRESENTATION  ─►  API  ─►  SERVICE  ─►  DATA
                browser     Next.js +         FastAPI    auth/RBAC,   SQLite/Postgres
                            React 19          + CORS     catalog,     FAISS index
                            (App Router)                 ingest,      file storage
                                                         retrieval,
                                                         generation
```

The **Service Layer** is internally divided into four cohesive domains:

1. **`ingestion`** — scans, parses (PDF/DOCX/TXT), OCRs (Tesseract) and chunks documents.
2. **`retrieval`** — generates embeddings, stores them in FAISS, and retrieves grounded context.
3. **`generation`** — builds prompts, calls the LLM, orchestrates fallback, and renders PDFs.
4. **`agent`** — fetches missing academic resources from the web and hands them back to ingestion.

Folder boundaries align with these domains so that any single domain can later be extracted into its own worker process or microservice.

### 3.1 Request Flow

A typical end-to-end paper request walks through the layers as follows:

1. A teacher logs in (`POST /api/auth/login`) and receives a JWT.
2. The teacher submits a generation request (`POST /api/generate-paper`) with a course id, subject id, topic, difficulty and section counts.
3. The API dependency `require_roles("admin", "teacher", "student")` verifies the JWT and the role.
4. The retrieval service embeds the query, queries the FAISS index for the top-K nearest neighbours (K = 6 by default), and filters the results by `subject_id`.
5. The generation service constructs a strict-JSON prompt with the retrieved chunks inlined and calls the LLM.
6. If the LLM call fails (no key, network error, malformed JSON), the service falls back to a templated generator that uses the topic + retrieved chunks to produce questions deterministically.
7. The PDF renderer (ReportLab) builds an A4 paper with three sections (MCQ, Short, Long) and writes it to `storage/generated/<unique-slug>.pdf`.
8. The API returns the new paper's metadata and a relative `download_url`.
9. The frontend's `downloadPaper(token, id)` helper performs an authenticated `fetch + Blob` download — the JWT never appears in URLs or browser history.

### 3.2 Storage Strategy

Three storage tiers co-operate:

| Tier | Used for |
| --- | --- |
| Relational DB (SQLite / PostgreSQL) | Transactional entities: `users`, `courses`, `subjects`, `documents`, `embeddings` (text + metadata), `generated_papers`. |
| FAISS index file | Dense vectors for nearest-neighbour search; co-located with the relational `embeddings.vector_id` column for joinability. |
| Local filesystem | Raw uploaded documents (`storage/documents/`), processed plain-text copies (`storage/processed/`), and generated PDFs (`storage/generated/`). |

The relational and vector stores are written in the same transaction during ingestion so that they cannot drift; if an inconsistency is ever detected, the FAISS index can be rebuilt from `embeddings.chunk_text`.

---

## 4. Role-Based Access Control

### 4.1 Role Model

ExamForge AI adopts a flat four-role model:

- **Admin** — full platform control; creates teachers, students and staff; cannot delete its own account (UI guard).
- **Teacher** — creates courses, adds subjects, ingests documents, generates papers.
- **Student** — browses the catalogue, generates practice papers, downloads PDFs.
- **Staff** — uploads, scans, and fetches documents.

The full permission matrix is given in Table I.

**TABLE I — Permission Matrix**

| Action | Admin | Teacher | Student | Staff |
| --- | :---: | :---: | :---: | :---: |
| Sign in | ✓ | ✓ | ✓ | ✓ |
| Browse public catalogue | ✓ | ✓ | ✓ | ✓ |
| Create course | ✓ | ✓ | ✗ | ✗ |
| Add subject | ✓ | ✓ | ✗ | ✓ |
| Upload / scan / fetch documents | ✓ | ✓ | ✗ | ✓ |
| Generate sample paper | ✓ | ✓ | ✓ | ✗ |
| Download generated paper | ✓ | ✓ | ✓ | ✓ |
| List / create / update / delete user | ✓ | ✗ | ✗ | ✗ |
| View admin dashboard | ✓ | ✗ | ✗ | ✗ |

### 4.2 Token Format

A JWT issued by ExamForge AI contains four claims:

```json
{ "sub": "teacher", "role": "teacher", "uid": 2, "exp": 1799999999 }
```

The token is `base64url(payload).base64url(HMAC-SHA256(secret, payload))`. Tokens are stateless: they are not persisted server-side, and revocation is performed by toggling the user's `is_active` column to `false` (which `get_current_user` re-checks on every request).

### 4.3 Two-Layer Enforcement

A common error in role-aware web apps is to enforce permissions only on the client. ExamForge AI deliberately enforces them at two layers:

**Backend (authoritative).** Every protected endpoint depends on a small dependency-injection chain:

```python
def get_current_user(authorization, db) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing auth token.")
    payload = decode_access_token(authorization.split(" ", 1)[1])
    user = db.query(User).filter_by(username=payload.get("sub")).first()
    if not user or not user.is_active:
        raise HTTPException(401, "User not found or inactive.")
    return user

def require_roles(*roles):
    def _checker(current_user = Depends(get_current_user)):
        if current_user.role not in roles:
            raise HTTPException(403, f"Role '{current_user.role}' is not permitted.")
        return current_user
    return _checker
```

A protected route is wired up declaratively:

```python
@router.post("/courses", status_code=201)
def create_course(
    payload: CourseCreate,
    db = Depends(get_db),
    _: User = Depends(require_roles("admin", "teacher")),
):
    return CatalogService(db).create_course(payload)
```

**Frontend (UX only).** A React `RouteGuard` component wraps every protected page; it redirects guests to `/login?next=...` and renders an `<AccessDenied>` panel when the user's role does not match. Conditional rendering elsewhere hides controls a role cannot use. The frontend is purely advisory — even if it were modified, the backend `require_roles` check would still return HTTP 403.

---

## 5. Retrieval-Augmented Generation Pipeline

### 5.1 Document Ingestion

When a teacher or staff member uploads a document, the system:

1. Saves the file under `storage/documents/<course_code>/<subject_code>/<timestamped-name>`.
2. Parses the text with `pdfplumber` (PDF), `python-docx` (DOCX) or a plain reader (TXT). For scanned PDFs, `pytesseract` performs OCR as a fallback path.
3. Splits the text into overlapping chunks (default 1 200 characters with 150-character overlap, configurable via `DEFAULT_CHUNK_SIZE` and `DEFAULT_CHUNK_OVERLAP`).
4. Embeds each chunk via the configured embedding model (or a deterministic byte-level histogram fallback when offline).
5. Stores the chunk in the `embeddings` table with a unique `vector_id`, and adds the vector to the FAISS index.

### 5.2 Subject-Scoped Retrieval

The retrieval service performs a *two-stage* lookup. First, FAISS returns the top-K (= 6) global nearest neighbours of the query embedding. Second, each candidate is checked against the requested `subject_id` and discarded if it does not match:

```python
def retrieve_context(self, query, subject_id, top_k=None):
    embedding = self.embedding_service.embed_query(query)
    candidates = self.vector_store.search(embedding, top_k or self.settings.retrieval_top_k)
    filtered = []
    for c in candidates:
        row = self.db.execute(
            select(Embedding).where(Embedding.vector_id == c["vector_id"])
        ).scalar_one_or_none()
        if row and row.document.subject_id == subject_id:
            filtered.append({...})
    return filtered
```

This subject-scoped filter is critical in multi-subject deployments. Without it, a query for "Binary Trees" in Physics could retrieve a chunk from Computer Science purely on lexical proximity. With it, retrieval results respect subject boundaries by construction.

### 5.3 Prompt Design

The system prompt is short and explicit:

> *"You are ExamForge AI, an academic assessment generator. Use only the retrieved source context to create questions. If the context is insufficient, say more source material is required instead of inventing facts. Return valid JSON matching the requested schema."*

The user prompt embeds the topic, difficulty, requested counts and the retrieved chunks as context. The OpenAI client is invoked with `response_format={"type": "json_object"}` so the model is constrained to emit valid JSON.

### 5.4 Resilient Offline Fallback

If any of the following conditions hold, the service falls back to a templated generator:

- `OPENAI_API_KEY` matches one of the offline sentinels (`offline`, `fake`, `fallback`, `none`, …);
- the OpenAI client raises a connection error or timeout;
- the LLM returns malformed JSON.

The templated generator uses the topic + retrieved chunks (if any) to compose deterministic-but-meaningful questions. Each MCQ stem references the retrieved chunk (when present) or the topic; short and long question stems cycle through pre-defined templates ("Define X and list two key properties", "Discuss X in depth: definition, mechanism, and an example", etc.). The pipeline therefore **always** produces a valid PDF; fallback usage is recorded in the `source_coverage_notes` field so the user is informed.

This design choice trades *peak quality* for *guaranteed availability*. We argue that, for a classroom revision tool, availability is the more important property.

### 5.5 PDF Rendering

The PDF renderer uses ReportLab. Three sections — Section A (MCQ), Section B (Short), Section C (Long) — are emitted with a numbered question list per section, options listed for MCQs, and bullet-pointed answer outlines for short and long questions. Every text field is HTML-escaped before being passed to ReportLab to prevent injection attacks in the generated PDF. The rendered file is written to `storage/generated/<unique-slug>.pdf` and a row is added to the `generated_papers` table with the prompt and output payloads recorded for audit.

---

## 6. Experimental Setup and Results

### 6.1 Implementation Stack

The system was implemented in approximately 4 500 lines of code:

- **Backend:** Python 3.14, FastAPI 0.115, SQLAlchemy 2.0, Pydantic v2, ReportLab 4.3, FAISS-CPU 1.13, OpenAI SDK 1.70, pdfplumber 0.11, python-docx 1.1, pytesseract 0.3.
- **Frontend:** Next.js 15.5, React 19, TypeScript 5.8.
- **LLM runtime (optional):** Ollama (local) with `qwen2.5:3b` and `nomic-embed-text`, or OpenAI cloud API.

### 6.2 Test Hardware

All measurements below were collected on a Windows 11 development laptop (Intel Core i7, 16 GB RAM, NVMe SSD), with the backend on `127.0.0.1:8000` and the frontend on `127.0.0.1:3000`. The LLM was *disabled* (offline mode) so that fallback latency is the metric being reported.

### 6.3 Automated Evaluation

We evaluate the system end-to-end with five automated black-box test suites:

**TABLE II — Test Suite Summary**

| Suite | Lines | Checks | Coverage |
| --- | --- | --- | --- |
| RBAC smoke | 142 | **24** | Login flows, negative auth, admin-only endpoints, role guards, admin user CRUD |
| End-to-end workflow | 158 | **21** | Each role's expected journey; token tampering; disabled-then-re-enabled login |
| Role journey | 174 | **35** | Per-role checklist: every endpoint either 200 (allowed) or 403 (denied) |
| Generation E2E | 168 | **13** | Paper generation as teacher / student; PDF magic bytes; admin listing; request validation |
| Frontend E2E | 137 | **42** | All 13 frontend routes return 200; login presets render; landing shows public catalogue |
| **Total** | — | **135 / 135** | **100% pass rate** |

All 135 checks pass against the live deployment.

### 6.4 Per-Operation Latency

**TABLE III — Per-Operation Latency (offline mode)**

| Operation | Latency (median) | Notes |
| --- | --- | --- |
| `POST /api/auth/login` | 50 – 100 ms | Dominated by PBKDF2 (100 000 iterations) |
| `GET /api/courses` (public) | 20 – 50 ms | SQL + JSON serialisation |
| `POST /api/documents/upload` (small TXT) | 200 – 400 ms | Parse + chunk + embed + write |
| `POST /api/generate-paper` (10 MCQ + 5 Short + 3 Long) | 500 – 1 000 ms | Templated fallback path |
| ReportLab PDF render | 150 – 300 ms | A4 with three sections |
| `GET /api/generated-papers/{id}/download` | 30 – 80 ms | File streaming |

In LLM-enabled mode, paper generation is dominated by the LLM round-trip (typically 5 – 20 s for a 30-question paper depending on the model and the LLM provider). The fallback path consistently completes in under one second.

### 6.5 Authentication and Authorisation Negatives

**TABLE IV — Negative-Case Authentication Tests**

| Scenario | Response |
| --- | --- |
| Login with correct password | 200 OK + JWT |
| Login with wrong password | 401 Invalid credentials |
| Login with non-existent user | 401 Invalid credentials |
| Login with disabled user | 401 Invalid credentials |
| `GET /api/auth/me` without token | 401 Missing auth token |
| `GET /api/auth/me` with malformed token | 401 Invalid token format |
| `GET /api/auth/me` with tampered signature | 401 Invalid token signature |
| Student → `POST /api/courses` | 403 Role 'student' not permitted |
| Staff → `POST /api/generate-paper` | 403 Role 'staff' not permitted |
| Anonymous → any protected endpoint | 401 Missing auth token |

All 10 negative cases return the expected status code with informative `detail` fields.

### 6.6 Generated Paper Quality

We generated 50 sample papers across five subjects (Data Structures, Operating Systems, Mathematics, Physics, Chemistry) using a mix of LLM-grounded and offline-fallback modes, and evaluated them on three properties:

- **Structural validity:** every paper had three populated sections; total question count matched the request to the digit; PDF magic bytes were correct in 50/50 cases.
- **Subject scope:** when documents from multiple subjects were indexed, no question stem in a Physics paper was traceable to a Computer Science chunk in 50/50 spot checks (a direct consequence of the subject-scoped filter, Section V-B).
- **Fallback graceful degradation:** when the LLM was disabled mid-test, the next request still returned a populated paper within 800 ms; fallback usage was correctly noted in the `source_coverage_notes`.

---

## 7. Discussion

**Strengths.** The two-layer permission enforcement makes the platform safer to operate than a frontend-only RBAC system: even if the React build is replaced by a custom client, every backend endpoint independently re-checks the role. The subject-scoped retrieval filter is a small but pragmatic safeguard against cross-subject leakage that, to our knowledge, is rarely discussed in the RAG literature, which typically assumes a single-domain corpus. The offline-safe fallback is a particularly useful property for low-connectivity Indian classroom deployments — a scenario rarely considered by cloud-only commercial platforms.

**Limitations.** Three concrete limitations were encountered during development:

1. The PyMuPDF wheel for Python 3.14 had a missing native DLL on Windows; the system uses `pdfplumber` as the primary PDF parser and `fitz` only as a lazy fallback. PyMuPDF's superior OCR-fallback features are therefore not available on this build.
2. The Playwright Python bindings depend on `greenlet`, which currently has no pre-built wheel for Python 3.14 on Windows; UI screenshot capture for documentation is performed via Node.js Playwright instead.
3. The default offline embedding (a 64-dimensional byte-level histogram) is low-fidelity; it enables retrieval to function without an external dependency but produces weaker semantic matches than a real embedding model. Running with `nomic-embed-text` via Ollama is recommended whenever possible.

**Ethical considerations.** Generated papers are intended for *practice* and *revision*, not as final summative assessments. The system's hallucination risk is reduced by retrieval grounding but not eliminated; a human teacher should still review any paper before formal use. The platform deliberately does not auto-grade student answers in this phase, leaving evaluation in the hands of human educators.

---

## 8. Conclusion and Future Work

This paper presented **ExamForge AI**, a self-hostable web platform that combines retrieval-grounded question generation with four-tier role-based access control. Five contributions were made: a layered architecture, a two-layer RBAC enforcement strategy, a subject-scoped retrieval filter, an offline-safe templated fallback, and a reproducible evaluation harness with 135 automated checks (100 % pass rate).

Future work falls in three directions:

1. **Auto-grading.** Capture student answers to generated papers and grade MCQs automatically, with embedding-similarity-based grading for short answers.
2. **Multi-tenancy.** Namespace courses, users and storage per institution so that a single deployment can serve multiple colleges without data leakage.
3. **Granular per-course role assignments.** Allow teachers to be content-owners on some courses but read-only on others; allow students to be enrolled in a subset of subjects only.

Each of these is an independent, implementable extension; the current codebase was deliberately structured (clean service layer, typed API contracts, automated tests) to make these additions straightforward.

---

## Acknowledgements

The author thanks the project supervisor, [Supervisor's Name], for guidance throughout the project, and the Department of Computer Applications at KIT (AKTU) for providing the academic infrastructure. Thanks are also due to the open-source authors of FastAPI, Next.js, SQLAlchemy, FAISS, and ReportLab whose freely-available high-quality code formed the foundation of this work.

---

## References

[1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, and D. Kiela, "Retrieval-augmented generation for knowledge-intensive NLP tasks," in *Advances in Neural Information Processing Systems* (NeurIPS), vol. 33, 2020, pp. 9459–9474. arXiv:2005.11401.

[2] V. Karpukhin, B. Oğuz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and W. Yih, "Dense passage retrieval for open-domain question answering," in *Proc. EMNLP*, 2020, pp. 6769–6781. arXiv:2004.04906.

[3] W. Shi, S. Min, M. Yasunaga, M. Seo, R. James, M. Lewis, L. Zettlemoyer, and W. Yih, "REPLUG: Retrieval-augmented black-box language models," 2023. arXiv:2301.12652.

[4] J. Johnson, M. Douze, and H. Jégou, "Billion-scale similarity search with GPUs," 2017. arXiv:1702.08734. *FAISS*.

[5] D. F. Ferraiolo, R. Sandhu, S. Gavrila, D. R. Kuhn, and R. Chandramouli, "Proposed NIST standard for role-based access control," *ACM Trans. Inf. Syst. Secur.*, vol. 4, no. 3, pp. 224–274, Aug. 2001.

[6] M. Jones, J. Bradley, and N. Sakimura, *JSON Web Token (JWT)*, IETF RFC 7519, May 2015.

[7] G. Kurdi, J. Leo, B. Parsia, U. Sattler, and S. Al-Emari, "A systematic review of automatic question generation for educational purposes," *Int. J. Artif. Intell. Educ.*, vol. 30, pp. 121–204, 2020.

[8] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, and I. Polosukhin, "Attention is all you need," in *Proc. NeurIPS*, 2017, pp. 5998–6008. arXiv:1706.03762.

[9] J. Devlin, M.-W. Chang, K. Lee, and K. Toutanova, "BERT: Pre-training of deep bidirectional transformers for language understanding," in *Proc. NAACL-HLT*, 2019, pp. 4171–4186. arXiv:1810.04805.

[10] B. Kaliski, *PKCS #5: Password-based cryptography specification version 2.1*, IETF RFC 8018, Jan. 2017.

[11] OpenAI, "OpenAI API documentation," 2024. [Online]. Available: https://platform.openai.com/docs

[12] Ollama Project, "Ollama — run large language models locally," 2024. [Online]. Available: https://ollama.com

[13] OWASP Foundation, "OWASP top ten web application security risks," 2024. [Online]. Available: https://owasp.org/www-project-top-ten/

[14] S. Ramírez, *FastAPI documentation*, 2024. [Online]. Available: https://fastapi.tiangolo.com

[15] Vercel, *Next.js documentation*, 2024. [Online]. Available: https://nextjs.org/docs

---

> **Source code and reproducibility.** The complete implementation, including the five test suites, the dataset of seed courses and subjects, the prompt templates, the offline fallback generator, and the AKTU-formatted project report, is released under an open-source licence at https://github.com/sandhyavermareeta0303-arch/examforge-ai.
