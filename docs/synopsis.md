# Project Synopsis

## ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator

---

**Submitted in partial fulfilment of the requirements for the degree of**
**Master of Computer Applications (MCA)**

| Field | Details |
| --- | --- |
| Submitted by | **[Your Name]** |
| Roll Number | **[Your Roll Number]** |
| Course | Master of Computer Applications (MCA) |
| Institute | KIT — Kanpur Institute of Technology |
| University | Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow |
| Project Supervisor | **[Supervisor's Name]** |
| Department | Department of Computer Applications |
| Academic Session | 2025 – 2026 |
| Repository | https://github.com/sandhyavermareeta0303-arch/examforge-ai |

---

## Table of Contents

1. [Title of the Project](#1-title-of-the-project)
2. [Introduction](#2-introduction)
3. [Need for the Study / Problem Statement](#3-need-for-the-study--problem-statement)
4. [Objectives of the Project](#4-objectives-of-the-project)
5. [Scope of the Project](#5-scope-of-the-project)
6. [Existing System and Its Limitations](#6-existing-system-and-its-limitations)
7. [Proposed System](#7-proposed-system)
8. [Feasibility Study](#8-feasibility-study)
9. [System Requirements](#9-system-requirements)
10. [Tools and Technologies Used](#10-tools-and-technologies-used)
11. [System Architecture and Methodology](#11-system-architecture-and-methodology)
12. [Modules of the System](#12-modules-of-the-system)
13. [Role-Based Access Control (RBAC) Design](#13-role-based-access-control-rbac-design)
14. [Database Design](#14-database-design)
15. [Data Flow Diagram (DFD)](#15-data-flow-diagram-dfd)
16. [REST API Design](#16-rest-api-design)
17. [Implementation Plan and Timeline](#17-implementation-plan-and-timeline)
18. [Testing Strategy](#18-testing-strategy)
19. [Security Considerations](#19-security-considerations)
20. [Expected Outcomes / Deliverables](#20-expected-outcomes--deliverables)
21. [Future Scope](#21-future-scope)
22. [Conclusion](#22-conclusion)
23. [References / Bibliography](#23-references--bibliography)

---

## 1. Title of the Project

**ExamForge AI** — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator using FastAPI, Next.js and Retrieval-Augmented Generation.

The project produces a full-stack, web-based academic-assessment platform that automates the creation of quizzes, question banks, and exam-style sample papers from real source documents (lecture notes, textbooks, syllabus PDFs). All actions are gated by a four-tier role-based access control (RBAC) system covering administrators, teachers, students and operations staff.

---

## 2. Introduction

In Indian higher and secondary education, faculty members spend a substantial portion of their academic year drafting practice papers, revision tests and quizzes for their students. The work is repetitive, syllabus-specific, and difficult to scale across multiple subjects, sections and difficulty levels. At the same time, students are increasingly turning to general-purpose Large Language Models (LLMs) such as ChatGPT for revision assistance — but these tools generate ungrounded answers that may not match the institution's syllabus and frequently hallucinate facts that were never in the course material.

**ExamForge AI** addresses both problems simultaneously. The system reads the same notes, textbooks and PDFs that a teacher uses, indexes them as searchable vector embeddings, and produces structured exam papers (multiple-choice questions, short answers, long answers) that are *grounded* in the actual source material via a Retrieval-Augmented Generation (RAG) pipeline. A four-tier RBAC layer ensures that each user — admin, teacher, student or staff — sees only the actions appropriate to their role.

The project is built as a modern web application: a Python FastAPI backend exposes a REST API secured by JSON Web Tokens (JWT), while a React/Next.js frontend renders a role-aware single-page experience. The system is offline-safe — it falls back to a templated generator when no LLM API key is configured, so it remains usable in low-connectivity classrooms.

---

## 3. Need for the Study / Problem Statement

The traditional process of preparing assessments has four chronic problems:

1. **Manual effort** — Drafting fresh question papers each term is repetitive and slow. A teacher with multiple subjects routinely spends 10 – 15 hours per term writing variants of the same questions.

2. **Hallucination in generic AI tools** — When teachers or students use ChatGPT-like tools, the model invents content that is not in the official syllabus. This can mislead students during revision and is unacceptable in formal assessment contexts.

3. **Lack of role separation in existing tools** — Most question-generation tools are built either for teachers only or for students only. A single platform that distinguishes admin, teacher, student and ingestion-staff workflows is rare in the open-source space.

4. **Closed-source commercial alternatives** — Tools like ConductExam or examsoft.com offer some features but are expensive, cloud-only, and do not allow on-premises deployment with the institution's own document corpus.

There is therefore a clear need for an open, self-hostable platform that combines **retrieval-grounded** generation with **role-aware** workflows. ExamForge AI fills this gap.

---

## 4. Objectives of the Project

The project sets out the following measurable objectives:

| # | Objective | Success Criterion |
| --- | --- | --- |
| O1 | Build a secure, web-based platform | FastAPI backend + Next.js frontend running on standard HTTPS, with JWT-based stateless authentication |
| O2 | Implement four-tier RBAC | Admin, Teacher, Student, Staff each see only authorised features; backend returns HTTP 403 for forbidden actions |
| O3 | Multi-format document ingestion | PDF, DOCX, TXT supported with OCR fallback for scanned PDFs |
| O4 | Retrieval-augmented question generation | Each question is grounded in retrieved chunks; offline fallback uses templated questions |
| O5 | Per-role tailored UI | Each role lands on its own workspace; controls hidden when role lacks permission |
| O6 | Downloadable PDF exam papers | ReportLab-rendered, exam-style PDF with Section A (MCQ), B (Short), C (Long) |
| O7 | Offline-safe operation | Pipeline produces a usable paper even without an OpenAI key |
| O8 | Automated end-to-end validation | ≥ 100 automated checks covering auth, RBAC, generation, and PDF download |

---

## 5. Scope of the Project

### 5.1 In Scope

- A web application accessible from desktop browsers (Chrome, Edge, Firefox).
- Login / logout with JWT-based authentication; PBKDF2-hashed passwords.
- Admin-managed user accounts (create / update role / disable / delete).
- Course and subject catalog management.
- Document ingestion via three paths: file upload, local folder scan, URL fetch.
- Embedding pipeline that chunks text and stores vectors in a FAISS index.
- Retrieval-grounded question and paper generation with per-role permission gating.
- PDF export of generated papers with one-click authenticated download.
- A role-aware navigation bar and dedicated workspaces for each of the four roles.
- Five automated test suites covering authentication, RBAC, end-to-end workflows, generation, and frontend routes.
- Documentation: README, UI guide with screenshots, project synopsis, and a 34-slide presentation deck.

### 5.2 Out of Scope

- Native mobile applications (Android / iOS).
- Real-time collaboration features (chat, simultaneous editing).
- Auto-grading of student submissions.
- Built-in subscription billing and payment processing.
- Multi-tenant institutional isolation (the system is single-tenant by design).
- Plagiarism detection across previously-generated papers.

---

## 6. Existing System and Its Limitations

| Existing Approach | Limitation |
| --- | --- |
| Manual paper drafting | Slow, repetitive, inconsistent quality across faculty members |
| Generic LLMs (ChatGPT, Gemini) | Ungrounded — generates content not present in the syllabus, leading to hallucinated facts |
| Commercial question banks (ConductExam, ExamSoft) | Expensive, closed-source, cloud-only, cannot operate on the institution's own document corpus |
| Learning Management Systems (Moodle, Canvas) | Focus on content delivery and grading, not on automated generation; question banks must be manually populated |
| Open question-bank scripts (e.g., Quizgen) | Lack RBAC, no retrieval grounding, limited to flat question lists, no PDF export |

None of the above combines retrieval-grounded generation, multi-role access control, and self-service paper export in a single open platform.

---

## 7. Proposed System

ExamForge AI proposes a unified web platform with the following design principles:

1. **Layered architecture** — Client layer (browser) → Presentation layer (Next.js) → API layer (FastAPI) → Service layer (auth, catalog, retrieval, generation) → Data layer (relational DB + FAISS + file storage).
2. **Stateless authentication** — JWT tokens carry the username, role and user-id. Tokens are HMAC-SHA256 signed with the project secret. Every protected endpoint depends on `get_current_user` or `require_roles(...)`.
3. **Retrieval-first generation** — Every paper request first retrieves the top-K most relevant chunks for the topic from the FAISS vector index, *then* asks the LLM to author questions using only that context.
4. **Resilient fallback** — If the LLM call fails (no key, network error, malformed JSON), the service falls back to a templated generator that uses the retrieved chunks plus the topic to produce sensible questions in the requested counts.
5. **Role-aware UI** — A React Context provider exposes the current session; a `RouteGuard` component redirects guests to `/login?next=...` and renders an `<AccessDenied>` panel for wrong-role visits.
6. **Comprehensive testing** — Five Python test scripts validate authentication, role permissions, end-to-end workflows, generation, and frontend route reachability.

---

## 8. Feasibility Study

### 8.1 Technical Feasibility

- The chosen stack (Python, FastAPI, SQLAlchemy, FAISS, Next.js, React, ReportLab) is mature, well-documented, and free of licensing fees.
- All system components run on commodity hardware. Development was carried out on a Windows machine; deployment can target any Linux server.
- The project does not require GPU resources — embedding can be performed via lightweight CPU models or external API.

### 8.2 Operational Feasibility

- The web-app interface is familiar to all stakeholders (teachers, students, admins).
- Existing document libraries can be ingested via folder scan in a single step.
- Generated PDFs use the standard exam format (sections, instructions, numbered questions).

### 8.3 Economic Feasibility

- All core dependencies are open-source.
- Storage requirement is small (text + small FAISS index + occasional PDF — typically less than 1 GB even for 1 000 documents).
- Optional LLM use can be deferred to a self-hosted Ollama runtime, eliminating per-call API costs.

The system is therefore feasible in all three dimensions.

---

## 9. System Requirements

### 9.1 Hardware (recommended minimum)

| Component | Specification |
| --- | --- |
| CPU | x86-64, 4 cores, 2.0 GHz or higher |
| RAM | 8 GB (16 GB recommended for large document corpora) |
| Disk | 5 GB free for application + storage |
| Network | Broadband connection (only required for cloud-LLM mode) |

### 9.2 Software

| Component | Specification |
| --- | --- |
| Operating System | Windows 10 / 11, Ubuntu 20.04+, macOS 12+ |
| Python | 3.11 or higher (developed on 3.14) |
| Node.js | 18 or higher (developed on 24) |
| Database | SQLite (development), PostgreSQL 14+ (production) |
| Optional LLM runtime | Ollama (self-hosted) or OpenAI API key |
| Optional OCR | Tesseract OCR 5 |

---

## 10. Tools and Technologies Used

### 10.1 Backend

- **Python 3.14** — primary language for the API and services.
- **FastAPI 0.115** — modern asynchronous web framework with built-in OpenAPI documentation.
- **Uvicorn** — ASGI server for running FastAPI in development and production.
- **SQLAlchemy 2.0** — ORM for relational data access; backend-agnostic (SQLite, PostgreSQL, MySQL).
- **Pydantic v2** — request and response validation, settings management.
- **Pydantic-Settings** — environment-driven configuration loaded from `.env`.
- **PBKDF2-HMAC-SHA256** (stdlib `hashlib`) — secure password hashing.
- **HMAC-SHA256** — JWT token signing.
- **ReportLab** — PDF generation library used for exam paper output.
- **PyMuPDF + pdfplumber** — PDF text extraction.
- **python-docx** — DOCX text extraction.
- **pytesseract** — OCR fallback for scanned PDFs.
- **httpx + BeautifulSoup4** — HTTP client and HTML parser for web fetch.
- **slugify** — URL-friendly slugs for generated papers.

### 10.2 Frontend

- **Next.js 15.5** — React framework with App Router and server components.
- **React 19** — UI library.
- **TypeScript 5.8** — static typing for the entire frontend.
- **React Context API** — global session state.
- **CSS-in-globals** — custom CSS variables for theming, no external UI library required.
- **Playwright** — headless-browser automation for capturing UI screenshots.

### 10.3 Retrieval / Generation

- **OpenAI Python SDK 1.70** — generic interface that also connects to OpenAI-compatible endpoints (Ollama, LiteLLM).
- **FAISS-CPU 1.13** — Facebook AI Similarity Search for nearest-neighbour retrieval.
- **NumPy** — vector mathematics.
- Templated fallback generator (custom, no external dependency).

### 10.4 Tools

- **Git + GitHub** — source-control and project hosting.
- **VS Code** — primary development IDE.
- **Postman / curl** — API testing during development.
- **Python-pptx** — generation of the project presentation deck.

---

## 11. System Architecture and Methodology

### 11.1 Layered Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                                │
│                       Web Browser (Chrome)                          │
└────────────────────────────────┬────────────────────────────────────┘
                                 │  HTTPS / JSON
┌────────────────────────────────▼────────────────────────────────────┐
│                      PRESENTATION LAYER                             │
│         Next.js App Router · React 19 · Auth Context                │
│              RouteGuard · Role-aware NavBar · Pages                 │
└────────────────────────────────┬────────────────────────────────────┘
                                 │  fetch + Bearer JWT
┌────────────────────────────────▼────────────────────────────────────┐
│                          API LAYER                                  │
│        FastAPI Router (/api) · CORS · Pydantic validators           │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│                       SERVICE LAYER                                 │
│  Auth + RBAC │ Catalog │ Documents │ Retrieval │ Generation         │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│                         DATA LAYER                                  │
│   Relational DB (SQLite/PostgreSQL) · FAISS Index · File Storage    │
└─────────────────────────────────────────────────────────────────────┘
```

### 11.2 Software Development Methodology

The project follows an **Iterative-Incremental** model:

1. **Inception** — gather requirements, define roles, draft schema.
2. **Iteration 1 — Auth + RBAC** — build user model, JWT auth, role guards, login UI.
3. **Iteration 2 — Catalog + Documents** — courses, subjects, document upload/scan/fetch.
4. **Iteration 3 — Retrieval** — embedding service, FAISS index, retrieval API.
5. **Iteration 4 — Generation** — LLM client, prompt design, fallback generator, PDF renderer.
6. **Iteration 5 — Role-aware UI** — dedicated workspaces, NavBar, RouteGuard, downloadPaper helper.
7. **Iteration 6 — Testing & Documentation** — automated test suites, UI guide, synopsis, presentation deck.

Each iteration ends with working code that is committed to the GitHub repository, ensuring continuous delivery of value.

---

## 12. Modules of the System

The system is organised into seven cohesive modules.

### Module 1 — Authentication & Session

- Endpoints: `POST /api/auth/login`, `GET /api/auth/me`.
- Service: `AuthService.login()` — verifies password, issues JWT (12-hour expiry).
- Frontend: `AuthProvider` React Context, `RouteGuard` component, `<AccessDenied>` panel.

### Module 2 — User Management (Admin only)

- Endpoints: `GET / POST / PATCH / DELETE /api/auth/users[/id]`.
- Service: `AuthService.create_user / update_user / delete_user / list_users`.
- Frontend: `/admin/users` page with create form and per-row role/status/delete controls.

### Module 3 — Catalog Management

- Endpoints: `GET / POST /api/courses`, `POST /api/subjects`.
- Service: `CatalogService.create_course / create_subject / list_courses`.
- Frontend: `/courses` page — public read, admin/teacher create-course form, admin/teacher/staff add-subject form.

### Module 4 — Document Ingestion

- Endpoints: `POST /api/documents/upload`, `POST /api/documents/scan`, `POST /api/fetch-documents`, `GET /api/documents`.
- Service: `DocumentService` (upload + parse + chunk + embed), `ScanService` (folder walk), `DocumentFetchService` (URL fetch).
- Frontend: `/documents` page with course/subject targeting, upload input, and folder-scan input.

### Module 5 — Retrieval

- Service: `EmbeddingService.embed_query`, `VectorStoreService.search`, `RetrievalService.retrieve_context`.
- Filters retrieval results by `subject_id` so cross-subject leakage cannot occur.

### Module 6 — Generation Pipeline

- Endpoints: `POST /api/generate-questions`, `POST /api/generate-paper`.
- Service: `GenerationService` — retrieves context, calls LLM (or fallback), assembles paper, renders PDF, persists row.
- Frontend: `/generate` page with form for course/subject/topic/difficulty/counts/instructions, and "Download PDF" button on the result panel.

### Module 7 — PDF Generation & Download

- Service: `PaperPdfGenerator` — uses ReportLab to build A4 paper with title, instructions, three sections, and source-coverage notes.
- Endpoints: `GET /api/generated-papers`, `GET /api/generated-papers/{id}/download`.
- Frontend: `downloadPaper(token, id, filename)` helper — performs `fetch` with Bearer header, blobs the response, and triggers a programmatic download.

---

## 13. Role-Based Access Control (RBAC) Design

Four roles are defined, each with a distinct workflow:

| Role | Primary Activity | Forbidden |
| --- | --- | --- |
| **Admin** | Manage users + content + system | (none — full access) |
| **Teacher** | Create courses, manage documents, generate papers | User management, admin dashboard |
| **Student** | Generate practice papers, browse catalog, download papers | All content management, user management |
| **Staff** | Upload, scan, and index documents | Generate papers, create courses, user management |

Permissions are enforced at two layers:

1. **Backend (authoritative)** — every protected endpoint depends on `require_roles(...)`. Forbidden requests receive HTTP 403 with a friendly error.
2. **Frontend (UX only)** — role-aware NavBar links, conditional buttons, and the `RouteGuard` component prevent users from even seeing controls they cannot operate.

| Action | Admin | Teacher | Student | Staff |
| --- | --- | --- | --- | --- |
| Login / view own profile | ✓ | ✓ | ✓ | ✓ |
| Browse public catalog | ✓ | ✓ | ✓ | ✓ |
| Generate sample paper | ✓ | ✓ | ✓ | ✗ |
| Download generated paper | ✓ | ✓ | ✓ | ✓ |
| Upload / scan / fetch documents | ✓ | ✓ | ✗ | ✓ |
| Create course | ✓ | ✓ | ✗ | ✗ |
| Add subject | ✓ | ✓ | ✗ | ✓ |
| List all users | ✓ | ✗ | ✗ | ✗ |
| Create / update / delete user | ✓ | ✗ | ✗ | ✗ |
| View admin dashboard | ✓ | ✗ | ✗ | ✗ |

---

## 14. Database Design

The system uses six core tables.

### 14.1 `users`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| username | VARCHAR(100) UNIQUE | |
| email | VARCHAR(255) UNIQUE | |
| password_hash | VARCHAR(255) | salt$base64-pbkdf2 |
| full_name | VARCHAR(255) | |
| role | VARCHAR(32) | one of admin / teacher / student / staff |
| is_active | BOOLEAN | disabled users cannot log in |
| created_at | TIMESTAMPTZ | |

### 14.2 `courses`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| name | VARCHAR(255) UNIQUE | |
| code | VARCHAR(100) UNIQUE | |
| description | TEXT | |
| created_at | TIMESTAMPTZ | |

### 14.3 `subjects`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| course_id | FK → courses | |
| name | VARCHAR(255) | |
| code | VARCHAR(100) | |
| description | TEXT | |
| created_at | TIMESTAMPTZ | |

### 14.4 `documents`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| course_id | FK → courses | |
| subject_id | FK → subjects | |
| title | VARCHAR(255) | |
| source_type | VARCHAR(50) | local / web / scan |
| source_url | TEXT | |
| file_path | TEXT | absolute path in `storage/` |
| processed_text_path | TEXT | path to extracted plain text |
| mime_type | VARCHAR(120) | |
| doc_metadata | JSON | |
| status | VARCHAR(50) | pending / indexed / failed |
| created_at | TIMESTAMPTZ | |

### 14.5 `embeddings`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| document_id | FK → documents | |
| chunk_index | INTEGER | |
| chunk_text | TEXT | |
| vector_id | VARCHAR(255) UNIQUE | matches the FAISS vector identifier |
| chunk_metadata | JSON | |
| created_at | TIMESTAMPTZ | |

### 14.6 `generated_papers`

| Column | Type | Notes |
| --- | --- | --- |
| id | INTEGER PK | |
| course_id | FK → courses | |
| subject_id | FK → subjects | |
| title | VARCHAR(255) | |
| slug | VARCHAR(255) UNIQUE | filename and URL-friendly identifier |
| output_path | TEXT | absolute path of the rendered PDF |
| prompt_payload | JSON | request payload (audit trail) |
| output_payload | JSON | structured paper sections |
| created_at | TIMESTAMPTZ | |

The **vector** representation of each chunk lives in the FAISS index file (`storage/faiss.index`); the relational `embeddings` table stores the human-readable chunk text plus the `vector_id` that joins the two.

---

## 15. Data Flow Diagram (DFD)

### 15.1 Level 0 (Context Diagram)

```
[User] ──> { ExamForge AI System } ──> [Generated PDF Paper]
                       │
                       └──> [Source Document Library]
```

### 15.2 Level 1

```
[Teacher / Staff]──┐                                     ┌──> D1: Users + Roles
                   │                                     │
                   ├──> 1.0 Authenticate ────────────────┤
                   │                                     │
                   ├──> 2.0 Ingest Documents ────────────┼──> D3: Documents + Chunks
                   │                                     │    D4: FAISS Vector Index
[Student / Teacher]┤                                     │
                   ├──> 3.0 Generate Paper ──────────────┼──> D5: Generated Papers (PDF)
                   │                                     │    D2: Courses + Subjects
[Admin]            │                                     │
                   └──> 4.0 Manage Users ────────────────┴──> D1
```

External entities (teachers, staff, students, admin) interact with four core processes; data moves between processes and five data stores.

---

## 16. REST API Design

The system exposes 23 REST endpoints under the `/api` prefix.

| Module | Method | Endpoint | Access |
| --- | --- | --- | --- |
| Auth | POST | `/api/auth/login` | public |
| Auth | GET | `/api/auth/me` | any authenticated |
| Auth | GET | `/api/auth/users` | admin |
| Auth | POST | `/api/auth/users` | admin |
| Auth | PATCH | `/api/auth/users/{id}` | admin |
| Auth | DELETE | `/api/auth/users/{id}` | admin |
| Catalog | GET | `/api/courses` | public |
| Catalog | POST | `/api/courses` | admin / teacher |
| Catalog | POST | `/api/subjects` | admin / teacher / staff |
| Documents | GET | `/api/documents` | any authenticated |
| Documents | POST | `/api/documents/upload` | admin / teacher / staff |
| Documents | POST | `/api/documents/scan` | admin / teacher / staff |
| Documents | POST | `/api/fetch-documents` | admin / teacher / staff |
| Generation | POST | `/api/generate-questions` | admin / teacher / student |
| Generation | POST | `/api/generate-paper` | admin / teacher / student |
| Generation | GET | `/api/generated-papers` | any authenticated |
| Generation | GET | `/api/generated-papers/{id}/download` | any authenticated |
| System | GET | `/api/system/llm-status` | public |
| Admin | POST | `/api/admin/login` | public (legacy) |
| Admin | GET | `/api/admin/overview` | admin |
| Admin | GET | `/api/admin/courses` | admin |
| Admin | GET | `/api/admin/documents` | admin |
| Admin | GET | `/api/admin/generated-papers` | admin |

The full OpenAPI specification is available at `http://localhost:8000/docs` (Swagger UI) when the backend is running.

---

## 17. Implementation Plan and Timeline

| Phase | Duration | Activities |
| --- | --- | --- |
| **Phase 1 — Setup** | Week 1 | Repository scaffolding, virtual environment, dependency selection, `.env` + base configuration. |
| **Phase 2 — Authentication & RBAC** | Week 2 – 3 | User model, JWT helper, login endpoint, role-guard dependencies, login UI, RouteGuard. |
| **Phase 3 — Catalog & Documents** | Week 4 – 5 | Courses + subjects + documents models, upload/scan/fetch endpoints, parsers, storage service. |
| **Phase 4 — Embedding & Retrieval** | Week 6 | Embedding service, FAISS index integration, retrieval API, chunk metadata. |
| **Phase 5 — Generation Pipeline** | Week 7 – 8 | LLM client, prompt design, fallback generator, PDF renderer, generation endpoint. |
| **Phase 6 — Role-Aware Frontend** | Week 9 – 10 | Per-role workspaces, NavBar, dashboard cards, downloadPaper helper, error states. |
| **Phase 7 — Testing & Documentation** | Week 11 | Five automated test suites, UI guide markdown with screenshots, synopsis, presentation deck. |
| **Phase 8 — Submission** | Week 12 | GitHub publication, project demo preparation, viva readiness. |

---

## 18. Testing Strategy

### 18.1 Test Suites

| Suite | File | Checks | Coverage |
| --- | --- | --- | --- |
| **RBAC smoke** | `scripts/rbac_smoke_test.py` | 24 | Login flows · negative auth · admin-only endpoints · role guards · admin user CRUD. |
| **End-to-end workflow** | `scripts/e2e_workflow_test.py` | 21 | Each role's expected journey + token tampering + disabled-then-re-enabled login cycle. |
| **Role journey** | `scripts/role_journey_test.py` | 35 | Granular per-role checklist: every endpoint either 200 (allowed) or 403 (denied). |
| **Generation E2E** | `scripts/generation_e2e_test.py` | 13 | Paper generation as teacher / student · PDF magic bytes · admin listing · request validation. |
| **Frontend E2E** | `scripts/frontend_e2e_test.py` | 42 | All 13 frontend routes return 200 · login presets render · landing shows public catalog. |

**Total: 135 / 135 automated checks pass against the live deployment.**

### 18.2 Testing Levels

- **Unit testing** — performed implicitly through Pydantic validators and SQLAlchemy ORM.
- **Integration testing** — the five suites above hit the running FastAPI service via HTTP.
- **System testing** — the generation suite drives a complete login → generate → download cycle.
- **User acceptance testing** — manual verification against the demo accounts (admin, teacher, student, staff).

---

## 19. Security Considerations

1. **Password storage** — PBKDF2-HMAC-SHA256 with a per-user 16-byte random salt and 100 000 iterations. Hashed values stored as `salt$base64-derived` in the database.
2. **Token signing** — HMAC-SHA256 over the project's `SECRET_KEY` (loaded from `.env`). Tampered signatures result in HTTP 401.
3. **Token lifetime** — 12 hours. Frontend keeps the token only in `localStorage`; never embeds it in URLs.
4. **Role enforcement** — every mutating endpoint requires `require_roles(...)` dependency. Wrong-role requests receive HTTP 403 with a friendly detail.
5. **Input validation** — Pydantic schemas validate every request body. Invalid `difficulty`, `role`, or count values are rejected with HTTP 422.
6. **PDF rendering** — every text field is HTML-escaped before being passed to ReportLab to prevent injection attacks in the generated PDF.
7. **Secrets in source control** — `.gitignore` excludes `.env`, SQLite databases, uploaded source documents, and generated PDFs.
8. **CORS** — restricted to the configured frontend origin (`http://127.0.0.1:3000` by default).
9. **Authenticated downloads** — PDF download uses `fetch` with `Authorization: Bearer …` and returns a Blob, instead of a plain `<a href>` that would leak the URL pattern without auth.

---

## 20. Expected Outcomes / Deliverables

1. A fully working web application running on `http://localhost:3000` (frontend) and `http://localhost:8000` (backend).
2. A REST API with 23 endpoints documented via FastAPI's auto-generated Swagger UI at `/docs`.
3. A four-role RBAC system with seeded demo accounts (`admin / teacher / student / staff`).
4. Five automated test suites with **135 / 135 passing checks**.
5. A GitHub repository at https://github.com/sandhyavermareeta0303-arch/examforge-ai containing the full source code, ignoring secrets and binary artefacts.
6. A 374-line UI guide (`docs/ui-guide.md`) with screenshots of every screen and per-button action documentation.
7. A 34-slide PowerPoint presentation (`docs/ExamForge-AI-Project-Presentation.pptx`) suitable for the project viva.
8. This synopsis document (`docs/synopsis.md`).

---

## 21. Future Scope

The current system is feature-complete for the project's stated objectives. Future enhancements that build on the existing foundation include:

1. **Auto-grading** — capture student answers to generated papers and grade MCQs automatically (and short answers via embedding similarity to model answers).
2. **Multi-tenant institutional support** — namespace courses, users, and storage per institution so multiple colleges can share one deployment.
3. **Granular per-course role assignments** — allow `teacher_X` to be the owner of `Course Y` but read-only on `Course Z`.
4. **Difficulty calibration** — feedback loop that adjusts question difficulty based on aggregated student performance.
5. **Mobile-first responsive design** or a React Native companion app.
6. **Plagiarism / duplicate-question detection** across the generated-papers corpus.
7. **Background task queue** (Celery / RQ) for ingestion of large documents without blocking the API thread.
8. **Token refresh + revocation list** for true server-side logout and session revocation.
9. **LMS integration** (Moodle, Google Classroom) via REST or LTI standard.
10. **Voice-driven generation** — accept a spoken topic from a student and stream the resulting paper.

---

## 22. Conclusion

ExamForge AI demonstrates how a modern, layered web stack can be combined with retrieval-augmented generation to solve a concrete academic workflow problem — the laborious manual creation of practice exam papers. The four-tier RBAC layer ensures that the same platform serves administrators, teachers, students and ingestion-staff with appropriately tailored experiences, while the offline-safe templated fallback keeps the system useful even in low-connectivity classrooms.

The project delivers measurable outcomes: a complete REST API, a fully role-aware frontend, automated test coverage of 135 checks across five suites, polished documentation, and a presentation-ready slide deck. The codebase is organised by concern (api / services / models / schemas) and ships with reproducible build scripts, screenshots and guides — making it ready to be extended into the future-scope items listed above.

---

## 23. References / Bibliography

[1] Sebastián Ramírez. **FastAPI** — Modern, fast (high-performance) web framework for building APIs with Python. Available: https://fastapi.tiangolo.com

[2] Vercel. **Next.js Documentation** — The React framework for production. Available: https://nextjs.org/docs

[3] Mike Bayer et al. **SQLAlchemy 2.0 Documentation** — The Python SQL toolkit and Object Relational Mapper. Available: https://docs.sqlalchemy.org

[4] Samuel Colvin et al. **Pydantic v2 Documentation** — Data validation and settings management using Python type hints. Available: https://docs.pydantic.dev

[5] ReportLab Inc. **ReportLab User Guide** — Open-source library for creating PDFs in Python. Available: https://www.reportlab.com/docs/reportlab-userguide.pdf

[6] J. Johnson, M. Douze, H. Jégou. **Billion-scale similarity search with GPUs**. arXiv:1702.08734. 2017. (FAISS paper.) Available: https://engineering.fb.com/2017/03/29/data-infrastructure/faiss-a-library-for-efficient-similarity-search/

[7] OpenAI. **OpenAI API Documentation**. Available: https://platform.openai.com/docs

[8] **Ollama** — Run large language models locally. Available: https://ollama.com

[9] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, D. Kiela. **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks**. arXiv:2005.11401. NeurIPS 2020.

[10] Internet Engineering Task Force. **RFC 7519 — JSON Web Token (JWT)**. May 2015. Available: https://datatracker.ietf.org/doc/html/rfc7519

[11] Internet Engineering Task Force. **RFC 8018 — PKCS #5: Password-Based Cryptography Specification Version 2.1**. January 2017. Available: https://datatracker.ietf.org/doc/html/rfc8018

[12] OWASP Foundation. **OWASP Top Ten Web Application Security Risks**. Available: https://owasp.org/www-project-top-ten/

[13] Roman Pichler. **Agile Project Management with Scrum**. Pearson Education, 2010 — referenced for the iterative-incremental methodology used in this project.

[14] Pankaj Jalote. **An Integrated Approach to Software Engineering**. Springer, 3rd Edition, 2005 — referenced for SDLC, DFD, and use-case diagrams.

[15] Ian Sommerville. **Software Engineering**. Pearson, 10th Edition, 2015 — referenced for software architecture and testing strategies.

---

> *"Submitted in partial fulfilment of the requirements for the degree of Master of Computer Applications, KIT, AKTU Lucknow."*

> **[Your Name]** · **[Your Roll Number]** · MCA · 2025 – 2026
