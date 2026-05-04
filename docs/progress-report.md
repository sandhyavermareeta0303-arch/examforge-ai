# Project Progress Report

## ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator

**Submitted in partial fulfilment of the requirements for the degree of**
**Master of Computer Applications (MCA)**

| Field | Details |
| --- | --- |
| Project Title | ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator |
| Project Type | Group Project (Team of 5) |
| Programme | Master of Computer Applications (MCA) |
| Institute | KIT — Kanpur Institute of Technology |
| University | Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow |
| Project Supervisor | **[Supervisor's Name]** |
| Department | Department of Computer Applications |
| Academic Session | 2025 – 2026 |
| Report Date | 03 May 2026 |
| Reporting Period | Inception to current iteration (Iteration 7 of 8) |
| Repository | https://github.com/sandhyavermareeta0303-arch/examforge-ai |

---

## Team Members

| # | Name | Role | Primary Responsibilities |
| --- | --- | --- | --- |
| 1 | **Km Sandhya Kumari** | **Team Lead and Major Developer** | System architecture, backend (FastAPI), RBAC design and implementation, retrieval-augmented generation pipeline, database schema, authentication and authorisation, integration of all modules, automated testing, deployment, GitHub administration, viva preparation. |
| 2 | Varnika Bhatnagar | Frontend Developer | Next.js + React 19 frontend, role-aware workspaces (admin / teacher / student / staff dashboards), navigation bar, login + logout flows, route guards, CSS theming, responsive layout. |
| 3 | Gaurav | Document Ingestion Engineer | Multi-format parsers (PDF via pdfplumber, DOCX via python-docx, TXT, OCR via pytesseract), document upload + scan + URL-fetch endpoints, file storage service, course / subject catalogue. |
| 4 | Vishal | QA and Documentation | Five automated test suites (135 checks total), Playwright-based UI screenshot capture, UI guide, API examples, glossary, troubleshooting matrix, presentation deck. |
| 5 | Pratush | LLM and PDF Engineer | OpenAI / Ollama integration, prompt engineering, offline-safe templated fallback generator, ReportLab-based PDF rendering, authenticated download flow, LLM status endpoint. |

> *Note: Km Sandhya Kumari has the major share of the project work — design, integration and the most technically complex modules (RBAC + RAG + automated testing) — while the other four members contributed in well-defined supporting tracks.*

---

## 1. Project Aim

To design and develop a self-hostable web platform that:

- generates retrieval-grounded sample exam papers from an institution's own document corpus,
- exposes a role-aware user experience for administrators, teachers, students and staff,
- is offline-safe (works without an LLM key by falling back to a templated generator), and
- is validated by automated end-to-end test suites.

---

## 2. Reporting Summary at a Glance

| Metric | Value |
| --- | --- |
| Iterations planned | 8 |
| Iterations completed | **7 of 8** (Iteration 7 = Testing & Documentation) |
| Modules planned | 7 |
| Modules completed | **7 of 7** (Auth, RBAC, Catalog, Documents, Retrieval, Generation, PDF) |
| REST endpoints exposed | 23 |
| Frontend routes | 13 |
| Roles supported | 4 (admin, teacher, student, staff) |
| Automated checks | **135 / 135 PASS** across 5 suites |
| Lines of code (backend + frontend) | ≈ 4 500 |
| GitHub commits to date | 8 (visible at the public repository) |
| Documentation produced | README, synopsis (650 lines), project report (3 292 lines), research paper (384 lines), UI guide, API examples, presentation (34 slides), this progress report |
| Status | **On track for submission in Iteration 8** |

---

## 3. Iteration-Wise Progress

The project followed an Iterative-Incremental SDLC of 8 iterations of approximately one to two weeks each. The status of each iteration as of the report date is given below.

| # | Iteration | Duration | Status | Key Deliverables |
| --- | --- | --- | --- | --- |
| 1 | Inception | Week 1 | **Completed** | Repository scaffolding, virtual environment, dependency selection, base `.env` configuration, initial project structure. |
| 2 | Authentication & RBAC | Week 2 – 3 | **Completed** | User model, JWT helper (HMAC-SHA256), PBKDF2 password hashing, login endpoint, `require_roles(...)` dependency, login UI, `<RouteGuard>` component, four-role permission matrix. |
| 3 | Catalog & Documents | Week 4 – 5 | **Completed** | Courses + subjects + documents models, upload / scan / fetch endpoints, multi-format parsers, OCR fallback, file storage service. |
| 4 | Embedding & Retrieval | Week 6 | **Completed** | Embedding service, FAISS index integration, retrieval API, subject-scoped chunk filter, chunk metadata. |
| 5 | Generation Pipeline | Week 7 – 8 | **Completed** | OpenAI / Ollama LLM client, prompt design, offline-safe templated fallback generator, ReportLab-based PDF renderer, `/api/generate-paper` endpoint, slug-uniqueness handling. |
| 6 | Role-Aware Frontend | Week 9 – 10 | **Completed** | Per-role workspaces (admin / teacher / student / staff), NavBar with role-aware links, dashboard cards, `downloadPaper(token, id)` helper for authenticated PDF downloads, error states. |
| 7 | Testing & Documentation | Week 11 | **Completed** | Five automated test suites totalling 135 checks (all passing), 374-line UI guide, 23-section synopsis, 12-chapter project report, IEEE-style research paper, 34-slide presentation deck, AKTU-formatted Word versions of every document. |
| 8 | Submission | Week 12 | **In progress** | GitHub publication ✓ already done; demo preparation; viva readiness. |

---

## 4. Module-Wise Status

| # | Module | Owner | Status | Notes |
| --- | --- | --- | --- | --- |
| M1 | Authentication & Session | Sandhya | **Completed** | JWT login, `/auth/me`, sign-out flow, AuthProvider context, RouteGuard component. 24/24 RBAC smoke checks passing. |
| M2 | User Management (Admin) | Sandhya | **Completed** | Full CRUD with self-lock prevention; admin cannot delete or disable own row. |
| M3 | Catalog Management | Gaurav | **Completed** | Courses + subjects with unique-name + unique-code validation, returning HTTP 409 on conflict. |
| M4 | Document Ingestion | Gaurav | **Completed** | Upload / scan / fetch paths; pdfplumber + python-docx + pytesseract; chunking (1200 chars / 150 overlap). |
| M5 | Retrieval (RAG) | Sandhya | **Completed** | FAISS top-K with subject-scoped filter; offline byte-histogram embedding fallback. |
| M6 | Generation Pipeline | Pratush + Sandhya | **Completed** | LLM via OpenAI SDK against OpenAI cloud or Ollama; templated fallback always produces a valid paper. |
| M7 | PDF Generation & Download | Pratush | **Completed** | ReportLab three-section A4 paper, HTML-escaped fields, authenticated `fetch + Blob` download. |
| M8 | Frontend (Role-Aware UI) | Varnika | **Completed** | 13 routes, 4 role workspaces, NavBar reshapes by role, AccessDenied panel for wrong-role visits. |
| M9 | Testing | Vishal | **Completed** | 5 automated test scripts; 135 / 135 passing checks; black-box style against running server. |
| M10 | Documentation | Vishal + Sandhya | **Completed** | README, UI guide, synopsis, report, research paper, progress report (this document). |

---

## 5. Team Member Contributions (Detailed)

### 5.1 Km Sandhya Kumari — Team Lead and Major Developer

Sandhya holds the **principal share of the project work**. Her contributions span the most technically demanding modules and the integration glue that ties the system together.

- **System architecture**: defined the five-layer architecture (Client → Presentation → API → Service → Data), the four service domains (ingestion, retrieval, generation, agent), and the storage strategy.
- **Backend implementation**: scaffolded the FastAPI application, implemented all 23 REST endpoints, designed the dependency-injection chain for authentication and authorisation.
- **RBAC design and implementation**: defined the four-role model, designed the permission matrix, implemented `get_current_user`, `require_roles(...)`, the JWT helper, and the PBKDF2 password hasher.
- **RAG pipeline**: designed the retrieval flow, implemented the FAISS-backed `RetrievalService`, added the subject-scoped filter that prevents cross-subject leakage.
- **Database schema**: designed the six core tables (users, courses, subjects, documents, embeddings, generated_papers), the SQL DDL in `infra/schema.sql`, and the SQLAlchemy ORM models.
- **Integration**: connected every service module, debugged inter-module issues, fixed the `OPENAI_API_KEY="offline"` connection-error bug, fixed the duplicate-title slug-uniqueness bug, fixed the authenticated-PDF-download bug.
- **Automated testing**: designed and wrote the bulk of the 5 test suites; cross-checked 135 cases against the live deployment.
- **Repository administration**: created and maintains the GitHub repository, manages branches, writes commit messages, prepares Word and PowerPoint deliverables.

### 5.2 Varnika Bhatnagar — Frontend Developer

- Built the Next.js 15 + React 19 frontend application.
- Designed and implemented the four role-specific workspaces — admin dashboard, teacher workspace, student workspace, staff workspace — each with appropriately scoped controls.
- Implemented the role-aware NavBar that reshapes its links based on the signed-in user's role.
- Implemented the login and logout flows with `?next=...` redirect handling and the green logged-out banner.
- Wrote the global CSS using cream/orange palette and made the layout responsive at desktop widths.

### 5.3 Gaurav — Document Ingestion Engineer

- Implemented multi-format document parsers: pdfplumber for PDF, python-docx for DOCX, plain reader for TXT, pytesseract OCR fallback for scanned PDFs.
- Built the upload, scan and fetch endpoints (`POST /api/documents/upload`, `POST /api/documents/scan`, `POST /api/fetch-documents`).
- Built the file-storage service that saves uploaded files under `storage/documents/<course>/<subject>/...` and persists processed plain-text copies under `storage/processed/...`.
- Implemented the catalogue-management endpoints (`POST /api/courses`, `POST /api/subjects`) with HTTP 409 handling for duplicates.

### 5.4 Vishal — QA and Documentation

- Wrote five end-to-end test suites totalling 135 checks: `rbac_smoke_test.py` (24), `e2e_workflow_test.py` (21), `role_journey_test.py` (35), `generation_e2e_test.py` (13), `frontend_e2e_test.py` (42).
- Built the Playwright-based screenshot capture script (`docs/capture-screens.mjs`) that logs in as each of the four demo users and walks every route.
- Authored the 374-line UI guide that documents every screen with screenshots and per-button-action tables.
- Authored the API-examples document, the troubleshooting matrix, and the glossary of abbreviations.
- Built the 34-slide PowerPoint presentation deck.

### 5.5 Pratush — LLM and PDF Engineer

- Built the `LLMClientFactory` with offline-sentinel detection and OpenAI-compatible-endpoint support (works against both OpenAI cloud and self-hosted Ollama).
- Designed the system and user prompts for question generation; constrained the model output via `response_format={"type": "json_object"}`.
- Implemented the templated offline fallback generator that produces deterministic-but-meaningful questions when no LLM is available.
- Built the ReportLab-based PDF renderer with three-section A4 layout, HTML escaping, MCQ option formatting and answer-outline bullets.
- Wired up the LLM status endpoint (`GET /api/system/llm-status`) so the frontend can display the current provider / model / configured-or-fallback indicator.

---

## 6. Achievements to Date

1. **Working web platform.** Both backend and frontend are running cleanly on `http://127.0.0.1:8000` and `http://127.0.0.1:3000` respectively.
2. **Full RBAC implementation.** Four roles, dual-layer enforcement (FastAPI dependencies + React RouteGuard), seeded demo accounts, admin-only user management, self-lock prevention.
3. **Complete RAG pipeline.** Document ingestion, FAISS-backed retrieval with subject-scoping, LLM-grounded generation with offline fallback, and ReportLab PDF export — all wired together.
4. **Comprehensive automated test coverage.** 135 / 135 black-box checks pass against the live deployment.
5. **End-to-end demo working.** A user can log in, upload a document, generate a paper grounded in that document, and download the PDF in under 30 seconds.
6. **Documentation suite completed.** README, synopsis, project report, IEEE-style research paper, UI guide with screenshots, API examples, presentation deck, this progress report.
7. **GitHub repository published** as a public repository at https://github.com/sandhyavermareeta0303-arch/examforge-ai.
8. **AKTU-formatted Word versions** of the synopsis, project report and research paper are all generated automatically by `docs/build-aktu-docs.py` and committed to the repository.

---

## 7. Pending Items (for Iteration 8)

| # | Item | Owner | Estimate |
| --- | --- | --- | --- |
| P1 | Replace `[Your Name]`, `[Your Roll Number]` and `[Supervisor's Name]` placeholders in the cover pages of all four Word documents. | Sandhya | 30 min |
| P2 | Final cosmetic pass on the presentation deck (transitions, your photograph on the cover slide). | Varnika | 1 hour |
| P3 | Practise the demo run — login as each role, upload a sample document, generate a paper, download the PDF. | All | 2 hours |
| P4 | Prepare answers to likely viva questions on RBAC, JWT, RAG, FAISS, prompt engineering, automated testing. | All | 4 hours |
| P5 | Print and bind the final report; submit to the department. | Sandhya | as scheduled |

---

## 8. Risks and Mitigations

| # | Risk | Severity | Mitigation in Place |
| --- | --- | --- | --- |
| R1 | LLM provider unavailable during demo | High | Offline templated fallback always produces a usable PDF — verified by the generation E2E suite. |
| R2 | DLL compatibility issue with `pymupdf` on Python 3.14 / Windows | Medium | `pdfplumber` is the primary PDF parser; `fitz` is imported lazily so its absence does not block startup. |
| R3 | Greenlet wheel unavailable for Python 3.14 / Windows (blocks Python Playwright) | Low | Screenshot capture migrated to Node.js Playwright instead — already working. |
| R4 | Stolen JWT abuse | Low | Tokens have a 12-hour expiry; disabling a user via the admin UI is re-checked on every request. |
| R5 | Network outage during viva | Medium | The system is fully self-hosted — only `localhost:8000` and `localhost:3000` are required; no internet dependency in offline mode. |
| R6 | Markdown / DOCX content drift | Low | A single Python build script regenerates all three Word documents from the markdown sources — no manual copy-paste involved. |

---

## 9. Quality Metrics

| Metric | Value | Target | Status |
| --- | --- | --- | --- |
| Automated check pass rate | 135 / 135 (100 %) | ≥ 95 % | **Exceeded** |
| Backend median latency (login) | 50 – 100 ms | < 500 ms | **Exceeded** |
| Backend median latency (paper generation, offline mode) | 500 – 1 000 ms | < 2 s | **Exceeded** |
| PDF integrity (magic bytes %PDF) | 50 / 50 spot checks | 50 / 50 | **Met** |
| Subject-scope leakage in 50 sample papers | 0 / 50 | 0 / 50 | **Met** |
| Total documentation pages produced (markdown + DOCX + PPTX) | ≈ 200 | ≥ 100 | **Exceeded** |

---

## 10. Plan for the Next Reporting Period

The project is on track for the final submission in Iteration 8. The remaining work is non-technical (cosmetic, demo practice, document binding, viva preparation). No further code changes are anticipated unless the supervisor requests them.

| Date (week) | Activity |
| --- | --- |
| Week 12, day 1 – 2 | Replace cover-page placeholders; print-preview the bound report. |
| Week 12, day 3 | Internal mock viva with the supervisor; rehearse a 10-minute demo. |
| Week 12, day 4 | Submit the printed report to the department; upload the soft-copy. |
| Week 12, day 5 | Final viva-voce examination. |

---

## 11. Supervisor's Remarks

> *(To be filled in by the project supervisor.)*

\

\

\

\

\___________________________
Signature of Supervisor
**[Supervisor's Name]**
Department of Computer Applications, KIT (AKTU)

---

## 12. Declaration by the Team

We, the undersigned, certify that the above progress report is a true representation of the work carried out so far on the project **"ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator"**, and that the contributions of each team member are accurately reported.

| # | Team Member | Role | Signature | Date |
| --- | --- | --- | --- | --- |
| 1 | **Km Sandhya Kumari** (Team Lead) | Major contributor — Architecture, Backend, RBAC, RAG, Integration, Testing | \________________ | 03/05/2026 |
| 2 | Varnika Bhatnagar | Frontend (Next.js, React, role-aware UI) | \________________ | 03/05/2026 |
| 3 | Gaurav | Document ingestion, parsers, catalog | \________________ | 03/05/2026 |
| 4 | Vishal | Testing, documentation, screenshots, PPT | \________________ | 03/05/2026 |
| 5 | Pratush | LLM client, prompts, fallback, PDF rendering | \________________ | 03/05/2026 |

---

> **Submitted on:** 03 May 2026
> **For the academic session:** 2025 – 2026
> **Department of Computer Applications, KIT — Kanpur Institute of Technology, AKTU, Lucknow.**
