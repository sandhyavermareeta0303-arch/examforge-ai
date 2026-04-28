# ExamForge AI — Project Report

## A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator

**Submitted in partial fulfilment of the requirements for the degree of**
**Master of Computer Applications (MCA)**

| Field | Details |
| --- | --- |
| Submitted By | **[Your Name]** |
| Roll Number | **[Your Roll Number]** |
| Programme | Master of Computer Applications (MCA) |
| Institute | KIT — Kanpur Institute of Technology |
| University | Dr. A.P.J. Abdul Kalam Technical University (AKTU), Lucknow |
| Project Supervisor | **[Supervisor's Name]** |
| Department | Department of Computer Applications |
| Academic Session | 2025 – 2026 |
| Repository | https://github.com/sandhyavermareeta0303-arch/examforge-ai |

---

## Certificate

This is to certify that the project report entitled **"ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator"** is the bonafide work of **[Your Name]** (Roll No: **[Your Roll Number]**) of MCA, carried out under my supervision and guidance during the academic session 2025 – 2026 in partial fulfilment of the requirements for the degree of **Master of Computer Applications**, awarded by Dr. A.P.J. Abdul Kalam Technical University, Lucknow.

The work embodied in this report has not been submitted, in part or in full, for the award of any other degree.

\___________________________
**[Supervisor's Name]**
Project Supervisor
Department of Computer Applications, KIT

---

## Declaration

I, **[Your Name]** (Roll No: **[Your Roll Number]**), hereby declare that the project work titled **"ExamForge AI — A Role-Based, Retrieval-Grounded Question and Sample-Paper Generator"** has been carried out by me under the supervision of **[Supervisor's Name]**. The contents of this report represent original work and have not been submitted to any other university or institution for the award of any degree.

\___________________________
**[Your Name]**
Roll No: **[Your Roll Number]**
MCA, KIT — AKTU

---

## Acknowledgement

I would like to express my sincere gratitude to my project supervisor, **[Supervisor's Name]**, for the constant guidance, encouragement, and constructive feedback throughout this project. Their insistence on grounded, well-tested code shaped the entire approach taken in ExamForge AI.

I am thankful to the Head of Department and the entire faculty of the Department of Computer Applications at **KIT (AKTU)** for providing me with the academic environment, infrastructure, and freedom to pursue an open-ended applied-AI project.

I also thank my classmates for testing early prototypes, my family for their unwavering support during the development phase, and the open-source community whose tools — FastAPI, Next.js, SQLAlchemy, ReportLab, FAISS — formed the foundation of this work. Without their freely available high-quality code, a project of this scope would not have been possible in a single semester.

Finally, I acknowledge the documentation and tutorials authored by Sebastián Ramírez (FastAPI), Vercel (Next.js), and Mike Bayer (SQLAlchemy), which served as my primary technical references.

**[Your Name]**

---

## Abstract

ExamForge AI is a full-stack web platform that automates the creation of academic practice question banks, quizzes, and structured sample papers. The system implements a **retrieval-augmented generation (RAG)** pipeline so that every question is grounded in the actual document corpus uploaded by faculty, eliminating the hallucination problem of generic Large Language Models (LLMs).

A four-tier **role-based access control (RBAC)** layer governs every action: administrators manage the platform and its users, teachers maintain content and produce papers, students generate practice papers for revision, and operations staff handle ingestion of source documents. Authentication is stateless: JSON Web Tokens (JWT) signed with HMAC-SHA256 carry the user's role and identity, and FastAPI dependencies enforce per-role authorisation on every protected endpoint.

The platform is offline-safe — when no LLM key is configured, the system uses a templated fallback generator that still produces sensible questions grounded in retrieved chunks. Generated papers are rendered as A4 PDFs via ReportLab and downloaded through an authenticated `fetch + Blob` pattern that keeps the JWT out of URLs, browser history, and server logs.

The implementation has been validated end-to-end with **five automated test suites comprising 135 checks**, covering authentication flows, role guards, the full content-management workflow, paper generation, and frontend reachability. All checks pass against the live deployment. The codebase, documentation, screenshots, and a 34-slide presentation are published as a public GitHub repository.

**Keywords:** retrieval-augmented generation, role-based access control, FastAPI, Next.js, JSON Web Tokens, FAISS, automated question generation, exam paper synthesis, layered web architecture.

---

## Table of Contents

| Chapter | Title |
| --- | --- |
| **Chapter 1** | [Introduction](#chapter-1--introduction) |
| **Chapter 2** | [Literature Review and System Study](#chapter-2--literature-review-and-system-study) |
| **Chapter 3** | [System Analysis](#chapter-3--system-analysis) |
| **Chapter 4** | [System Design](#chapter-4--system-design) |
| **Chapter 5** | [Implementation](#chapter-5--implementation) |
| **Chapter 6** | [Role-Based Access Control](#chapter-6--role-based-access-control-rbac) |
| **Chapter 7** | [Retrieval-Augmented Generation Pipeline](#chapter-7--retrieval-augmented-generation-pipeline) |
| **Chapter 8** | [User Interface and Screens](#chapter-8--user-interface-and-screens) |
| **Chapter 9** | [Testing and Validation](#chapter-9--testing-and-validation) |
| **Chapter 10** | [Deployment](#chapter-10--deployment) |
| **Chapter 11** | [Results and Discussion](#chapter-11--results-and-discussion) |
| **Chapter 12** | [Conclusion and Future Work](#chapter-12--conclusion-and-future-work) |
| | [References / Bibliography](#references) |
| | [Appendix A — Demo Credentials](#appendix-a--demo-credentials) |
| | [Appendix B — REST API Reference](#appendix-b--rest-api-reference) |
| | [Appendix C — Selected Code Excerpts](#appendix-c--selected-code-excerpts) |
| | [Appendix E — API Usage Examples](#appendix-e--api-usage-examples) |
| | [Appendix D — Glossary of Abbreviations](#appendix-d--glossary-of-abbreviations) |

---

## List of Figures

| Figure | Title |
| --- | --- |
| 4.1 | Five-layer system architecture |
| 4.2 | Component diagram |
| 4.3 | Authentication sequence diagram |
| 4.4 | Paper-generation sequence diagram |
| 4.5 | Entity-relationship diagram |
| 4.6 | Data Flow Diagram (Level 1) |
| 4.7 | Use-case diagram |
| 6.1 | RBAC role hierarchy |
| 7.1 | Retrieval-augmented generation pipeline |
| 8.0 – 8.13 | Cross-role components + application screens (login, dashboards, generate, etc.) |

## List of Tables

| Table | Title |
| --- | --- |
| 3.1 | Functional requirements |
| 3.2 | Non-functional requirements |
| 3.3 | Risk register |
| 5.1 | Technology stack — backend |
| 5.2 | Technology stack — frontend |
| 5.3 | Technology stack — RAG / data |
| 6.1 | RBAC permission matrix |
| 7.1 | Chunking and retrieval parameters |
| 9.1 | Automated test suite summary |
| 9.2 | Authentication test cases |
| 9.3 | RBAC enforcement test cases |
| 9.4 | Paper-generation test cases |
| 10.1 | Modes for `OPENAI_API_KEY` / `OPENAI_BASE_URL` |
| 10.2 | Hardware-tuning recommendations for local LLM |
| 10.3 | Troubleshooting matrix |

## List of Abbreviations

| Abbreviation | Expansion |
| --- | --- |
| API | Application Programming Interface |
| ASGI | Asynchronous Server Gateway Interface |
| CORS | Cross-Origin Resource Sharing |
| CRUD | Create, Read, Update, Delete |
| DFD | Data Flow Diagram |
| ER | Entity-Relationship |
| HMAC | Hash-based Message Authentication Code |
| HTTP | Hypertext Transfer Protocol |
| JSON | JavaScript Object Notation |
| JWT | JSON Web Token |
| LLM | Large Language Model |
| MCA | Master of Computer Applications |
| OCR | Optical Character Recognition |
| ORM | Object-Relational Mapping |
| PBKDF2 | Password-Based Key Derivation Function 2 |
| PDF | Portable Document Format |
| RAG | Retrieval-Augmented Generation |
| RBAC | Role-Based Access Control |
| REST | Representational State Transfer |
| SDLC | Software Development Life Cycle |
| SPA | Single-Page Application |
| SQL | Structured Query Language |
| TLS | Transport Layer Security |
| TS | TypeScript |
| UI | User Interface |
| UX | User Experience |

---

# Chapter 1 — Introduction

## 1.1 Background

The Indian higher-education and senior-secondary system places considerable emphasis on practice papers, model question banks and revision quizzes. Faculty members typically draft these by hand each term, and students rely on a mix of past papers, photocopied notes, and increasingly, generic Artificial Intelligence (AI) chatbots.

Two recent technological shifts shape the context of this project:

1. **The rise of Large Language Models (LLMs)** such as OpenAI's GPT family, Anthropic's Claude, and self-hostable models served by Ollama. These models can generate fluent, well-structured text — but in their default configuration they have no knowledge of any specific institution's syllabus and frequently invent facts.

2. **The maturation of Retrieval-Augmented Generation (RAG) techniques** — Lewis et al. (2020) demonstrated that grounding LLM output in retrieved document chunks dramatically reduces hallucination. RAG pipelines have since become the dominant pattern for domain-specific AI assistants.

ExamForge AI sits at the intersection of these two trends. It is a self-hostable web platform that ingests an institution's own academic documents and uses RAG to generate exam papers grounded in that material — combined with a four-tier role-based access control (RBAC) layer so that the same deployment serves admins, teachers, students and operations staff with appropriately scoped capabilities.

## 1.2 Motivation

The motivation for this project is rooted in three observations made during the early phase of the MCA programme:

1. **Faculty time is scarce and expensive.** Drafting a single 30-question practice paper takes one to two hours of effort that could be spent on actual teaching, curriculum design, or student mentoring.

2. **Generic AI tools are not classroom-safe.** A teacher who uses ChatGPT to draft questions cannot guarantee that the output is faithful to the syllabus. Even for a topic as well-known as "binary trees", the model may produce question stems referring to algorithms or definitions not present in the prescribed textbook.

3. **No single open tool serves all academic stakeholders.** Most question-bank tools target only one user type — usually teachers. Students who want self-service practice papers, staff who maintain the document library, and admins who manage user accounts each need separate workflows that no existing free tool unifies.

ExamForge AI directly addresses all three: it eliminates the manual drafting effort, grounds every question in the institution's own documents, and exposes a unified web platform with role-aware workflows.

## 1.3 Problem Statement

> "Educational institutions need an open, self-hostable platform that combines automated question generation grounded in their own syllabus material with role-aware workflows for administrators, teachers, students, and operational staff. Existing solutions either hallucinate, are closed-source and expensive, or address only a single user role — leaving a gap for a unified, retrieval-grounded, RBAC-enabled academic assessment platform."

## 1.4 Project Aim and Objectives

**Aim:** To design and develop a full-stack, web-based platform that generates retrieval-grounded sample exam papers from an institution's own document corpus, while exposing a role-aware user experience for administrators, teachers, students, and operational staff.

**Objectives:**

| # | Objective | Acceptance Criterion |
| --- | --- | --- |
| O1 | Build a secure web platform | FastAPI backend + Next.js frontend; JWT-based stateless authentication; PBKDF2-hashed passwords. |
| O2 | Implement four-tier RBAC | Admin, teacher, student, staff each see only authorised features; backend returns HTTP 403 for forbidden actions. |
| O3 | Ingest multi-format documents | PDF, DOCX, TXT supported with OCR fallback for scanned PDFs. |
| O4 | Retrieval-augmented question generation | Each question grounded in retrieved chunks; offline fallback uses templated questions. |
| O5 | Provide per-role tailored UI | Each role lands on its own workspace; controls hidden when role lacks permission. |
| O6 | Render downloadable PDF papers | ReportLab renders A4 paper with Section A (MCQ), B (Short), C (Long). |
| O7 | Deliver offline-safe operation | Pipeline produces a usable paper even without an OpenAI key. |
| O8 | Validate with automated tests | ≥ 100 automated checks covering auth, RBAC, generation, and PDF download. |

All eight objectives have been met. The achievement of each is demonstrated in [Chapter 11 — Results and Discussion](#chapter-11--results-and-discussion).

## 1.5 Scope and Limitations

### 1.5.1 In scope

- A web application accessible from desktop browsers (Chrome, Edge, Firefox).
- Login / logout with JWT authentication.
- Admin-managed user accounts (create / update role / disable / delete).
- Course and subject catalogue management.
- Document ingestion via three paths: file upload, local folder scan, URL fetch.
- Embedding pipeline that chunks text and stores vectors in a FAISS index.
- Retrieval-grounded question and paper generation with per-role permission gating.
- PDF export of generated papers with one-click authenticated download.
- A role-aware navigation bar and dedicated workspaces for each of the four roles.
- Five automated test suites covering authentication, RBAC, end-to-end workflows, generation, and frontend routes.
- Documentation: README, UI guide with screenshots, project synopsis, project report (this document), and a 34-slide presentation deck.

### 1.5.2 Out of scope

- Native mobile applications (Android / iOS).
- Real-time collaboration features (chat, simultaneous editing).
- Auto-grading of student submissions.
- Built-in subscription billing and payment processing.
- Multi-tenant institutional isolation (the system is single-tenant by design).
- Plagiarism detection across previously-generated papers.
- Direct integration with Learning Management Systems (Moodle, Google Classroom).

### 1.5.3 Limitations encountered during development

- The version of `pymupdf` available for Python 3.14 had a DLL loading issue on Windows; PDF parsing in development relied on `pdfplumber` as the primary path.
- The Playwright Python bindings depend on `greenlet`, which currently lacks pre-built wheels for Python 3.14 on Windows; UI screenshot capture was therefore performed via Playwright's Node.js runtime instead.
- The default test data set is small (one document covering Binary Trees); real-world deployments will benefit from a larger corpus before retrieval-grounded mode can fully replace the templated fallback.

## 1.6 Organisation of the Report

The remainder of this report is organised as follows:

- **Chapter 2** surveys existing approaches and the foundational concepts (RAG, JWT, RBAC) on which the project builds.
- **Chapter 3** presents the system analysis — feasibility, functional and non-functional requirements, risk register.
- **Chapter 4** details the system design — layered architecture, component diagram, sequence diagrams, ER diagram, data flow diagram, and use-case diagram.
- **Chapter 5** describes the implementation — project structure, technology stack, key code organisation.
- **Chapter 6** dives deep into the RBAC implementation — token format, dependency-injection guards, frontend RouteGuard, permission matrix.
- **Chapter 7** dives deep into the RAG pipeline — chunking, embedding, FAISS index, prompt design, fallback generator, PDF rendering.
- **Chapter 8** documents every screen of the application — including cross-role components (NavBar, Access Denied panel) — with screenshots and per-button-action descriptions.
- **Chapter 9** presents the testing strategy and detailed test results.
- **Chapter 10** is a complete *runbook*: step-by-step instructions to start the **backend (FastAPI)**, the **frontend (Next.js)**, and an optional **local LLM (Ollama)**, plus a 10-step end-to-end demonstration walkthrough, production-hardening guidance, and a troubleshooting matrix.
- **Chapter 11** discusses results, observations, and limitations encountered.
- **Chapter 12** concludes and proposes future work.
- The **References** list cites the academic and technical sources consulted.
- The **Appendices** provide demo credentials (A), a complete REST API reference (B), selected code excerpts (C), API usage examples in HTTP + curl + JSON (E), and a glossary of abbreviations (D).

---

# Chapter 2 — Literature Review and System Study

## 2.1 Existing Systems

### 2.1.1 Manual paper drafting

The traditional approach: a teacher opens a word processor and writes each question by hand, often copying and adapting questions from previous years' papers. The process is reliable in the sense that the teacher always knows what the questions mean, but it is slow, repetitive, and difficult to scale.

### 2.1.2 Generic LLM tools (ChatGPT, Gemini, Claude)

Conversational LLMs can produce fluent question stems and answer keys in seconds. However, they are trained on a broad public corpus and have no knowledge of any specific syllabus or textbook. The result is **hallucination**: questions reference algorithms not in the syllabus, definitions deviate from the prescribed text, and explanations sometimes contradict the institution's notation. For formal assessments — even practice ones — this is unacceptable.

### 2.1.3 Closed-source commercial tools

| Product | Strengths | Weaknesses |
| --- | --- | --- |
| ConductExam | Mature exam-management platform, supports proctoring | Closed-source, cloud-only, expensive, no question generation from documents |
| ExamSoft | Question bank + analytics | High licensing cost, no on-premises mode |
| Wheebox / Mettl | Online assessments at scale | Question bank is generic, not driven by institution's documents |

These products solve assessment delivery but not assessment **creation** from a custom corpus.

### 2.1.4 Learning Management Systems (Moodle, Canvas)

LMS platforms focus on content delivery, assignment submission, and grading. Their question banks must be populated manually or imported from external sources; they do not generate questions from the institution's syllabus material.

### 2.1.5 Open question-bank scripts

A handful of open scripts use templates or rule-based generators (e.g., "select N entries from the Bloom's taxonomy spreadsheet"). They lack retrieval grounding, RBAC, PDF export, and cannot adapt to new source material without manual schema changes.

## 2.2 Identified Gap

Combining the above, an open platform with the following four properties is missing:

1. **Retrieval-grounded** — questions provably tied to the institution's own documents.
2. **Role-aware** — distinct workflows for admin / teacher / student / staff.
3. **Self-hostable** — no per-call licence fees or cloud lock-in.
4. **Automated and reproducible** — generated papers exported as PDFs in seconds, not hours.

ExamForge AI is positioned exactly at this gap.

## 2.3 Foundational Concepts

### 2.3.1 Retrieval-Augmented Generation (RAG)

Lewis et al., **"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"** (NeurIPS 2020), introduced the idea of pairing a parametric language model with a non-parametric memory (a document index). At inference time, the system retrieves the top-K most relevant chunks for the input query and concatenates them into the LLM's context window. The LLM is then asked to answer using only the retrieved material. RAG has since become the dominant pattern for domain-specific AI assistants.

ExamForge AI implements RAG as follows: the user's topic + difficulty becomes the query, the FAISS-backed embedding service retrieves top-K chunks scoped to the requested subject, and the chunks are inlined into a strict-JSON prompt that asks the LLM to author MCQ + short + long questions.

### 2.3.2 JSON Web Tokens (JWT)

JWT (RFC 7519, May 2015) defines a compact, URL-safe means of representing claims between two parties. A token consists of three Base64URL-encoded segments separated by dots:

```
header.payload.signature
```

In ExamForge AI:

- The header is implicit (HMAC-SHA256).
- The payload contains: `sub` (username), `role`, `uid` (user id), `exp` (expiry timestamp).
- The signature is `HMAC-SHA256(secret_key, base64url(payload))`.

Tokens are stateless: the server does not store them. Every protected request must include `Authorization: Bearer <token>`; the server verifies the signature and decodes the payload to identify the user.

### 2.3.3 Password-Based Key Derivation Function 2 (PBKDF2)

PBKDF2 (RFC 8018) applies a pseudo-random function repeatedly to derive a cryptographic key from a password and a salt. ExamForge AI uses PBKDF2-HMAC-SHA256 with **100 000 iterations** and a **per-user 16-byte random salt**. Stored hashes are formatted as `salt$base64-derived` so the salt can be retrieved during verification without an extra column.

### 2.3.4 Role-Based Access Control (RBAC)

RBAC restricts system access based on the role(s) assigned to each user. The model is older than computing as a discipline (it mirrors organisational hierarchies) but was formalised in the U.S. National Institute of Standards and Technology (NIST) RBAC standard (Ferraiolo et al., 2001).

ExamForge AI implements a four-role flat RBAC model: `admin`, `teacher`, `student`, `staff`. Permissions are enforced at two layers:

1. **Backend (authoritative)** — FastAPI dependencies (`require_roles(...)`) raise HTTP 403 for forbidden requests.
2. **Frontend (UX only)** — role-aware nav links, conditional buttons, and a `<RouteGuard>` component prevent users from even seeing controls they cannot operate.

### 2.3.5 FAISS — Facebook AI Similarity Search

FAISS (Johnson, Douze, Jégou, 2017) is an open-source library for efficient similarity search on dense vectors. ExamForge AI uses `faiss-cpu` to maintain a single in-memory index of all chunk embeddings; nearest-neighbour search returns the top-K vectors, and each result is filtered by `subject_id` so retrieval cannot leak across subjects.

---

# Chapter 3 — System Analysis

## 3.1 Feasibility Study

### 3.1.1 Technical feasibility

- The chosen stack (Python, FastAPI, SQLAlchemy, FAISS, Next.js, React, ReportLab) is mature, well-documented, and free of licensing fees.
- All system components run on commodity hardware. Development was carried out on a Windows 11 machine with 16 GB RAM; deployment can target any Linux server.
- The project does not require GPU resources — embedding can be performed via lightweight CPU models or external API.
- Result: technically feasible.

### 3.1.2 Operational feasibility

- The web-app interface is familiar to all stakeholders (teachers, students, admins).
- Existing document libraries can be ingested via a folder scan in a single step.
- Generated PDFs use the standard exam format (sections, instructions, numbered questions), making them familiar to graders.
- Result: operationally feasible.

### 3.1.3 Economic feasibility

- All core dependencies are open-source.
- Storage requirement is small (text + small FAISS index + occasional PDF — typically less than 1 GB even for 1 000 documents).
- Optional LLM use can be deferred to a self-hosted Ollama runtime, eliminating per-call API costs.
- Result: economically feasible.

The system is therefore feasible in all three dimensions.

## 3.2 Requirements Specification

### 3.2.1 Functional requirements (Table 3.1)

| ID | Requirement |
| --- | --- |
| FR-1 | The system shall allow each user to authenticate via a username + password and receive a JWT. |
| FR-2 | The system shall enforce one of four roles per user: admin, teacher, student, staff. |
| FR-3 | An admin shall be able to list, create, update (role / status / password), and delete users. |
| FR-4 | The system shall expose a publicly readable course catalogue. |
| FR-5 | An admin or teacher shall be able to create new courses. |
| FR-6 | An admin, teacher, or staff member shall be able to add subjects to existing courses. |
| FR-7 | An admin, teacher, or staff member shall be able to upload PDF / DOCX / TXT documents and route them to a course/subject. |
| FR-8 | An admin, teacher, or staff member shall be able to scan a local folder and ingest every supported file. |
| FR-9 | An admin, teacher, or staff member shall be able to fetch a document from a URL. |
| FR-10 | The system shall extract text, chunk it, embed each chunk, and store the vectors in a FAISS index. |
| FR-11 | An admin, teacher, or student shall be able to generate a sample paper from a course/subject + topic + difficulty + counts. |
| FR-12 | The system shall ground generated questions in retrieved document chunks when available; otherwise it shall fall back to a templated generator. |
| FR-13 | The system shall render generated papers as A4 PDFs with three sections (MCQ, Short, Long). |
| FR-14 | Any authenticated user shall be able to list and download generated papers. |
| FR-15 | The frontend shall present a role-tailored workspace as the user's home page. |
| FR-16 | The frontend shall hide actions the user's role cannot perform. |
| FR-17 | The system shall support sign-out, which clears the client-side session and redirects to the login page. |

### 3.2.2 Non-functional requirements (Table 3.2)

| ID | Category | Requirement |
| --- | --- | --- |
| NFR-1 | Security | Passwords stored as PBKDF2-HMAC-SHA256 with per-user salt, 100 000 iterations. |
| NFR-2 | Security | JWT signed with HMAC-SHA256; invalid signatures yield HTTP 401. |
| NFR-3 | Security | Every mutating endpoint requires authentication; role-restricted endpoints additionally require `require_roles(...)`. |
| NFR-4 | Reliability | The paper-generation pipeline must produce a usable PDF even when the LLM is unavailable. |
| NFR-5 | Performance | Login response time < 500 ms. |
| NFR-6 | Performance | A 10-MCQ paper generation (offline fallback) completes in < 2 s on commodity hardware. |
| NFR-7 | Usability | Each role lands on a workspace tailored to its primary tasks. |
| NFR-8 | Maintainability | Codebase follows clean separation: api / services / models / schemas. |
| NFR-9 | Portability | Backend runs on Windows, Linux, and macOS without code changes. |
| NFR-10 | Observability | Backend logs all warnings and errors to standard out. |
| NFR-11 | Recoverability | Database can be re-seeded from `scripts/seed.py` at any time. |
| NFR-12 | Testability | Five automated test suites; total of 135 checks must all pass on the live deployment. |

## 3.3 Risk Register (Table 3.3)

| Risk | Impact | Probability | Mitigation |
| --- | --- | --- | --- |
| LLM provider unavailable / no API key | High | High | Templated offline fallback always produces a usable paper. |
| User uploads a malformed PDF | Medium | Medium | Lazy import of `fitz`; failure is logged and the user receives an error message. |
| Token theft via XSS | High | Low | Token stored in `localStorage`; CORS restricted to the configured frontend origin; no XSS-injectable input is rendered as HTML. |
| Database corruption | High | Low | SQLite is single-file; deployments are advised to back up `examforge.db` and the FAISS index together. |
| FAISS index drift vs SQL `embeddings` table | Medium | Low | Both are written in the same transaction; rebuild script can recreate the index from `embeddings.chunk_text`. |
| Disabled user reuses an old token | Medium | Medium | `get_current_user` re-checks `is_active` on every request. |
| Concurrent-edit race on user roles | Low | Low | SQL transactions ensure atomic updates; admins are advised to coordinate role changes. |

---

# Chapter 4 — System Design

## 4.1 Layered Architecture (Figure 4.1)

The system is organised into five horizontal layers, each independent of the others:

```
┌─────────────────────────────────────────────────────────────────────┐
│  CLIENT LAYER                                                       │
│  Web Browser  (Chrome · Edge · Firefox)                             │
└────────────────────────────────┬────────────────────────────────────┘
                                 │  HTTPS / JSON
┌────────────────────────────────▼────────────────────────────────────┐
│  PRESENTATION LAYER                                                 │
│  Next.js 15 App Router · React 19 · AuthProvider · RouteGuard       │
└────────────────────────────────┬────────────────────────────────────┘
                                 │  fetch + Bearer JWT
┌────────────────────────────────▼────────────────────────────────────┐
│  API LAYER                                                          │
│  FastAPI · Pydantic validation · CORS · OpenAPI / Swagger UI        │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│  SERVICE LAYER                                                      │
│  AuthService · CatalogService · DocumentService · ScanService       │
│  EmbeddingService · RetrievalService · GenerationService            │
│  PaperPdfGenerator · LLMClientFactory                               │
└────────────────────────────────┬────────────────────────────────────┘
                                 │
┌────────────────────────────────▼────────────────────────────────────┐
│  DATA LAYER                                                         │
│  SQLite / PostgreSQL  ·  FAISS Vector Index  ·  File Storage        │
└─────────────────────────────────────────────────────────────────────┘
```

Each layer is independent and replaceable: the relational store can be swapped from SQLite to PostgreSQL by changing the `DATABASE_URL`, the LLM provider can be swapped from OpenAI to Ollama by changing `OPENAI_BASE_URL`, and the frontend can be substituted for any client that speaks JSON over HTTP.

### 4.1.1 Backend Service Domains

The Service Layer is internally organised into four cohesive domains, each occupying its own folder under `backend/app/services/`:

| Domain | Folder | Responsibility |
| --- | --- | --- |
| **ingestion** | `services/ingestion/` | Scans, parses (PDF/DOCX/TXT), OCRs (Tesseract), and chunks documents. |
| **retrieval** | `services/retrieval/` | Generates embeddings, stores them in FAISS, retrieves grounded context. |
| **generation** | `services/generation/` | Builds prompts, calls the LLM, orchestrates fallback, renders PDFs. |
| **agent** | `services/agent/` | Fetches missing academic resources from the web and hands them back to ingestion. |

Auxiliary services — `auth_service.py`, `catalog_service.py`, `document_service.py`, `scan_service.py`, `security.py`, `llm_client.py`, and `storage/file_storage.py` — sit alongside these domains and co-ordinate them through the API layer.

Folder boundaries align with service ownership so that any single domain (for example, `agent`) can later be extracted into its own worker process or microservice without touching the others.

### 4.1.2 Request Flow (high level)

A typical end-to-end request walks through the layers as follows:

1. A teacher or staff member registers a course and subject (`POST /api/courses`, `POST /api/subjects`).
2. Documents arrive via upload, scan, or web fetch (`POST /api/documents/{upload,scan}`, `POST /api/fetch-documents`).
3. The **ingestion** pipeline extracts text from PDF, DOCX, or TXT and OCRs scanned PDFs.
4. Extracted text is chunked into ~1200-character overlapping segments.
5. The **retrieval** layer embeds each chunk; FAISS stores the dense vector while SQLite/PostgreSQL stores the chunk's text and metadata.
6. A user requests a paper (`POST /api/generate-paper`); the **generation** layer retrieves the top-K chunks for the topic + subject.
7. The LLM (or its templated fallback) authors questions strictly from the retrieved context.
8. The PDF renderer produces a downloadable A4 exam paper, persisted under `storage/generated/`.
9. The user downloads the PDF via an authenticated `fetch + Blob` request.

### 4.1.3 Storage Strategy

| Storage | Used for |
| --- | --- |
| Relational DB (SQLite for dev, PostgreSQL for prod) | Transactional entities: users, courses, subjects, documents, embeddings (text + metadata), generated_papers. |
| FAISS index file | Dense vectors for nearest-neighbour search; co-located with the relational `embeddings.vector_id` for joinability. |
| Local filesystem (`storage/`) | Raw uploaded documents, processed text, and generated PDFs. |
| Optional S3 (`ENABLE_S3`) | Future offloading of files; left as a configuration knob. |

### 4.1.4 Production Notes

- The system prompt explicitly instructs the LLM to refuse unsupported claims and to flag insufficient context, reducing hallucination risk on top of retrieval grounding.
- An offline fallback generator is built in so development and viva demonstrations work without an OpenAI key.
- OpenAI-compatible local endpoints such as Ollama can serve both chat and embeddings via `OPENAI_BASE_URL`.
- The web-fetch agent is intentionally isolated — it can later be replaced with a Playwright crawler or a Celery / RQ worker without touching the rest of the system.

## 4.2 Component Diagram (Figure 4.2)

The following table catalogues the major components and their primary collaborators:

| Component | Layer | Collaborates with |
| --- | --- | --- |
| `<NavBar>` (React) | Presentation | `useAuth()` |
| `<RouteGuard>` (React) | Presentation | `useAuth()` |
| `AuthProvider` (React) | Presentation | `localStorage`, `/api/auth/me` |
| `api.ts` client | Presentation | `/api/...` |
| `app/api/router.py` | API | All `routes/*.py` modules |
| `routes/auth.py` | API | `AuthService` |
| `routes/admin.py` | API | `AdminService` |
| `routes/courses.py` | API | `CatalogService` |
| `routes/documents.py` | API | `DocumentService`, `ScanService`, `DocumentFetchService` |
| `routes/generation.py` | API | `GenerationService` |
| `AuthService` | Service | `users` table, `security.py` |
| `CatalogService` | Service | `courses`, `subjects` tables |
| `DocumentService` | Service | `documents`, `embeddings` tables, parsers, `EmbeddingService` |
| `EmbeddingService` | Service | `LLMClientFactory`, `embeddings` table |
| `VectorStoreService` | Service | FAISS index file |
| `RetrievalService` | Service | `EmbeddingService`, `VectorStoreService`, `embeddings` table |
| `GenerationService` | Service | `RetrievalService`, `LLMClientFactory`, `PaperPdfGenerator`, `generated_papers` table |
| `PaperPdfGenerator` | Service | ReportLab |

## 4.3 Sequence Diagrams

### 4.3.1 Authentication flow (Figure 4.3)

```
User           Frontend            Backend                Database
 │                │                   │                       │
 │ click Sign-in  │                   │                       │
 ├───────────────▶│                   │                       │
 │                │ POST /api/auth/login                      │
 │                │  {username, pwd}  │                       │
 │                ├──────────────────▶│                       │
 │                │                   │ SELECT user           │
 │                │                   ├──────────────────────▶│
 │                │                   │◀──────────────────────┤
 │                │                   │ verify_password(...)  │
 │                │                   │ create_access_token   │
 │                │                   │ → JWT                 │
 │                │  200 {token,user} │                       │
 │                │◀──────────────────┤                       │
 │                │ store in          │                       │
 │                │ localStorage      │                       │
 │                │ navigate /admin   │                       │
 │                │ (or role home)    │                       │
 │                │                   │                       │
 │  Future request:                   │                       │
 │                │ GET /api/auth/me  │                       │
 │                │ Bearer <token>    │                       │
 │                ├──────────────────▶│                       │
 │                │                   │ decode + verify JWT   │
 │                │                   │ SELECT user           │
 │                │                   ├──────────────────────▶│
 │                │                   │◀──────────────────────┤
 │                │  200 {user}       │                       │
 │                │◀──────────────────┤                       │
```

### 4.3.2 Paper-generation flow (Figure 4.4)

```
Teacher    Frontend       /api/generate-paper    GenerationService    RetrievalService    LLM Client    PDF Generator    DB
   │           │                  │                       │                    │              │              │           │
   │ submit    │                  │                       │                    │              │              │           │
   ├──────────▶│                  │                       │                    │              │              │           │
   │           │ POST {course_id, │                       │                    │              │              │           │
   │           │  subject_id,     │                       │                    │              │              │           │
   │           │  topic, diff, ...}│                      │                    │              │              │           │
   │           ├─────────────────▶│ require_roles(...)    │                    │              │              │           │
   │           │                  │ generate_paper(...)   │                    │              │              │           │
   │           │                  ├──────────────────────▶│ retrieve_context() │              │              │           │
   │           │                  │                       ├───────────────────▶│              │              │           │
   │           │                  │                       │  top-K chunks      │              │              │           │
   │           │                  │                       │◀───────────────────┤              │              │           │
   │           │                  │                       │  build prompt      │              │              │           │
   │           │                  │                       │  call LLM          │              │              │           │
   │           │                  │                       ├───────────────────────────────────▶              │           │
   │           │                  │                       │  JSON questions     (or fail)     │              │           │
   │           │                  │                       │◀───────────────────────────────────              │           │
   │           │                  │                       │  fallback if needed                              │           │
   │           │                  │                       │  render PDF                                      │           │
   │           │                  │                       ├──────────────────────────────────────────────────▶           │
   │           │                  │                       │  PDF path                                        │           │
   │           │                  │                       │◀──────────────────────────────────────────────────           │
   │           │                  │                       │  INSERT generated_papers                                     │
   │           │                  │                       ├─────────────────────────────────────────────────────────────▶│
   │           │                  │  200 {paper, url}     │                                                              │
   │           │                  │◀──────────────────────┤                                                              │
   │           │  show Download    │                                                                                     │
   │           │  PDF button       │                                                                                     │
   │           │                  │                                                                                     │
   │  click download │                                                                                                  │
   ├───────────▶│ fetch /api/generated-papers/{id}/download with Bearer header                                           │
   │           ├──────────────────────────────────────────────────────────────────────────────────────────────────────▶│
   │           │  application/pdf bytes                                                                                  │
   │           │◀──────────────────────────────────────────────────────────────────────────────────────────────────────┤
   │           │ build Blob, trigger anchor click → file saved to disk                                                   │
```

## 4.4 Database Design

### 4.4.1 Entity-Relationship diagram (Figure 4.5)

```
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│  users          │         │  courses        │  1:N    │  subjects       │
├─────────────────┤         ├─────────────────┤◀────────┤─────────────────│
│ id PK           │         │ id PK           │         │ id PK           │
│ username UNIQUE │         │ name UNIQUE     │         │ course_id FK    │
│ email UNIQUE    │         │ code UNIQUE     │         │ name            │
│ password_hash   │         │ description     │         │ code            │
│ full_name       │         │ created_at      │         │ created_at      │
│ role            │         └─────────────────┘         └─────────┬───────┘
│ is_active       │                  │                            │ 1:N
│ created_at      │                  │ 1:N                        │
└─────────────────┘                  ▼                            ▼
                                ┌─────────────────────────────────────┐
                                │  documents                          │
                                ├─────────────────────────────────────┤
                                │ id PK                               │
                                │ course_id FK                        │
                                │ subject_id FK                       │
                                │ title                               │
                                │ source_type (local/web/scan)        │
                                │ source_url                          │
                                │ file_path                           │
                                │ processed_text_path                 │
                                │ mime_type                           │
                                │ doc_metadata (JSON)                 │
                                │ status                              │
                                │ created_at                          │
                                └────────────┬────────────────────────┘
                                             │ 1:N
                                             ▼
                                ┌─────────────────────────────────────┐
                                │  embeddings                         │
                                ├─────────────────────────────────────┤
                                │ id PK                               │
                                │ document_id FK → documents          │
                                │ chunk_index                         │
                                │ chunk_text                          │
                                │ vector_id UNIQUE  (joins to FAISS)  │
                                │ chunk_metadata (JSON)               │
                                │ created_at                          │
                                └─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  generated_papers                   │
├─────────────────────────────────────┤
│ id PK                               │
│ course_id FK                        │
│ subject_id FK                       │
│ title                               │
│ slug UNIQUE                         │
│ output_path                         │
│ prompt_payload (JSON)               │
│ output_payload (JSON)               │
│ created_at                          │
└─────────────────────────────────────┘
```

### 4.4.2 Table specifications

#### Table: `users`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| username | VARCHAR(100) | UNIQUE, NOT NULL, INDEX |
| email | VARCHAR(255) | UNIQUE, NOT NULL, INDEX |
| password_hash | VARCHAR(255) | NOT NULL |
| full_name | VARCHAR(255) | DEFAULT '' |
| role | VARCHAR(32) | NOT NULL, INDEX |
| is_active | BOOLEAN | DEFAULT TRUE |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

#### Table: `courses`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| name | VARCHAR(255) | UNIQUE, NOT NULL, INDEX |
| code | VARCHAR(100) | UNIQUE, NOT NULL, INDEX |
| description | TEXT | NULLABLE |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

#### Table: `subjects`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| course_id | INTEGER | FK → `courses(id)` ON DELETE CASCADE, INDEX |
| name | VARCHAR(255) | NOT NULL |
| code | VARCHAR(100) | NOT NULL |
| description | TEXT | NULLABLE |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

#### Table: `documents`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| course_id | INTEGER | FK → `courses(id)`, INDEX |
| subject_id | INTEGER | FK → `subjects(id)`, INDEX |
| title | VARCHAR(255) | NOT NULL |
| source_type | VARCHAR(50) | DEFAULT 'local' |
| source_url | TEXT | NULLABLE |
| file_path | TEXT | NOT NULL |
| processed_text_path | TEXT | NULLABLE |
| mime_type | VARCHAR(120) | NULLABLE |
| doc_metadata | JSON | DEFAULT `{}` |
| status | VARCHAR(50) | DEFAULT 'pending' |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

#### Table: `embeddings`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| document_id | INTEGER | FK → `documents(id)` ON DELETE CASCADE, INDEX |
| chunk_index | INTEGER | NOT NULL |
| chunk_text | TEXT | NOT NULL |
| vector_id | VARCHAR(255) | UNIQUE, NOT NULL, INDEX |
| chunk_metadata | JSON | DEFAULT `{}` |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

#### Table: `generated_papers`

| Column | Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| course_id | INTEGER | FK → `courses(id)`, INDEX |
| subject_id | INTEGER | FK → `subjects(id)`, INDEX |
| title | VARCHAR(255) | NOT NULL |
| slug | VARCHAR(255) | UNIQUE, NOT NULL, INDEX |
| output_path | TEXT | NOT NULL |
| prompt_payload | JSON | DEFAULT `{}` |
| output_payload | JSON | DEFAULT `{}` |
| created_at | TIMESTAMPTZ | DEFAULT NOW() |

## 4.5 Data Flow Diagrams

### 4.5.1 Level 0 — Context Diagram

```
                       ┌──────────────────────┐
                       │                      │
   [User] ──input────▶ │  ExamForge AI        │ ──output──▶ [Generated Paper PDF]
                       │  (single system)     │
                       │                      │ ──output──▶ [Catalog responses]
                       └──────────────────────┘
```

### 4.5.2 Level 1 (Figure 4.6)

```
                                                                  ┌──────────────────────────┐
[Teacher / Staff] ─────┐                                          │ D1  Users + Roles        │
                       │                                          ├──────────────────────────┤
                       ├─────▶ 1.0 Authenticate ─────────────────▶│ D2  Courses + Subjects   │
                       │                                          ├──────────────────────────┤
                       │                                          │ D3  Documents + Chunks   │
                       ├─────▶ 2.0 Ingest Documents ─────────────▶│ D4  FAISS Vector Index   │
                       │                                          ├──────────────────────────┤
[Student / Teacher] ───┤                                          │ D5  Generated Papers     │
                       │                                          └──────────────────────────┘
                       ├─────▶ 3.0 Generate Paper ──────────▶ D2, D3, D4, D5
                       │
[Admin] ───────────────┴─────▶ 4.0 Manage Users ────────────▶ D1
```

External entities (left) flow through processes (centre) which read/write data stores (right). All five data stores are needed during paper generation: courses + subjects to validate the request, documents + FAISS to retrieve grounding, and `generated_papers` to record the new artefact.

## 4.6 Use-Case Diagram (Figure 4.7)

```
                            ┌──────────────────────────────────────┐
                            │          ExamForge AI                │
                            │                                      │
   (Admin)         ────────▶│  Manage Users                        │
                            │  Manage Catalog (courses)            │
   (Teacher)       ────────▶│  Add Subject                         │
                            │  Upload / Scan / Fetch Documents     │
   (Staff)         ────────▶│  Add Subject                         │
                            │  Upload / Scan / Fetch Documents     │
   (Student)       ────────▶│  Generate Practice Paper             │
                            │  Browse Catalog                      │
   (any role)      ────────▶│  Sign in / Sign out                  │
                            │  View / Download Generated Papers    │
                            └──────────────────────────────────────┘
```

---


## 4.7 Architecture Reference (verbatim)

The following text is reproduced verbatim from the project's architecture document for completeness.

#### System Overview

ExamForge AI is organized into four backend service domains plus a lightweight Next.js frontend:

- `ingestion`: scans, parses, OCRs, chunks, and indexes documents.
- `retrieval`: generates embeddings, stores them in FAISS, and retrieves grounded context.
- `generation`: builds prompts, calls the LLM, and renders PDFs.
- `agent`: fetches missing academic resources from the web and sends them back through ingestion.

#### Request Flow

1. Users register courses and subjects.
2. Documents arrive through upload or web fetch.
3. The ingestion pipeline extracts text from PDF, DOCX, or TXT.
4. Extracted text is chunked and embedded.
5. FAISS stores vectors while PostgreSQL stores document and chunk metadata.
6. Generation endpoints retrieve top-ranked chunks for a topic.
7. The LLM generates questions and exam-paper JSON strictly from retrieved context.
8. The PDF renderer produces a downloadable exam paper.

#### Storage Strategy

- PostgreSQL stores transactional entities and chunk metadata.
- FAISS stores dense vectors locally for fast retrieval.
- Local filesystem stores raw documents, processed text, and generated PDFs.
- S3 is left optional through environment variables for future offloading.

#### Production Notes

- Prompting enforces grounded generation and asks the model to refuse unsupported claims.
- Local fallback behavior is included for environments without an OpenAI key, which keeps development flows working.
- OpenAI-compatible local endpoints such as Ollama can be used for both chat generation and embeddings through `OPENAI_BASE_URL`.
- The fetch agent is intentionally isolated so it can be replaced with Playwright-based crawling or task queues later.
- Folder boundaries align with service ownership to simplify future extraction into workers or microservices.


# Chapter 5 — Implementation

## 5.1 Project Structure

```
ExamForge/
├── README.md
├── .gitignore
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── api/
│   │   │   ├── deps.py            ← get_current_user, require_roles
│   │   │   ├── router.py
│   │   │   └── routes/
│   │   │       ├── auth.py
│   │   │       ├── admin.py
│   │   │       ├── courses.py
│   │   │       ├── documents.py
│   │   │       ├── generation.py
│   │   │       └── system.py
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   └── session.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── admin.py
│   │   │   ├── course.py
│   │   │   ├── document.py
│   │   │   └── generated_paper.py
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── admin.py
│   │   │   ├── course.py
│   │   │   ├── document.py
│   │   │   ├── scan.py
│   │   │   └── generation.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── admin_service.py
│   │   │   ├── catalog_service.py
│   │   │   ├── document_service.py
│   │   │   ├── scan_service.py
│   │   │   ├── llm_client.py
│   │   │   ├── security.py
│   │   │   ├── agent/web_fetcher.py
│   │   │   ├── ingestion/parsers.py
│   │   │   ├── retrieval/
│   │   │   │   ├── embeddings.py
│   │   │   │   ├── vector_store.py
│   │   │   │   └── rag.py
│   │   │   ├── generation/
│   │   │   │   ├── generator.py
│   │   │   │   ├── pdf_generator.py
│   │   │   │   └── prompts.py
│   │   │   └── storage/file_storage.py
│   │   └── utils/seed.py
│   └── scripts/
│       ├── seed.py
│       ├── check_local_llm.py
│       ├── rbac_smoke_test.py
│       ├── e2e_workflow_test.py
│       ├── role_journey_test.py
│       ├── generation_e2e_test.py
│       └── frontend_e2e_test.py
├── frontend/
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.ts
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── globals.css
│   │   ├── page.tsx
│   │   ├── login/page.tsx
│   │   ├── logout/page.tsx
│   │   ├── dashboard/page.tsx
│   │   ├── admin/page.tsx
│   │   ├── admin/users/page.tsx
│   │   ├── teacher/page.tsx
│   │   ├── student/page.tsx
│   │   ├── staff/page.tsx
│   │   ├── courses/page.tsx
│   │   ├── documents/page.tsx
│   │   ├── papers/page.tsx
│   │   └── generate/page.tsx
│   ├── components/
│   │   ├── nav-bar.tsx
│   │   ├── route-guard.tsx
│   │   └── access-denied.tsx
│   └── lib/
│       ├── api.ts
│       ├── auth-context.tsx
│       └── session.ts
├── docs/
│   ├── api-examples.md
│   ├── architecture.md
│   ├── local-llm-setup.md
│   ├── ui-guide.md
│   ├── synopsis.md
│   ├── report.md            ← this document
│   ├── capture-screens.mjs
│   ├── build-presentation.py
│   ├── ExamForge-AI-Project-Presentation.pptx
│   └── screenshots/
└── infra/
    └── schema.sql
```

## 5.2 Technology Stack

### 5.2.1 Backend (Table 5.1)

| Component | Version | Purpose |
| --- | --- | --- |
| Python | 3.14 | Primary runtime |
| FastAPI | 0.115.12 | Async web framework, automatic OpenAPI |
| Uvicorn | 0.34.0 | ASGI server |
| SQLAlchemy | 2.0.40 | ORM |
| Pydantic | 2.x | Request/response validation |
| pydantic-settings | 2.8.1 | `.env`-driven configuration |
| python-multipart | 0.0.20 | File upload parsing |
| ReportLab | 4.3.1 | PDF rendering |
| python-slugify | 8.0.4 | URL-safe slug generation |
| tenacity | 9.0.0 | Retry logic for HTTP fetches |

### 5.2.2 Frontend (Table 5.2)

| Component | Version | Purpose |
| --- | --- | --- |
| Next.js | 15.5.6 | React framework, App Router |
| React | 19.0.0 | UI library |
| TypeScript | 5.8.2 | Static typing |
| @types/node | 22.13.13 | Node typings |

### 5.2.3 RAG / Data layer (Table 5.3)

| Component | Version | Purpose |
| --- | --- | --- |
| OpenAI Python SDK | 1.70.0 | LLM client (works with OpenAI-compatible endpoints) |
| FAISS-CPU | 1.13.2 | Vector similarity search |
| NumPy | 2.4.3 | Vector mathematics |
| pdfplumber | 0.11.5 | PDF text extraction |
| PyMuPDF | 1.25.4 | PDF text extraction (fallback) |
| python-docx | 1.1.2 | DOCX text extraction |
| pytesseract | 0.3.13 | OCR for scanned PDFs |
| Pillow | 11.1.0 | Image handling for OCR |
| httpx | 0.28.1 | Async HTTP client |
| beautifulsoup4 | 4.13.3 | HTML parsing |

## 5.3 Configuration

The backend reads its configuration from a `.env` file via `pydantic-settings`:

```env
APP_NAME=ExamForge AI
APP_ENV=development
APP_HOST=0.0.0.0
APP_PORT=8000
CORS_ORIGINS=http://127.0.0.1:3000,http://localhost:3000
SECRET_KEY=dev-secret-rotate-in-prod

DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=offline
OPENAI_BASE_URL=
OPENAI_MODEL=gpt-4.1-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-large

DEFAULT_CHUNK_SIZE=1200
DEFAULT_CHUNK_OVERLAP=150
RETRIEVAL_TOP_K=6
```

`SECRET_KEY` is the HMAC key for JWT signing. `OPENAI_API_KEY=offline` activates the templated fallback. To use Ollama:

```env
DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://127.0.0.1:11434/v1
OPENAI_MODEL=qwen2.5:3b
OPENAI_EMBEDDING_MODEL=nomic-embed-text
```

## 5.4 Backend Bootstrap

`app/main.py` constructs the FastAPI application, mounts CORS middleware, registers the router, and ensures tables exist on startup:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router
from app.core.config import get_settings
from app.db.session import create_db_and_tables

settings = get_settings()
app = FastAPI(title=settings.app_name, version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()

@app.get("/health", tags=["system"])
def healthcheck():
    return {"status": "ok", "environment": settings.app_env}

app.include_router(api_router, prefix="/api")
```

## 5.5 Frontend Bootstrap

`frontend/app/layout.tsx` wraps every page with the `AuthProvider` and the role-aware `<NavBar>`:

```tsx
import "./globals.css";
import { AuthProvider } from "../lib/auth-context";
import { NavBar } from "../components/nav-bar";

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <AuthProvider>
          <NavBar />
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}
```

The `AuthProvider` validates the stored JWT on mount (by calling `/api/auth/me`) and clears it if invalid. Page components consume the session via the `useAuth()` hook.

## 5.6 Development Methodology

The project follows an **Iterative-Incremental** model with eight iterations of one to two weeks each:

1. Inception — repository scaffolding, dependency selection.
2. Authentication & RBAC.
3. Catalogue & document ingestion.
4. Embedding & retrieval.
5. Generation pipeline.
6. Role-aware frontend.
7. Testing & documentation.
8. Submission — GitHub publication, viva preparation.

Each iteration ends with working code committed to GitHub, ensuring continuous delivery of value and easy rollback.

---

# Chapter 6 — Role-Based Access Control (RBAC)

## 6.1 Role Model

ExamForge AI uses a flat four-role model (Figure 6.1):

```
                  ┌──────────────────┐
                  │      Admin       │
                  │ (super-user)     │
                  └─────────┬────────┘
                            │ delegates content ops
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
  ┌─────────┐         ┌─────────┐         ┌─────────┐
  │ Teacher │         │  Staff  │         │ Student │
  │         │         │ (ops)   │         │         │
  └─────────┘         └─────────┘         └─────────┘
   Generates +         Maintains            Generates
   manages             documents            practice
   content                                  papers
```

### 6.1.1 Role characterisation

- **Admin** — full platform control. Creates teachers, students, and staff. Inspects platform totals. Promotes / demotes roles. Cannot delete their own account (UI guard + button disabled).
- **Teacher** — creates courses, adds subjects, ingests documents, generates papers. Cannot manage users.
- **Student** — browses the catalogue, generates practice papers, downloads PDFs. Cannot upload or manage content.
- **Staff** — uploads, scans, and fetches documents. Cannot generate papers or manage users / courses.

## 6.2 RBAC Permission Matrix (Table 6.1)

| Action | Admin | Teacher | Student | Staff |
| --- | --- | --- | --- | --- |
| Sign in / view own profile | ✓ | ✓ | ✓ | ✓ |
| Browse public catalogue | ✓ | ✓ | ✓ | ✓ |
| Create course | ✓ | ✓ | ✗ | ✗ |
| Add subject | ✓ | ✓ | ✗ | ✓ |
| Upload / scan / fetch documents | ✓ | ✓ | ✗ | ✓ |
| List documents | ✓ | ✓ | ✗ | ✓ |
| Generate sample paper | ✓ | ✓ | ✓ | ✗ |
| List generated papers | ✓ | ✓ | ✓ | ✓ |
| Download generated paper | ✓ | ✓ | ✓ | ✓ |
| List all users | ✓ | ✗ | ✗ | ✗ |
| Create user | ✓ | ✗ | ✗ | ✗ |
| Update user role / status | ✓ | ✗ | ✗ | ✗ |
| Delete user | ✓ | ✗ | ✗ | ✗ |
| View admin overview (totals) | ✓ | ✗ | ✗ | ✗ |

## 6.3 Token Format

A JWT issued by ExamForge AI contains the following fields:

```json
{
  "sub": "teacher",          // username
  "role": "teacher",         // user role
  "uid": 2,                  // user id
  "exp": 1799999999          // unix timestamp, 12 hours in the future
}
```

The token is the Base64URL of the payload, then a dot, then the Base64URL of `HMAC-SHA256(SECRET_KEY, base64url(payload))`. Tokens are stateless: they are not persisted server-side.

## 6.4 Backend Enforcement

`app/api/deps.py` exposes two dependency functions used by every protected endpoint:

```python
def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, detail="Missing auth token.")
    payload = decode_access_token(authorization.split(" ", 1)[1])
    user = db.query(User).filter(User.username == payload.get("sub")).first()
    if not user or not user.is_active:
        raise HTTPException(401, detail="User not found or inactive.")
    return user


def require_roles(*roles: str):
    def _checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in roles:
            raise HTTPException(
                403,
                detail=f"Role '{current_user.role}' is not permitted for this action.",
            )
        return current_user
    return _checker
```

A protected route is wired up as follows:

```python
@router.post("/courses", response_model=CourseRead, status_code=201)
def create_course(
    payload: CourseCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles("admin", "teacher")),
) -> CourseRead:
    return CatalogService(db).create_course(payload)
```

If a student attempts `POST /api/courses`, FastAPI's dependency injection runs `get_current_user` first (decodes the token), then `require_roles("admin", "teacher")` raises a 403 before the handler body executes.

## 6.5 Frontend Enforcement

The frontend has two complementary mechanisms:

1. **`<RouteGuard roles={[...]}>`** — wraps every protected page. It reads `useAuth()`, redirects guests to `/login?next=...`, shows a "Loading session..." skeleton while the session is being verified, and renders an `<AccessDenied>` panel when the role does not match.
2. **Conditional rendering** — within each page, `useAuth().hasRole(...)` is used to show/hide buttons. For example, the `/courses` page hides the "Create course" form for staff and students.

```tsx
// app/admin/users/page.tsx
export default function AdminUsersPage() {
  return (
    <RouteGuard roles={["admin"]}>
      <UsersInner />
    </RouteGuard>
  );
}
```

```tsx
// frontend/components/route-guard.tsx
useEffect(() => {
  if (!loaded) return;
  if (!session) {
    const next = encodeURIComponent(pathname || "/dashboard");
    router.replace(`/login?next=${next}`);
  }
}, [loaded, session, router, pathname]);

if (!loaded) return <Loading />;
if (!session) return null;
if (roles && !roles.includes(session.user.role)) {
  return <AccessDenied requiredRoles={roles} userRole={session.user.role} />;
}
return <>{children}</>;
```

## 6.6 Self-Lock Prevention

The user-management UI explicitly disables role-change, status-toggle, and delete buttons on the row corresponding to the currently signed-in admin. This prevents an admin from accidentally locking themselves out:

```tsx
disabled={user.id === session.user.id}
```

---

# Chapter 7 — Retrieval-Augmented Generation Pipeline

## 7.1 Pipeline Overview (Figure 7.1)

```
                        Retrieval-Augmented Generation Pipeline
       ┌────────────────────────────────────────────────────────────────┐
       │                                                                │
       │  Topic + Difficulty                                            │
       │       │                                                        │
       │       ▼                                                        │
       │  ┌─────────────┐    embed     ┌──────────────────┐             │
       │  │ Embedding   │ ───────────▶ │  FAISS Index     │             │
       │  │ Service     │              │  (top-K nearest) │             │
       │  └─────────────┘              └────────┬─────────┘             │
       │                                        │                       │
       │                                        ▼                       │
       │                                ┌──────────────────┐            │
       │                                │ Filter by        │            │
       │                                │ subject_id       │            │
       │                                └────────┬─────────┘            │
       │                                         │                      │
       │                                         ▼                      │
       │  ┌──────────────────────────────────────────────────────────┐  │
       │  │  Build prompt (system + user)                            │  │
       │  │  [retrieved chunks inlined as context]                   │  │
       │  └────────────────────────┬─────────────────────────────────┘  │
       │                           │                                    │
       │                  ┌────────┴────────┐                           │
       │                  │                 │                           │
       │                  ▼                 ▼                           │
       │           ┌────────────┐    ┌────────────────┐                 │
       │           │ LLM call   │    │  Templated     │                 │
       │           │ (OpenAI /  │ ╳  │  fallback      │                 │
       │           │  Ollama)   │    │                │                 │
       │           └─────┬──────┘    └───────┬────────┘                 │
       │                 │                   │                          │
       │                 └────────┬──────────┘                          │
       │                          ▼                                     │
       │              ┌───────────────────────┐                         │
       │              │  JSON: mcqs / short / │                         │
       │              │  long / notes         │                         │
       │              └───────────┬───────────┘                         │
       │                          ▼                                     │
       │              ┌───────────────────────┐                         │
       │              │  Assemble paper       │                         │
       │              │  (3 sections)         │                         │
       │              └───────────┬───────────┘                         │
       │                          ▼                                     │
       │              ┌───────────────────────┐                         │
       │              │  ReportLab renders    │                         │
       │              │  → A4 PDF             │                         │
       │              └───────────┬───────────┘                         │
       │                          ▼                                     │
       │              ┌───────────────────────┐                         │
       │              │  storage/generated/   │                         │
       │              │  <slug>.pdf           │                         │
       │              └───────────────────────┘                         │
       └────────────────────────────────────────────────────────────────┘
```

## 7.2 Document Ingestion

When a teacher or staff member uploads a document, the system:

1. **Saves the file** under `storage/documents/<course_code>/<subject_code>/<timestamped-name>`.
2. **Parses the text** using:
   - `pdfplumber` for `.pdf` (with `PyMuPDF` as a secondary path).
   - `python-docx` for `.docx`.
   - Plain reader for `.txt`.
   - OCR via `pytesseract` if the PDF appears to be image-based.
3. **Saves the processed plain-text** copy under `storage/processed/<course_code>/<subject_code>/<title>.txt`.
4. **Chunks the text** into ~1200-character overlapping chunks (overlap = 150).
5. **Embeds each chunk** via the configured embedding model (or a deterministic hash-based fallback when offline).
6. **Stores** each chunk row in `embeddings` with a unique `vector_id`, and adds the vector to the FAISS index.
7. **Updates** the `documents.status` to `indexed`.

### 7.2.1 Chunking and retrieval parameters (Table 7.1)

| Parameter | Default | Source |
| --- | --- | --- |
| Chunk size (characters) | 1200 | `DEFAULT_CHUNK_SIZE` |
| Chunk overlap (characters) | 150 | `DEFAULT_CHUNK_OVERLAP` |
| Retrieval top-K | 6 | `RETRIEVAL_TOP_K` |
| Embedding dimensionality | model-dependent | `OPENAI_EMBEDDING_MODEL` |
| Offline fallback dimensionality | 64 | hard-coded |

The offline fallback embedding is computed by accumulating byte-level histograms in a 64-dim vector and normalising. It is a low-fidelity signal but enables retrieval without any external dependency.

## 7.3 Retrieval

`RetrievalService.retrieve_context(query, subject_id, top_k)` does the following:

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
            filtered.append({
                "vector_id": c["vector_id"],
                "score": c["score"],
                "chunk_text": row.chunk_text,
                "document_id": row.document_id,
                "chunk_index": row.chunk_index,
            })
    return filtered
```

The crucial step is the **subject filter** — even if a chunk from another subject is the global nearest neighbour, it is excluded. This prevents leakage across subjects (e.g., a Mathematics paper retrieving Physics chunks).

## 7.4 Prompt Design

The system prompt:

```
You are ExamForge AI, an academic assessment generator.
Use only the retrieved source context to create questions.
If the context is insufficient, say more source material is required instead of inventing facts.
Return valid JSON matching the requested schema.
```

The user prompt (template):

```
Create an assessment set for topic "<TOPIC>" at difficulty "<DIFFICULTY>".
Ground every question in the supplied context.

Required output JSON structure:
{
  "mcqs": [{"question": "", "options": ["", "", "", ""], "answer": "", "explanation": ""}],
  "short_questions": [{"question": "", "answer_points": ["", ""]}],
  "long_questions": [{"question": "", "answer_outline": ["", ""]}],
  "source_coverage_notes": [""]
}

Counts:
- mcqs: <MCQ_COUNT>
- short_questions: <SHORT_COUNT>
- long_questions: <LONG_COUNT>

Context:
<RETRIEVED CHUNKS, JOINED BY DOUBLE NEWLINE>
```

The OpenAI client is invoked with `response_format={"type": "json_object"}` so the model is constrained to emit valid JSON.

## 7.5 Resilient Fallback

If any of the following happens, the service falls back to a templated generator:

- `OPENAI_API_KEY` is one of the offline sentinels (`offline`, `fake`, `fallback`, `none`, …).
- The OpenAI client raises a connection error, timeout, or any other exception.
- The LLM returns malformed JSON.

The templated generator uses the topic + retrieved chunks (if any) to compose deterministic-but-meaningful questions. Each MCQ stem references either the retrieved chunk (when present) or the topic; short and long question stems cycle through pre-defined templates ("Define X and list two key properties", "Discuss X in depth: definition, mechanism, and an example", etc.).

The pipeline therefore **always** produces a valid PDF. Fallback usage is recorded in the `source_coverage_notes` so the user is informed.

## 7.6 PDF Rendering

`PaperPdfGenerator.render(output_path, paper_payload)` builds an A4 PDF using ReportLab:

- Title (centred, ≈18 pt).
- Italicised "Instructions: …" paragraph.
- Three sections (Section A — MCQ, Section B — Short, Section C — Long), each with a heading style and numbered questions.
- For MCQs, options are listed `<br/>`-separated.
- For short / long questions, `answer_points` / `answer_outline` are rendered as a small grey bullet list.
- A "Source coverage notes" footer lists fallback / retrieval notes.

Every text field is HTML-escaped before being passed to the ReportLab paragraph — this prevents injection attacks (a question stem containing `<font color="red">` cannot recolour the PDF).

## 7.7 Authenticated Download

Downloading a generated PDF cannot use a plain `<a href="...">` because that would not include the `Authorization: Bearer …` header. The frontend instead uses a **fetch + Blob** pattern:

```ts
export async function downloadPaper(token, paperId, filename?) {
  const response = await fetch(paperDownloadUrl(paperId), {
    headers: authHeaders(token),
  });
  if (!response.ok) throw new Error(await response.text());
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename || `paper-${paperId}.pdf`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
```

The token never appears in the URL, browser history, or server logs.

---

# Chapter 8 — User Interface and Screens

The frontend exposes 14 routes. The screen-by-screen reference that follows is reproduced verbatim from the project's UI Guide so that every screenshot and every per-button-action description is part of this report. All screens were captured automatically with a Playwright script (`docs/capture-screens.mjs`) and the script can be re-run any time the UI changes.

A screen-by-screen reference for every page in the ExamForge AI frontend, with
the action behind every button, link, and form field.

The screenshots in this guide were captured automatically by
[capture-screens.mjs](capture-screens.mjs) running headless Chromium against the
live frontend at `http://127.0.0.1:3000` and the live backend at
`http://127.0.0.1:8000`. All four demo accounts were used so the screens reflect
what each role actually sees.

---

### Table of contents

1. [Anonymous (signed-out) screens](#anonymous-signed-out-screens)
   - [Public landing](#public-landing--)
   - [Login](#login--login)
   - [Logged-out banner](#logged-out-banner--loginloggedout1)
2. [Cross-role components](#cross-role-components)
   - [Navigation bar](#navigation-bar)
   - [Access denied panel](#access-denied-panel)
3. [Admin screens](#admin-screens)
   - [Admin dashboard](#admin-dashboard--admin)
   - [User management](#user-management--adminusers)
   - [Courses (admin view)](#courses-admin-view--courses)
   - [Documents (admin view)](#documents-admin-view--documents)
   - [Papers (admin view)](#papers-admin-view--papers)
   - [Generate paper (admin view)](#generate-paper-admin-view--generate)
4. [Teacher screens](#teacher-screens)
5. [Student screens](#student-screens)
6. [Staff screens](#staff-screens)
7. [Demo credentials](#demo-credentials)

---

### Anonymous (signed-out) screens

#### Public landing — `/`

![Public landing page](screenshots/home-public.png)

The marketing landing page. Anyone can see this without a token; signed-in
users get auto-redirected to their role workspace.

| Element | Action |
|---|---|
| **Sign in** button (primary) | Navigates to `/login`. |
| **API Docs** button | Opens `http://localhost:8000/docs` (FastAPI Swagger). |
| Catalog table | Public read of `GET /api/courses` — no auth required. Lists up to 8 seeded courses with subject counts. |
| Top-right **Sign in** link in navbar | Navigates to `/login`. |

---

#### Login — `/login`

![Login screen](screenshots/login.png)

Single-step sign-in for every role. The right side has one-click presets that
autofill the form so you can try any role instantly.

| Element | Action |
|---|---|
| **Username or email** field | Accepts either. The backend matches on `User.username` OR `User.email`. |
| **Password** field | Standard password input; pressing **Enter** submits the form. |
| **Sign in** button | Calls `POST /api/auth/login`. On success, the JWT and the user object are saved to `localStorage` under `examforge-session` and the page redirects to the role's home (`/admin`, `/teacher`, `/student`, or `/staff`). On failure, an inline red error box appears. |
| **Admin / Teacher / Student / Staff** preset cards | Click any card — its username/password is autofilled into the form. They do **not** auto-submit; you still click **Sign in**. |
| Logged-out banner (when present) | Shown only when the URL is `/login?loggedOut=1`. |
| `?next=/some/path` query parameter | Carried through login; after success the user is sent to `next` instead of their default home. |

---

#### Logged-out banner — `/login?loggedOut=1`

![Login with logged-out banner](screenshots/login-with-logged-out-banner.png)

Same screen as above but with a green confirmation banner — `/logout` redirects
here so the user gets a clear "you're out" signal.

---

### Cross-role components

#### Navigation bar

The top nav reshapes based on `session.user.role`. The brand always links to
the user's home page.

| Role | Links shown |
|---|---|
| **anonymous** | Home · Sign in |
| **admin** | Dashboard · Users · Courses · Documents · Papers · Generate · {role badge} {full name} · Sign out |
| **teacher** | Workspace · Courses · Documents · Papers · Generate · {badge} {name} · Sign out |
| **student** | Workspace · Catalog · My Papers · Generate · {badge} {name} · Sign out |
| **staff** | Workspace · Catalog · Documents · {badge} {name} · Sign out |

| Element | Action |
|---|---|
| **Brand** ("ExamForge AI") | Authenticated → goes to `/dashboard` (which routes to role home). Anonymous → goes to `/`. |
| Any nav link | Standard SPA navigation. The current route is highlighted with the `.active` class. |
| **Role badge** (chip) | Pure visual indicator (admin = red, teacher = blue, student = green, staff = purple). |
| **Sign out** button | Navigates to `/logout`, which clears `localStorage` keys (`examforge-session`, legacy `examforge-admin-token`) and redirects to `/login?loggedOut=1`. |

#### Access denied panel

![Access denied](screenshots/access-denied.png)

Shown when an authenticated user visits a route their role can't enter (for
example: a student opening `/admin`, or staff opening `/generate`).

| Element | Action |
|---|---|
| **Back to dashboard** button | Navigates to `/dashboard` (which then routes to the role's home). |
| **Sign out** button | Navigates to `/logout`. |

---

### Admin screens

#### Admin dashboard — `/admin`

![Admin dashboard](screenshots/admin-dashboard.png)

The landing page for admins. Pulls data from `/api/admin/overview`,
`/api/admin/courses`, `/api/admin/documents`, and `/api/admin/generated-papers`.

| Element | Action |
|---|---|
| **Manage users** button | Goes to `/admin/users`. |
| **Manage courses** button | Goes to `/courses` (admin sees the create-course form there). |
| **Manage documents** button | Goes to `/documents`. |
| **Generate paper** button | Goes to `/generate`. |
| Platform totals tiles | Read-only metrics of every entity (courses, subjects, documents, generated papers, users, admins, teachers, students, staff). |
| Courses preview table | Shows up to 8 courses with subject counts. |
| Documents preview table | Shows up to 8 documents with their ingestion status. |
| Generated papers table | Shows up to 10 papers with title, slug, and storage path. |

---

#### User management — `/admin/users`

![User management](screenshots/admin-users.png)

Admin-only CRUD page for users. Hitting this page as a non-admin renders the
[Access denied panel](#access-denied-panel).

| Element | Action |
|---|---|
| **Username / Email / Password / Full name** fields | Inputs for the new user. Backend enforces unique username + email. |
| **Role** dropdown | One of `admin`, `teacher`, `student`, `staff`. |
| **Create user** button | `POST /api/auth/users` with the form values. On success the table refreshes and a green confirmation banner appears. On 409 (duplicate) or 422 (validation), a red error banner appears. |
| Per-row **Role** dropdown | Calls `PATCH /api/auth/users/{id}` with `{role: "newRole"}`. Disabled for the currently signed-in admin to avoid self-locking. |
| Per-row **Active / Disabled** toggle | Calls `PATCH /api/auth/users/{id}` with `{is_active: !current}`. A disabled user cannot log in. Disabled for the current admin. |
| Per-row **Delete** button | Confirms via `confirm()`, then `DELETE /api/auth/users/{id}`. Disabled for the current admin. |
| Roles legend (right panel) | Static documentation of what each role can do. |

---

#### Courses (admin view) — `/courses`

![Courses (admin)](screenshots/admin-courses.png)

Admins and teachers see two creation forms; staff sees only the "Add subject"
form; students see neither.

| Element | Action |
|---|---|
| **Course name / Code / Description** fields | Input for a new top-level course. |
| **Create course** button (admin/teacher only) | `POST /api/courses`. Returns `409` if name or code already exists; the page surfaces a friendly error in that case. |
| **Course** dropdown (in Add subject) | Selects which course the new subject belongs to. |
| **Subject name / Code** fields | Input for a new subject. |
| **Add subject** button (admin/teacher/staff) | `POST /api/subjects` with `course_id`, `name`, `code`. |
| Course tiles (bottom) | One card per course showing code and the list of its subjects. Read-only. |

---

#### Documents (admin view) — `/documents`

![Documents (admin)](screenshots/admin-documents.png)

Document ingestion. Admin / teacher / staff can use this; students get the
[Access denied panel](#access-denied-panel).

| Element | Action |
|---|---|
| **Course** + **Subject** dropdowns | Targets the next upload/scan to a specific subject. |
| **Choose File** input | Picks a `.pdf`, `.docx`, or `.txt` from disk. |
| **Upload and index** button | `POST /api/documents/upload` (multipart). The file is parsed, chunked, embedded, and stored. The "All documents" table refreshes. |
| **Directory path** field | Local path on the **backend** machine (the server reads it directly). |
| **Scan and index** button | `POST /api/documents/scan` with `directory_path` and `recursive: true`. Returns the count of files indexed. |
| Status tiles | Live counts of total / indexed / pending documents. |
| All documents table | Read-only listing from `GET /api/documents`. |

---

#### Papers (admin view) — `/papers`

![Papers (admin)](screenshots/admin-papers.png)

Listing of every paper that has ever been generated. Visible to every
authenticated user (data comes from `GET /api/generated-papers`).

| Element | Action |
|---|---|
| **Generate a new paper** button | Goes to `/generate`. |
| Per-row **Download PDF** button | Calls `downloadPaper(token, id, "${slug}.pdf")` — the helper does `fetch` with `Authorization: Bearer …`, turns the response into a `Blob`, creates an object URL, and triggers a real download. The downloaded filename is the paper's slug. |

---

#### Generate paper (admin view) — `/generate`

![Generate paper (admin)](screenshots/admin-generate.png)

The same `/generate` page is used by admin, teacher, and student. Staff is
denied. The screen shows the LLM provider/status panel on the right.

| Element | Action |
|---|---|
| **Course / Subject** dropdowns | Picks where retrieval will scope its search. Subject auto-resets when course changes. |
| **Topic** field | Free-text. Used in retrieval and as the seed for fallback content. |
| **Difficulty** dropdown | `easy`, `medium`, or `hard`. The backend validates this. |
| **Paper title** field | Used as the PDF title and to compute the URL slug. |
| **MCQ / Short / Long count** fields | Number inputs (clamped to reasonable maxes by the form: 50, 30, 20). |
| **Instructions** textarea | Free-text instructions block printed at the top of the PDF. |
| **Generate paper** button | `POST /api/generate-paper` with all the fields. The pipeline retrieves grounded chunks (or falls back to templated questions), composes a paper, renders a PDF, and returns the new paper plus a download URL. The activity line below updates as the request progresses. |
| **View all papers** button | Navigates to `/papers`. |
| **Download PDF** button (in the result panel after a successful generation) | Calls the same auth-aware blob download helper used on `/papers`. |
| LLM status panel | Shows provider, model, and a **Configured / Fallback** dot. When the system is offline (no key), generation still works using a templated fallback. |

---

### Teacher screens

#### Teacher workspace — `/teacher`

![Teacher workspace](screenshots/teacher-workspace.png)

The teacher's home page, surfacing recent activity and shortcut buttons.

| Element | Action |
|---|---|
| **Generate paper** button | Goes to `/generate`. |
| **Manage documents** button | Goes to `/documents`. |
| **Manage courses** button | Goes to `/courses`. |
| At-a-glance tiles | Four counters: Courses, Subjects, Documents, Papers — fetched from the listing endpoints. |
| Recent papers / Recent documents tables | First 5 rows from `GET /api/generated-papers` and `GET /api/documents`. |

#### Teacher: courses — `/courses`

![Teacher courses](screenshots/teacher-courses.png)

Same page as admin but no admin-only banners. Teachers can create courses and
subjects (same buttons as the admin view above).

#### Teacher: documents — `/documents`

![Teacher documents](screenshots/teacher-documents.png)

Same upload + scan workflow as admin.

#### Teacher: papers — `/papers`

![Teacher papers](screenshots/teacher-papers.png)

Listing + download buttons. Same auth-aware download helper.

#### Teacher: generate — `/generate`

![Teacher generate](screenshots/teacher-generate.png)

Identical generation form as the admin view.

---

### Student screens

#### Student workspace — `/student`

![Student workspace](screenshots/student-workspace.png)

Student home with practice-paper shortcuts and a recent-paper download list.

| Element | Action |
|---|---|
| **Generate practice paper** button | Goes to `/generate`. |
| **Browse catalog** button | Goes to `/courses`. |
| **My papers** button | Goes to `/papers`. |
| **Generate for this course** button (per course tile) | Navigates to `/generate?course=<id>` so the generator pre-selects that course. |
| **What you can do** list | Static description of the student's role permissions. |
| Recently generated papers table | Per-row **Download** button uses the auth-aware helper (`downloadPaper(token, id, "${slug}.pdf")`). Errors render in an inline red error box below the table. |

#### Student: courses — `/courses`

![Student courses](screenshots/student-courses.png)

Read-only catalog browse. Students see no creation forms.

#### Student: papers — `/papers`

![Student papers](screenshots/student-papers.png)

Listing of all generated papers with download buttons.

#### Student: generate — `/generate`

![Student generate](screenshots/student-generate.png)

Generation form. Students can hit `POST /api/generate-paper`. Backend permits
admin / teacher / student; staff gets 403.

---

### Staff screens

#### Staff workspace — `/staff`

![Staff workspace](screenshots/staff-workspace.png)

Document-ops focused home page.

| Element | Action |
|---|---|
| **Manage documents** button | Goes to `/documents`. |
| **Browse catalog** button | Goes to `/courses`. |
| Document status tiles | Total / Indexed / Pending counts. |
| **What you can do** list | Documents staff cannot generate papers — that's reserved for teachers / students. |
| Recent documents table | Most recent ingestions. |

#### Staff: courses — `/courses`

![Staff courses](screenshots/staff-courses.png)

Staff cannot create courses, but they can add subjects. The "Create course"
form is hidden; the "Add subject" form is shown.

#### Staff: documents — `/documents`

![Staff documents](screenshots/staff-documents.png)

Identical upload + scan workflow to the admin/teacher view. Staff is the role
most likely to live on this page.

---

### Demo credentials

Seeded by `python backend/scripts/seed.py`. Click the matching card on the
[/login page](#login--login) to autofill, then **Sign in**.

| Role    | Username  | Password         | Lands on   |
|---------|-----------|------------------|------------|
| admin   | `admin`   | `ExamForge@123`  | `/admin`   |
| teacher | `teacher` | `Teacher@123`    | `/teacher` |
| student | `student` | `Student@123`    | `/student` |
| staff   | `staff`   | `Staff@123`      | `/staff`   |

---

### Re-capturing the screenshots

The screenshots above are not committed by hand — they're produced by
[capture-screens.mjs](capture-screens.mjs).

```bash
## 1. start backend (port 8000) and frontend (port 3000)
## 2. install playwright once
cd frontend && npm install --no-save playwright && npx playwright install chromium
## 3. run capture
node ../docs/capture-screens.mjs
```

The script logs in as each demo user via the API, seeds the resulting JWT into
`localStorage`, then walks every route taking full-page screenshots to
`docs/screenshots/`.


# Chapter 9 — Testing and Validation

## 9.1 Test Strategy

The project employs **black-box, end-to-end** testing against the running FastAPI service. Five Python scripts exercise the system via HTTP, and one verifies the frontend by issuing requests to Next.js. Each script returns a non-zero exit code if any check fails, making the suite suitable for CI integration.

## 9.2 Automated Test Suites (Table 9.1)

| Suite | File | Checks | Coverage |
| --- | --- | --- | --- |
| RBAC smoke | `scripts/rbac_smoke_test.py` | **24** | Login flows · negative auth · admin-only endpoints · role guards · admin user CRUD |
| End-to-end workflow | `scripts/e2e_workflow_test.py` | **21** | Each role's expected journey + token tampering + disabled-then-re-enabled login |
| Role journey | `scripts/role_journey_test.py` | **35** | Per-role checklist: every endpoint either 200 (allowed) or 403 (denied) |
| Generation E2E | `scripts/generation_e2e_test.py` | **13** | Paper generation as teacher / student · PDF magic bytes · admin listing · request validation |
| Frontend E2E | `scripts/frontend_e2e_test.py` | **42** | All 13 frontend routes return 200 · login presets render · landing shows public catalogue |
| **Total** | | **135 / 135** | |

All 135 checks pass against the live deployment.

## 9.3 Authentication Test Cases (Table 9.2)

| ID | Scenario | Expected Result |
| --- | --- | --- |
| AUTH-1 | Login as admin with correct password | 200, JWT returned |
| AUTH-2 | Login as teacher with correct password | 200, role=teacher in payload |
| AUTH-3 | Login as student with correct password | 200, role=student |
| AUTH-4 | Login as staff with correct password | 200, role=staff |
| AUTH-5 | Login with wrong password | 401, "Invalid credentials." |
| AUTH-6 | Login as non-existent user | 401, "Invalid credentials." |
| AUTH-7 | GET `/api/auth/me` with valid token | 200, returns user |
| AUTH-8 | GET `/api/auth/me` with no token | 401, "Missing auth token." |
| AUTH-9 | GET `/api/auth/me` with malformed token | 401, "Invalid token format." |
| AUTH-10 | GET `/api/auth/me` with tampered signature | 401, "Invalid token signature." |
| AUTH-11 | Login as a disabled user | 401 |
| AUTH-12 | Re-enable disabled user → login | 200 |

## 9.4 RBAC Enforcement Test Cases (Table 9.3)

| ID | Role | Request | Expected |
| --- | --- | --- | --- |
| RBAC-1 | admin | GET `/api/admin/overview` | 200 |
| RBAC-2 | teacher | GET `/api/admin/overview` | 403 |
| RBAC-3 | student | GET `/api/admin/overview` | 403 |
| RBAC-4 | staff | GET `/api/admin/overview` | 403 |
| RBAC-5 | admin | GET `/api/auth/users` | 200 |
| RBAC-6 | teacher / student / staff | GET `/api/auth/users` | 403 |
| RBAC-7 | teacher | POST `/api/courses` | 201 |
| RBAC-8 | student | POST `/api/courses` | 403 |
| RBAC-9 | staff | POST `/api/courses` | 403 |
| RBAC-10 | staff | POST `/api/documents/scan` | 200 / 404 (depending on path validity) |
| RBAC-11 | student | POST `/api/documents/scan` | 403 |
| RBAC-12 | student | POST `/api/generate-paper` | 200 |
| RBAC-13 | staff | POST `/api/generate-paper` | 403 |

## 9.5 Paper-Generation Test Cases (Table 9.4)

| ID | Scenario | Expected |
| --- | --- | --- |
| GEN-1 | Teacher generates with no indexed docs | 200, fallback used, valid PDF |
| GEN-2 | Teacher generates with indexed docs | 200, retrieval grounded |
| GEN-3 | Student generates a practice paper | 200 |
| GEN-4 | Staff attempts to generate | 403 |
| GEN-5 | Anonymous attempts to generate | 401 |
| GEN-6 | Difficulty = "wrong" | 422 (Pydantic validation) |
| GEN-7 | Download PDF with valid token | 200, content-type=application/pdf, magic bytes %PDF |
| GEN-8 | Download PDF without token | 401 |
| GEN-9 | Same title twice → unique slug suffix | 201 (slug-2, slug-3) |
| GEN-10 | Generated paper appears in `/api/generated-papers` listing | 200, includes new id |

## 9.6 Test Execution

Tests are run from the `backend/` directory after seeding the database:

```bash
python scripts/seed.py
python -m uvicorn app.main:app --port 8000 &
sleep 5
python scripts/rbac_smoke_test.py
python scripts/e2e_workflow_test.py
python scripts/role_journey_test.py
python scripts/generation_e2e_test.py
python scripts/frontend_e2e_test.py
```

Each script prints a per-check status line (PASS / FAIL) and exits with a non-zero code if any check fails. The most recent run produced **135 / 135 PASS** with zero unexpected errors in the backend log.

---

# Chapter 10 — Deployment and How to Run the Project

This chapter is a complete, step-by-step runbook covering the **backend (FastAPI)**, the **frontend (Next.js)**, and the optional **local LLM (Ollama)**. Anyone reading this chapter should be able to clone the repository and have the system running end-to-end in under 30 minutes.

## 10.1 Prerequisites

| Tool | Required version | Notes |
| --- | --- | --- |
| Git | any modern | for cloning the repo |
| Python | 3.11 or higher (developed on 3.14) | backend runtime |
| Node.js | 18 or higher (developed on 24) | frontend runtime; bundled `npm` is sufficient |
| Browser | Chrome, Edge, or Firefox | recent versions |
| Tesseract OCR | optional | only required for scanned-PDF OCR |
| Ollama | optional | only required for self-hosted LLM (see §10.6) |
| OpenAI API key | optional | alternative to Ollama for cloud LLM |

> **Note:** If you do not configure either Ollama or an OpenAI key, ExamForge AI still runs — it falls back to the templated offline generator and produces working PDFs.

## 10.2 Clone the Repository

```bash
git clone https://github.com/sandhyavermareeta0303-arch/examforge-ai.git
cd examforge-ai
```

The folder structure you should see after cloning is documented in §5.1.

## 10.3 Run the Backend (FastAPI)

The backend lives in the `backend/` folder. Run every command in this section from inside that folder.

### 10.3.1 Create and activate a virtual environment

**Windows (PowerShell or Git Bash):**

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
```

**Linux / macOS:**

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
```

Your shell prompt should now begin with `(.venv)`.

### 10.3.2 Install Python dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

The full dependency list is in [requirements.txt](../backend/requirements.txt) and includes FastAPI, SQLAlchemy, Pydantic, FAISS-CPU, ReportLab, OpenAI SDK, pdfplumber, python-docx, pytesseract, and a few utilities.

### 10.3.3 Configure the environment

Copy the example environment file and edit it:

```bash
# Windows
copy .env.example .env

# Linux / macOS
cp .env.example .env
```

The default `.env` has the following important keys (the rest can usually be left alone):

```env
APP_NAME=ExamForge AI
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000
CORS_ORIGINS=http://127.0.0.1:3000,http://localhost:3000
SECRET_KEY=dev-secret-rotate-in-prod

DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=offline                # ← change to a real key OR leave as 'offline'
OPENAI_BASE_URL=
OPENAI_MODEL=gpt-4.1-mini
OPENAI_EMBEDDING_MODEL=text-embedding-3-large
```

| Mode | What to set |
| --- | --- |
| **Offline (default — no LLM)** | Leave `OPENAI_API_KEY=offline` and `OPENAI_BASE_URL` empty. Templated generator runs. |
| **OpenAI cloud** | `OPENAI_API_KEY=sk-...`, leave `OPENAI_BASE_URL` empty. |
| **Local Ollama** | `OPENAI_API_KEY=ollama`, `OPENAI_BASE_URL=http://127.0.0.1:11434/v1`, change `OPENAI_MODEL` and `OPENAI_EMBEDDING_MODEL` to local models. See §10.6. |

For production, replace `SECRET_KEY` with a fresh random value:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

### 10.3.4 Seed the database

`scripts/seed.py` creates tables, seeds 11 demo courses with 50 subjects, and creates the four demo user accounts (admin, teacher, student, staff). It is idempotent — running it again updates the existing seed data in place rather than duplicating rows.

```bash
python scripts/seed.py
```

You should see the script complete silently (no output on success). To verify:

```bash
python -c "from app.db.session import SessionLocal; from app.models.user import User; \
  s=SessionLocal(); print([(u.id,u.username,u.role) for u in s.query(User).all()])"
```

Expected output:

```
[(1, 'admin', 'admin'), (2, 'teacher', 'teacher'), (3, 'student', 'student'), (4, 'staff', 'staff')]
```

### 10.3.5 Start the backend

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

(The `--reload` flag auto-restarts the server when source files change — useful during development. Drop it in production.)

You should see something like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### 10.3.6 Verify the backend

Open these URLs in a browser:

| URL | What it shows |
| --- | --- |
| `http://127.0.0.1:8000/health` | `{"status":"ok","environment":"development"}` |
| `http://127.0.0.1:8000/docs` | Swagger UI — interactive API explorer |
| `http://127.0.0.1:8000/redoc` | ReDoc — read-only API documentation |
| `http://127.0.0.1:8000/api/courses` | JSON list of seeded courses (no auth required) |

Or from the command line:

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"ExamForge@123"}'
```

The login response should contain `access_token` and a `user` object with `"role": "admin"`.

## 10.4 Run the Frontend (Next.js)

In a **second terminal**, leaving the backend running.

### 10.4.1 Install Node dependencies

```bash
cd frontend
npm install
```

This installs Next.js, React 19, TypeScript, and the type definitions. The first install takes a couple of minutes; subsequent installs are cached.

### 10.4.2 Configure the API URL (optional)

By default the frontend points at `http://localhost:8000/api`. To change it (for example if the backend runs on a different host), create `frontend/.env.local`:

```env
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000/api
```

### 10.4.3 Start the development server

```bash
npm run dev
```

You should see:

```
   ▲ Next.js 15.5.x
   - Local:        http://127.0.0.1:3000
   ✓ Ready in ~700 ms
```

### 10.4.4 Sign in

Open `http://127.0.0.1:3000/login` in a browser and click any of the demo preset cards (Admin / Teacher / Student / Staff). The form auto-fills with the corresponding credentials; click **Sign in** and you will be redirected to the role's dedicated workspace:

| Sign in as | Lands on |
| --- | --- |
| admin | `/admin` |
| teacher | `/teacher` |
| student | `/student` |
| staff | `/staff` |

### 10.4.5 Build for production

```bash
npm run build
npm start
```

`build` produces an optimised production build under `.next/`; `start` then serves it on port 3000.

## 10.5 First End-to-End Demonstration

A suggested 3-minute walkthrough that exercises the entire system:

1. **Sign in as `staff`** (`Staff@123`). Land on `/staff`.
2. Click **Manage documents** → land on `/documents`. Choose a course (e.g., "Bachelor of Computer Applications" → "Data Structures"). Click **Choose File**, pick a small PDF or TXT, and click **Upload and index**. Wait for the green confirmation banner.
3. Click **Sign out** (top-right). You are redirected to `/login?loggedOut=1`.
4. **Sign in as `teacher`** (`Teacher@123`). Click **Generate paper** in the navbar.
5. Pick the same course/subject, set Topic to a word that exists in the uploaded document (e.g., "Binary Trees"), set MCQ count = 5, Short = 3, Long = 1, and click **Generate paper**. A success line appears.
6. In the result panel below, click **Download PDF**. The browser saves the PDF.
7. Open the PDF — three sections (A — MCQ, B — Short, C — Long) with grounded questions, a footer of source coverage notes, and an instruction line at the top.
8. **Sign out** and **sign in as `admin`** (`ExamForge@123`). Visit `/admin/users` and create a new user.
9. **Sign in as `student`** (`Student@123`). Land on `/student`. Click **Generate practice paper** and produce a paper for revision.
10. Visit `/papers` and click **Download** on any paper — it downloads via the auth-aware fetch+Blob helper.

## 10.6 Run a Local LLM with Ollama (Optional)

Ollama provides an OpenAI-compatible HTTP endpoint for self-hosted models. ExamForge AI uses the same OpenAI SDK against either OpenAI's cloud or Ollama — the only difference is `OPENAI_BASE_URL`.

### 10.6.1 Recommended minimum stack

- **Runtime:** Ollama
- **Chat model:** `qwen2.5:3b` (≈ 2 GB on disk, runs comfortably on 8 GB RAM)
- **Embedding model:** `nomic-embed-text` (≈ 270 MB)
- **Database:** SQLite (no change needed for local dev)

### 10.6.2 Install and start Ollama

1. Download and install Ollama from https://ollama.com/download.
2. Pull the recommended models:

   ```bash
   ollama pull qwen2.5:3b
   ollama pull nomic-embed-text
   ```

3. Start the Ollama server (most installers run it as a background service automatically; otherwise):

   ```bash
   ollama serve
   ```

4. Confirm the OpenAI-compatible endpoint is reachable:

   ```bash
   curl http://127.0.0.1:11434/v1/models
   ```

   You should get a JSON list including `qwen2.5:3b` and `nomic-embed-text`.

### 10.6.3 Reconfigure ExamForge AI

Update `backend/.env`:

```env
DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://127.0.0.1:11434/v1
OPENAI_MODEL=qwen2.5:3b
OPENAI_EMBEDDING_MODEL=nomic-embed-text
```

The literal value `ollama` is just a placeholder so the SDK has *something* in `Authorization: Bearer …`; Ollama itself does not check it.

Restart the backend to pick up the new configuration.

### 10.6.4 Verify the wiring

```bash
curl http://127.0.0.1:8000/api/system/llm-status
```

Expected response:

```json
{
  "provider": "ollama",
  "model": "qwen2.5:3b",
  "embedding_model": "nomic-embed-text",
  "base_url": "http://127.0.0.1:11434/v1",
  "configured": true
}
```

The provided helper script also performs this check end-to-end:

```bash
python scripts/check_local_llm.py
```

After this point, every `POST /api/generate-paper` request will route through the local Ollama runtime — no per-call API cost and no internet dependency. If Ollama is offline or the model is missing, the system automatically falls back to the templated generator so the user still receives a paper.

### 10.6.5 Hardware tuning

| Hardware | Suggested chat model | Notes |
| --- | --- | --- |
| 4 – 8 GB RAM | `qwen2.5:1.5b` | Fast but lower quality output |
| 8 – 16 GB RAM | `qwen2.5:3b` (recommended default) | Good balance of speed and quality |
| 16 GB+ RAM | `qwen2.5:7b` or `llama3.1:8b` | Highest quality at ≈ 5 – 10× slower |

The embedding model (`nomic-embed-text`) is small enough to run on any machine with 4 GB RAM.

## 10.7 Run the Automated Test Suites

With the backend running on port 8000, from the `backend/` folder:

```bash
python scripts/rbac_smoke_test.py        # 24 checks
python scripts/e2e_workflow_test.py      # 21 checks
python scripts/role_journey_test.py      # 35 checks
python scripts/generation_e2e_test.py    # 13 checks
python scripts/frontend_e2e_test.py      # 42 checks  (requires frontend running too)
```

Each script returns a non-zero exit code if any check fails. The expected total is **135 / 135 PASS** (see Chapter 9 for full results).

## 10.8 Production Considerations

For a real production deployment, additional hardening is recommended:

1. **Database** — switch `DATABASE_URL` to PostgreSQL: `postgresql+psycopg://user:pass@host:5432/examforge`.
2. **Secret key** — generate a fresh, long `SECRET_KEY` and store it outside the repo (e.g., a secrets manager or environment-variable injection).
3. **Reverse proxy** — front the FastAPI service with Nginx or Caddy for TLS termination, gzip, and HTTP/2.
4. **Process manager** — run uvicorn behind `systemd`, `supervisord`, or Docker, with `--workers 4` (or `--workers $(nproc)`).
5. **Frontend** — `npm run build && npm start`, or static-export with `next export` and serve via the same reverse proxy.
6. **CORS** — restrict `CORS_ORIGINS` to the production frontend hostname only (no comma-separated wildcards).
7. **Cookies** — if the JWT is moved from `localStorage` to an `HttpOnly` cookie, add `Secure` and `SameSite=Strict` flags.
8. **Backup** — back up the SQL database, the FAISS index file (`storage/faiss.index`), and the `storage/` folder together — they must remain consistent.
9. **Rate-limiting** — add a Nginx `limit_req` zone or a FastAPI middleware (e.g., `slowapi`) to throttle login attempts and generation requests.
10. **Logging** — pipe uvicorn output to a structured logger (loguru / structlog) and ship logs to a central collector.
11. **Monitoring** — add `/health` to your monitoring system (already exposed); add a `/ready` endpoint that tests DB connectivity if needed.
12. **TLS** — enforce HTTPS at the reverse proxy and serve HSTS headers.

## 10.9 Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `{"detail":"Missing auth token."}` when downloading a PDF | Plain `<a href>` was used instead of the `downloadPaper` helper | Use `downloadPaper(token, id, filename)`; never embed the token in URLs. |
| Backend exits with `ModuleNotFoundError: fastapi` | Forgot to activate `.venv` | `source .venv/bin/activate` (or `.\.venv\Scripts\activate` on Windows). |
| Generation always falls back to templated | LLM not configured / unreachable | `curl http://127.0.0.1:8000/api/system/llm-status` and confirm `provider` and `base_url`. For Ollama, ensure `ollama serve` is running. |
| Frontend shows "Loading session..." forever | The token in localStorage is stale and `/api/auth/me` is failing | Visit `/logout` to clear the session, then sign in again. |
| Test suite gets connection-refused | Backend not running, or running on a different port | Start `uvicorn` on port 8000, then re-run the suite. |
| `IntegrityError: UNIQUE constraint failed` when creating a course | The course name or code already exists | Use a different name/code, or update the existing one. The service catches this and returns HTTP 409. |
| Paper PDF is empty / corrupt | ReportLab couldn't render the JSON shape | Inspect the response of `/api/generate-paper`; ensure `output_payload.sections` is a list. |
| OCR not working on scanned PDFs | Tesseract not installed or `TESSERACT_CMD` not set | Install Tesseract, set `TESSERACT_CMD=/path/to/tesseract` in `.env`. |
| `pymupdf` DLL load error on Windows + Python 3.14 | Known wheel-compatibility issue | The system uses pdfplumber as the primary parser; `fitz` is imported lazily so this error only triggers on certain scanned PDFs. Either downgrade Python or install Tesseract for the OCR path. |

---


## 10.10 Local LLM Setup Reference (verbatim)

The following text is reproduced verbatim from the project's local-LLM setup document.

This project supports a minimal fully local setup through an OpenAI-compatible endpoint such as Ollama.

#### Recommended Minimum Stack

- Runtime: Ollama
- Chat model: `qwen2.5:3b`
- Embedding model: `nomic-embed-text`
- Database: SQLite

#### Install Ollama

1. Download and install Ollama from `https://ollama.com/download`
2. Pull the models:

```powershell
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

3. Start the local model server if it is not already running:

```powershell
ollama serve
```

The OpenAI-compatible endpoint will be available at `http://127.0.0.1:11434/v1`.

#### Environment Configuration

Create `backend/.env` with:

```env
APP_NAME=ExamForge AI
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000
DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://127.0.0.1:11434/v1
OPENAI_MODEL=qwen2.5:3b
OPENAI_EMBEDDING_MODEL=nomic-embed-text
VECTOR_INDEX_PATH=storage/faiss.index
VECTOR_METADATA_PATH=storage/faiss_metadata.json
STORAGE_ROOT=storage
DOCUMENTS_ROOT=storage/documents
PROCESSED_ROOT=storage/processed
GENERATED_ROOT=storage/generated
DEFAULT_CHUNK_SIZE=1200
DEFAULT_CHUNK_OVERLAP=150
RETRIEVAL_TOP_K=6
```

#### Run Backend

From `backend/`:

```powershell
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

#### Verify Local LLM Wiring

1. Open `http://127.0.0.1:8000/docs`
2. Call `GET /api/system/llm-status`
3. Confirm:
   - `provider` is `ollama`
   - `model` is `qwen2.5:3b`
   - `embedding_model` is `nomic-embed-text`

You can also verify from the terminal:

```powershell
python scripts/check_local_llm.py
```

#### Suggested Test Flow

1. Create a course and subject
2. Scan a folder with `.txt`, `.docx`, or `.pdf` source files
3. Call `POST /api/generate-questions`
4. Call `POST /api/generate-paper`
5. Download the generated PDF

#### Notes

- If Ollama is not configured, the backend falls back to an offline generator stub for development.
- For very low-memory machines, you can try `qwen2.5:1.5b` as the generation model.
- For better answer quality on stronger hardware, use `qwen2.5:7b`.


# Chapter 11 — Results and Discussion

## 11.1 Achievement of Objectives

All eight objectives have been met:

| Objective | Status | Evidence |
| --- | --- | --- |
| O1 — Secure web platform | ✓ Achieved | FastAPI + Next.js running; JWT auth verified by AUTH-1 to AUTH-12 |
| O2 — Four-tier RBAC | ✓ Achieved | RBAC matrix verified by RBAC-1 to RBAC-13 |
| O3 — Multi-format ingestion | ✓ Achieved | PDF + DOCX + TXT parsers; OCR fallback present |
| O4 — Retrieval-grounded generation | ✓ Achieved | RAG pipeline verified by GEN-2 (retrieval grounded) |
| O5 — Per-role tailored UI | ✓ Achieved | `/admin`, `/teacher`, `/student`, `/staff` workspaces |
| O6 — Downloadable PDF | ✓ Achieved | `%PDF` magic bytes verified by GEN-7 |
| O7 — Offline-safe operation | ✓ Achieved | GEN-1: papers produced with `OPENAI_API_KEY=offline` |
| O8 — ≥ 100 automated checks | ✓ Achieved | 135 / 135 passing |

## 11.2 Performance Observations

| Operation | Latency (offline mode) | Notes |
| --- | --- | --- |
| Login | ~50 – 100 ms | PBKDF2 dominates |
| Course catalogue listing | ~20 – 50 ms | SQL + serialisation |
| Document upload + index (small TXT) | ~200 – 400 ms | Parse + chunk + embed + write |
| Paper generation (10/5/3 questions) | ~500 ms – 1 s | Templated fallback path |
| Paper PDF render | ~150 – 300 ms | ReportLab |
| PDF download | ~30 – 80 ms | File streaming |

In LLM-enabled mode, paper generation is dominated by the LLM round trip (typically 5 – 20 s for a 30-question paper depending on the model). Latencies above are measured on a Windows 11 development laptop (Intel Core i7, 16 GB RAM, SSD).

## 11.3 Limitations Encountered

1. **PyMuPDF on Python 3.14** — the wheel for `pymupdf` did not load on the development machine due to a missing native DLL. The system uses `pdfplumber` as the primary PDF parser; `pymupdf` is imported lazily inside `parsers.py` so its absence does not block startup.
2. **Playwright Python bindings** — `greenlet` could not be installed on Python 3.14 / Windows. UI screenshots were therefore captured via the Node.js Playwright runtime instead. The capture script lives at `docs/capture-screens.mjs` and is fully reproducible.
3. **Offline embedding fidelity** — the byte-level histogram fallback embedding is low-fidelity and will not produce strong semantic matches. Running with a real embedding model (OpenAI `text-embedding-3-large` or Ollama `nomic-embed-text`) is recommended whenever possible.

## 11.4 Lessons Learned

- **Server-side enforcement is non-negotiable.** Hiding a button on the frontend is UX, not security. The corresponding backend dependency (`require_roles`) is the actual permission boundary.
- **Authenticated downloads need a fetch + Blob pattern.** A naive `<a href="...">` cannot send the `Authorization` header and silently regresses to "Missing auth token."
- **An always-available fallback dramatically improves user trust.** Even in offline mode, ExamForge AI never says "we couldn't generate a paper" — it produces a templated PDF and tells the user where the gap is.
- **Stateless JWT means logout is a client-side operation only.** True server-side revocation requires a token blacklist or a refresh-token model — the current design accepts this trade-off.

---

# Chapter 12 — Conclusion and Future Work

## 12.1 Conclusion

ExamForge AI demonstrates how a layered web stack (FastAPI + Next.js) combined with retrieval-augmented generation and a four-tier RBAC layer can deliver a self-hostable, role-aware academic-assessment platform.

The project meets all eight stated objectives: it ships a secure web application with JWT authentication, enforces four distinct roles both at the API and UI level, ingests multi-format documents into a FAISS-backed vector index, generates retrieval-grounded sample papers (with a reliable templated fallback when the LLM is unavailable), exports downloadable PDFs, and is validated by 135 automated checks across five test suites.

The codebase is organised by concern (api / services / models / schemas) and is paired with comprehensive documentation: a 374-line UI guide, a 23-section synopsis, this report, and a 34-slide presentation deck. Re-running the build / capture scripts regenerates the documentation from the live system, ensuring it stays in sync with the code.

## 12.2 Future Work

The following enhancements build on the existing foundation:

1. **Auto-grading** — capture student answers to generated papers and grade MCQs automatically (and short answers via embedding similarity to reference answers).
2. **Multi-tenant isolation** — namespace courses, users, and storage per institution so a single deployment can serve multiple colleges.
3. **Granular per-course role assignments** — allow `teacher_X` to be the owner of `Course Y` but read-only on `Course Z`.
4. **Student-performance feedback loop** — adjust question difficulty based on aggregated correctness rates.
5. **Mobile-first responsive design** or a React Native companion app.
6. **Plagiarism / duplicate detection** across the generated-papers corpus.
7. **Background task queue** (Celery / RQ) for ingestion of large documents without blocking the API thread.
8. **Token refresh + revocation list** for true server-side logout and emergency session termination.
9. **Direct LMS integration** (Moodle, Google Classroom) via REST or LTI 1.3.
10. **Voice-driven generation** — a student speaks a topic and receives a PDF, useful for visually-impaired learners.

Each of the above is a distinct, implementable project in its own right. The current ExamForge AI codebase was deliberately structured (clean service layer, typed API contracts, automated tests) to make these future additions straightforward.

---

# References

[1] Ramírez, S. **FastAPI — Modern, fast (high-performance) web framework for building APIs with Python**. Available: https://fastapi.tiangolo.com (accessed 2026).

[2] Vercel. **Next.js Documentation — The React framework for production**. Available: https://nextjs.org/docs (accessed 2026).

[3] Bayer, M. et al. **SQLAlchemy 2.0 Documentation — The Python SQL toolkit and Object Relational Mapper**. Available: https://docs.sqlalchemy.org (accessed 2026).

[4] Colvin, S. et al. **Pydantic v2 Documentation**. Available: https://docs.pydantic.dev (accessed 2026).

[5] ReportLab Inc. **ReportLab User Guide — Open-source library for creating PDFs in Python**. Available: https://www.reportlab.com/docs/reportlab-userguide.pdf (accessed 2026).

[6] Johnson, J., Douze, M., Jégou, H. **Billion-scale similarity search with GPUs**. *arXiv:1702.08734*, 2017. (FAISS paper.) Available: https://engineering.fb.com/2017/03/29/data-infrastructure/faiss-a-library-for-efficient-similarity-search/

[7] OpenAI. **OpenAI API Documentation**. Available: https://platform.openai.com/docs (accessed 2026).

[8] Ollama Project. **Ollama — Run large language models locally**. Available: https://ollama.com (accessed 2026).

[9] Lewis, P. et al. **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks**. *Advances in Neural Information Processing Systems 33 (NeurIPS 2020)*. arXiv:2005.11401.

[10] Internet Engineering Task Force. **RFC 7519 — JSON Web Token (JWT)**. May 2015. Available: https://datatracker.ietf.org/doc/html/rfc7519

[11] Internet Engineering Task Force. **RFC 8018 — PKCS #5: Password-Based Cryptography Specification Version 2.1**. January 2017. Available: https://datatracker.ietf.org/doc/html/rfc8018

[12] OWASP Foundation. **OWASP Top Ten Web Application Security Risks**. Available: https://owasp.org/www-project-top-ten/ (accessed 2026).

[13] Ferraiolo, D. F., Sandhu, R., Gavrila, S., Kuhn, D. R., Chandramouli, R. **Proposed NIST Standard for Role-Based Access Control**. *ACM Transactions on Information and System Security*, Vol. 4, No. 3, August 2001.

[14] Pichler, R. **Agile Project Management with Scrum**. Pearson Education, 2010 — referenced for the iterative-incremental methodology.

[15] Jalote, P. **An Integrated Approach to Software Engineering**. Springer, 3rd Edition, 2005 — referenced for SDLC, DFD, and use-case diagrams.

[16] Sommerville, I. **Software Engineering**. Pearson, 10th Edition, 2015 — referenced for software architecture and testing strategies.

[17] Boehm, B. W. **A Spiral Model of Software Development and Enhancement**. *Computer*, Vol. 21, No. 5, May 1988 — referenced for risk-driven iterative methodology.

[18] Vaswani, A. et al. **Attention Is All You Need**. *NeurIPS 2017*. arXiv:1706.03762 — foundational transformer paper underlying modern LLMs.

[19] Devlin, J., Chang, M.-W., Lee, K., Toutanova, K. **BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding**. *NAACL 2019*. arXiv:1810.04805 — basis for many embedding models used in retrieval pipelines.

[20] Karpukhin, V. et al. **Dense Passage Retrieval for Open-Domain Question Answering**. *EMNLP 2020*. arXiv:2004.04906 — foundational dense-retrieval paper underlying modern RAG pipelines.

---

# Appendix A — Demo Credentials

| Role | Username | Password | Lands on |
| --- | --- | --- | --- |
| Admin | `admin` | `ExamForge@123` | `/admin` |
| Teacher | `teacher` | `Teacher@123` | `/teacher` |
| Student | `student` | `Student@123` | `/student` |
| Staff | `staff` | `Staff@123` | `/staff` |

These accounts are created by `python backend/scripts/seed.py`, which is idempotent (re-running updates existing accounts in place rather than creating duplicates).

---

# Appendix B — REST API Reference

The full OpenAPI specification is auto-generated by FastAPI and available at `http://localhost:8000/docs` (Swagger UI) or `http://localhost:8000/redoc` (ReDoc) when the backend is running.

| Module | Method | Endpoint | Access | Description |
| --- | --- | --- | --- | --- |
| Auth | POST | `/api/auth/login` | public | Returns JWT + user record |
| Auth | GET | `/api/auth/me` | any | Current user profile |
| Auth | GET | `/api/auth/users` | admin | List all users |
| Auth | POST | `/api/auth/users` | admin | Create a user |
| Auth | PATCH | `/api/auth/users/{id}` | admin | Update role / status / password |
| Auth | DELETE | `/api/auth/users/{id}` | admin | Delete a user |
| Catalog | GET | `/api/courses` | public | List courses + subjects |
| Catalog | POST | `/api/courses` | admin / teacher | Create a course |
| Catalog | POST | `/api/subjects` | admin / teacher / staff | Create a subject |
| Documents | GET | `/api/documents` | any | List indexed documents |
| Documents | POST | `/api/documents/upload` | admin / teacher / staff | Upload a file (multipart) |
| Documents | POST | `/api/documents/scan` | admin / teacher / staff | Scan a local folder |
| Documents | POST | `/api/fetch-documents` | admin / teacher / staff | Fetch from URL |
| Generation | POST | `/api/generate-questions` | admin / teacher / student | Question payload only |
| Generation | POST | `/api/generate-paper` | admin / teacher / student | Full paper + PDF |
| Generation | GET | `/api/generated-papers` | any | List all papers |
| Generation | GET | `/api/generated-papers/{id}/download` | any | Stream the PDF |
| System | GET | `/api/system/llm-status` | public | Provider + model info |
| Admin | POST | `/api/admin/login` | public | Legacy admin login (forwards to auth) |
| Admin | GET | `/api/admin/overview` | admin | Platform totals |
| Admin | GET | `/api/admin/courses` | admin | List courses |
| Admin | GET | `/api/admin/documents` | admin | List documents |
| Admin | GET | `/api/admin/generated-papers` | admin | List generated papers |

**Authentication header**: `Authorization: Bearer <jwt>` for all non-public endpoints.

**Error format**:

```json
{ "detail": "Human-readable explanation." }
```

with appropriate HTTP status (400 / 401 / 403 / 404 / 409 / 422 / 500).

---

# Appendix C — Selected Code Excerpts

## C.1 JWT helpers — `app/services/security.py`

```python
def create_access_token(subject, role=None, user_id=None, minutes=720):
    payload = {
        "sub": subject,
        "exp": int((datetime.now(UTC) + timedelta(minutes=minutes)).timestamp()),
    }
    if role is not None:
        payload["role"] = role
    if user_id is not None:
        payload["uid"] = user_id
    payload_b64 = base64.urlsafe_b64encode(
        json.dumps(payload, separators=(",", ":")).encode()
    ).decode().rstrip("=")
    sig = hmac.new(
        get_settings().secret_key.encode(),
        payload_b64.encode(),
        hashlib.sha256,
    ).digest()
    sig_b64 = base64.urlsafe_b64encode(sig).decode().rstrip("=")
    return f"{payload_b64}.{sig_b64}"


def decode_access_token(token):
    payload_b64, sig_b64 = token.split(".", 1)
    expected = hmac.new(
        get_settings().secret_key.encode(),
        payload_b64.encode(),
        hashlib.sha256,
    ).digest()
    actual = base64.urlsafe_b64decode(sig_b64 + "=" * (-len(sig_b64) % 4))
    if not hmac.compare_digest(expected, actual):
        raise HTTPException(401, "Invalid token signature.")
    payload = json.loads(
        base64.urlsafe_b64decode(payload_b64 + "=" * (-len(payload_b64) % 4))
    )
    if payload.get("exp", 0) < int(datetime.now(UTC).timestamp()):
        raise HTTPException(401, "Token expired.")
    return payload
```

## C.2 LLM client with offline detection — `app/services/llm_client.py`

```python
OFFLINE_SENTINELS = {
    "", "offline", "fake", "fallback", "none",
    "your_openai_api_key", "change-me",
}

class LLMClientFactory:
    def create_client(self) -> OpenAI | None:
        key = (self.settings.openai_api_key or "").strip()
        base = (self.settings.openai_base_url or "").strip()
        if not base and key.lower() in OFFLINE_SENTINELS:
            return None
        if not (key or base):
            return None
        return OpenAI(api_key=key or "local-dev", base_url=base or None)
```

## C.3 Generation service — graceful retrieval + LLM fallback — `app/services/generation/generator.py`

```python
async def generate_questions(self, payload):
    try:
        context_items = self.retrieval.retrieve_context(
            query=f"{payload.topic} {payload.difficulty}",
            subject_id=payload.subject_id,
        )
    except Exception as exc:
        logger.warning("Retrieval failed, continuing without context: %s", exc)
        context_items = []

    context = "\n\n".join(item["chunk_text"] for item in context_items)
    used_fallback = False

    if self.client and context:
        try:
            response = self._structured_completion(prompt)
        except Exception as exc:
            logger.warning("LLM completion failed, falling back: %s", exc)
            response = self._fallback_question_payload(payload, context_items)
            used_fallback = True
    else:
        response = self._fallback_question_payload(payload, context_items)
        used_fallback = True

    response["retrieval_context"] = context_items
    response["fallback_used"] = used_fallback
    return response
```

## C.4 Frontend session provider — `frontend/lib/auth-context.tsx`

```tsx
export function AuthProvider({ children }) {
  const [session, setSession] = useState(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    const stored = readStorage();
    if (!stored) { setLoaded(true); return; }
    let cancelled = false;
    getMe(stored.token)
      .then(user => {
        if (cancelled) return;
        const next = { token: stored.token, user };
        localStorage.setItem(STORAGE_KEY, JSON.stringify(next));
        setSession(next);
      })
      .catch(() => { localStorage.removeItem(STORAGE_KEY); setSession(null); })
      .finally(() => { if (!cancelled) setLoaded(true); });
    return () => { cancelled = true; };
  }, []);
  // signIn / signOut / refresh / hasRole helpers …
}
```

## C.5 Authenticated PDF download — `frontend/lib/api.ts`

```ts
export async function downloadPaper(token, paperId, filename?) {
  const response = await fetch(paperDownloadUrl(paperId), {
    headers: authHeaders(token),
  });
  if (!response.ok) throw new Error(await response.text() || "Failed");
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename || `paper-${paperId}.pdf`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
```

---

# Appendix E — API Usage Examples

This appendix shows a complete request/response example for every public-facing endpoint, in both raw HTTP form and an equivalent `curl` command. The examples assume the backend is running at `http://127.0.0.1:8000` (see §10.3).

## E.1 Authentication

### E.1.1 Log in and obtain a JWT

```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "ExamForge@123"
}
```

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"ExamForge@123"}'
```

**Response (200):**

```json
{
  "access_token": "eyJzdWIiOiJhZG1pbiIsInJvbGUiOiJhZG1pbiIsInVpZCI6MSwiZXhwIjox...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@examforge.local",
    "full_name": "ExamForge Administrator",
    "role": "admin",
    "is_active": true,
    "created_at": "2026-04-28T12:00:00Z"
  }
}
```

For every subsequent request below, include the header:

```
Authorization: Bearer <access_token>
```

### E.1.2 Get the current user

```http
GET /api/auth/me
Authorization: Bearer <token>
```

```bash
curl -H "Authorization: Bearer $TOKEN" http://127.0.0.1:8000/api/auth/me
```

### E.1.3 Sign out (frontend-only)

There is no `/api/auth/logout` endpoint because JWTs are stateless. The frontend clears the token from `localStorage` and redirects to `/login?loggedOut=1`.

## E.2 User Management (admin only)

### E.2.1 List all users

```http
GET /api/auth/users
Authorization: Bearer <admin-token>
```

### E.2.2 Create a user

```http
POST /api/auth/users
Authorization: Bearer <admin-token>
Content-Type: application/json

{
  "username": "alice",
  "email": "alice@school.edu",
  "password": "Alice@123",
  "full_name": "Alice Teacher",
  "role": "teacher"
}
```

### E.2.3 Update a user (role change, status, password)

```http
PATCH /api/auth/users/5
Authorization: Bearer <admin-token>
Content-Type: application/json

{
  "role": "admin",
  "is_active": true
}
```

### E.2.4 Delete a user

```http
DELETE /api/auth/users/5
Authorization: Bearer <admin-token>
```

Returns `204 No Content` on success.

## E.3 Course Catalogue

### E.3.1 List courses (public)

```http
GET /api/courses
```

### E.3.2 Create a course (admin / teacher)

```http
POST /api/courses
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Bachelor of Computer Applications",
  "code": "BCA",
  "description": "Three-year undergraduate computing program"
}
```

### E.3.3 Create a subject (admin / teacher / staff)

```http
POST /api/subjects
Authorization: Bearer <token>
Content-Type: application/json

{
  "course_id": 1,
  "name": "Data Structures",
  "code": "DS",
  "description": "Core algorithms and data organization"
}
```

## E.4 Document Ingestion

### E.4.1 Upload a document

```http
POST /api/documents/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

course_id=1
subject_id=1
file=@data-structures-question-bank.pdf
```

```bash
curl -X POST http://127.0.0.1:8000/api/documents/upload \
  -H "Authorization: Bearer $TOKEN" \
  -F "course_id=1" \
  -F "subject_id=1" \
  -F "file=@data-structures-question-bank.pdf"
```

### E.4.2 Scan a local folder

```http
POST /api/documents/scan
Authorization: Bearer <token>
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "directory_path": "C:/Users/Manish/Documents/BCA/DataStructures",
  "recursive": true
}
```

### E.4.3 Fetch documents from the web (agent)

```http
POST /api/fetch-documents
Authorization: Bearer <token>
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "course_name": "Bachelor of Computer Applications",
  "subject_name": "Data Structures",
  "topic_keywords": ["stack", "queue", "tree"],
  "max_results": 3
}
```

### E.4.4 List ingested documents

```http
GET /api/documents
Authorization: Bearer <token>
```

## E.5 Question and Paper Generation

### E.5.1 Generate questions only (no PDF)

```http
POST /api/generate-questions
Authorization: Bearer <token>
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "medium",
  "mcq_count": 5,
  "short_count": 3,
  "long_count": 2
}
```

### E.5.2 Generate a full sample paper (with PDF)

```http
POST /api/generate-paper
Authorization: Bearer <token>
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "hard",
  "title": "Binary Trees Midterm Practice Paper",
  "instructions": "Attempt all sections. Show reasoning where needed.",
  "mcq_count": 10,
  "short_count": 5,
  "long_count": 3
}
```

**Sample response:**

```json
{
  "paper": {
    "id": 7,
    "course_id": 1,
    "subject_id": 1,
    "title": "Binary Trees Midterm Practice Paper",
    "slug": "binary-trees-midterm-practice-paper",
    "output_path": "backend/storage/generated/binary-trees-midterm-practice-paper.pdf",
    "prompt_payload": {
      "topic": "Binary Trees",
      "difficulty": "hard",
      "mcq_count": 10,
      "short_count": 5,
      "long_count": 3
    },
    "output_payload": {
      "title": "Binary Trees Midterm Practice Paper",
      "instructions": "Attempt all sections. Show reasoning where needed.",
      "sections": [
        {"name": "Section A — Multiple Choice", "type": "MCQ", "questions": [/* … */]},
        {"name": "Section B — Short Answer",   "type": "Short", "questions": [/* … */]},
        {"name": "Section C — Long Answer",    "type": "Long",  "questions": [/* … */]}
      ],
      "notes": [
        "Used 6 retrieved chunk(s) as a grounding signal.",
        "LLM is offline — used local templated generator."
      ]
    },
    "created_at": "2026-04-28T13:05:11Z"
  },
  "download_url": "/api/generated-papers/7/download"
}
```

### E.5.3 List all generated papers

```http
GET /api/generated-papers
Authorization: Bearer <token>
```

### E.5.4 Download a generated paper (PDF)

```http
GET /api/generated-papers/7/download
Authorization: Bearer <token>
```

```bash
curl -O -J -H "Authorization: Bearer $TOKEN" \
  http://127.0.0.1:8000/api/generated-papers/7/download
```

The response is `application/pdf` bytes (do **not** call this from a plain `<a href>` — use the `downloadPaper(token, id)` helper described in §7.7).

## E.6 System Endpoints

### E.6.1 Health check (public)

```http
GET /health
```

```json
{ "status": "ok", "environment": "development" }
```

### E.6.2 LLM status (public)

```http
GET /api/system/llm-status
```

Used by the frontend `LLM` panel and the `/loop`-style smoke checks. Sample responses:

| Mode | Response |
| --- | --- |
| Offline | `{"provider":"offline-fallback","model":"gpt-4.1-mini","base_url":"","configured":false}` |
| OpenAI | `{"provider":"openai","model":"gpt-4.1-mini","base_url":"","configured":true}` |
| Ollama | `{"provider":"ollama","model":"qwen2.5:3b","base_url":"http://127.0.0.1:11434/v1","configured":true}` |

## E.7 End-to-End Shell Script

The following Bash script demonstrates a complete login → generate → download flow:

```bash
#!/usr/bin/env bash
set -euo pipefail

API="http://127.0.0.1:8000/api"

# 1. Log in as student
TOKEN=$(curl -s -X POST "$API/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username":"student","password":"Student@123"}' \
  | python -c "import json,sys;print(json.load(sys.stdin)['access_token'])")

# 2. Generate a paper
RESP=$(curl -s -X POST "$API/generate-paper" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "course_id": 1, "subject_id": 1,
    "topic": "Binary Trees", "difficulty": "medium",
    "title": "Demo Practice Paper", "instructions": "Attempt all questions.",
    "mcq_count": 5, "short_count": 3, "long_count": 1
  }')

PAPER_ID=$(echo "$RESP" | python -c "import json,sys;print(json.load(sys.stdin)['paper']['id'])")
echo "Generated paper id=$PAPER_ID"

# 3. Download the PDF
curl -s -O -J -H "Authorization: Bearer $TOKEN" \
  "$API/generated-papers/$PAPER_ID/download"

echo "Saved PDF to current directory."
```

## E.8 Common HTTP Status Codes

| Code | When it appears | Example |
| --- | --- | --- |
| 200 | Successful read or non-creating action | `GET /api/courses`, `POST /api/auth/login` |
| 201 | Resource created | `POST /api/courses`, `POST /api/auth/users` |
| 204 | Successful delete | `DELETE /api/auth/users/{id}` |
| 401 | Missing or invalid auth token | Any protected endpoint without `Authorization` |
| 403 | Authenticated but role not allowed | Student calling `POST /api/courses` |
| 404 | Resource not found | `GET /api/generated-papers/9999/download` |
| 409 | Duplicate name / code | `POST /api/courses` with an existing code |
| 422 | Pydantic validation failure | `POST /api/generate-paper` with `difficulty: "wrong"` |

---


## E.9 API Examples Reference (verbatim)

The following request/response examples are reproduced verbatim from the project's `api-examples.md` document.

#### Create a Course

```http
POST /api/courses
Content-Type: application/json

{
  "name": "Bachelor of Computer Applications",
  "code": "BCA",
  "description": "Three-year undergraduate computing program"
}
```

#### Create a Subject

```http
POST /api/subjects
Content-Type: application/json

{
  "course_id": 1,
  "name": "Data Structures",
  "code": "DS",
  "description": "Core algorithms and data organization"
}
```

#### Upload a Document

```http
POST /api/documents/upload
Content-Type: multipart/form-data

course_id=1
subject_id=1
file=@data-structures-question-bank.pdf
```

#### Scan a Local Folder

```http
POST /api/documents/scan
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "directory_path": "C:/Users/Manish/Documents/BCA/DataStructures",
  "recursive": true
}
```

#### Fetch Documents Automatically

```http
POST /api/fetch-documents
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "course_name": "Bachelor of Computer Applications",
  "subject_name": "Data Structures",
  "topic_keywords": ["stack", "queue", "tree"],
  "max_results": 3
}
```

#### Generate Questions

```http
POST /api/generate-questions
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "medium",
  "mcq_count": 5,
  "short_count": 3,
  "long_count": 2
}
```

#### Generate Paper

```http
POST /api/generate-paper
Content-Type: application/json

{
  "course_id": 1,
  "subject_id": 1,
  "topic": "Binary Trees",
  "difficulty": "hard",
  "title": "Binary Trees Midterm Practice Paper",
  "instructions": "Attempt all sections. Show reasoning where needed.",
  "mcq_count": 10,
  "short_count": 5,
  "long_count": 3
}
```

#### Sample Generate Paper Response

```json
{
  "paper": {
    "id": 7,
    "course_id": 1,
    "subject_id": 1,
    "title": "Binary Trees Midterm Practice Paper",
    "slug": "binary-trees-midterm-practice-paper",
    "output_path": "backend/storage/generated/binary-trees-midterm-practice-paper.pdf",
    "prompt_payload": {
      "topic": "Binary Trees",
      "difficulty": "hard"
    },
    "output_payload": {
      "title": "Binary Trees Midterm Practice Paper",
      "instructions": "Attempt all sections. Show reasoning where needed.",
      "sections": []
    },
    "created_at": "2026-03-28T11:00:00Z"
  },
  "download_url": "/api/generated-papers/7/download"
}
```


# Appendix D — Glossary of Abbreviations

| Abbreviation | Expansion |
| --- | --- |
| AKTU | Dr. A.P.J. Abdul Kalam Technical University |
| API | Application Programming Interface |
| ASGI | Asynchronous Server Gateway Interface |
| AWS | Amazon Web Services |
| CORS | Cross-Origin Resource Sharing |
| CRUD | Create, Read, Update, Delete |
| CSS | Cascading Style Sheets |
| DBMS | Database Management System |
| DFD | Data Flow Diagram |
| DOM | Document Object Model |
| ER | Entity-Relationship |
| FAISS | Facebook AI Similarity Search |
| GPU | Graphics Processing Unit |
| HMAC | Hash-based Message Authentication Code |
| HTML | HyperText Markup Language |
| HTTP | Hypertext Transfer Protocol |
| HTTPS | HTTP over TLS |
| IDE | Integrated Development Environment |
| JSON | JavaScript Object Notation |
| JWT | JSON Web Token |
| KIT | Kanpur Institute of Technology |
| LLM | Large Language Model |
| LMS | Learning Management System |
| LTI | Learning Tools Interoperability |
| MCA | Master of Computer Applications |
| MCQ | Multiple-Choice Question |
| NIST | National Institute of Standards and Technology |
| OCR | Optical Character Recognition |
| ORM | Object-Relational Mapping |
| PBKDF2 | Password-Based Key Derivation Function 2 |
| PDF | Portable Document Format |
| PPT | PowerPoint (presentation) |
| RAG | Retrieval-Augmented Generation |
| RBAC | Role-Based Access Control |
| REST | Representational State Transfer |
| RFC | Request for Comments (IETF document) |
| SDLC | Software Development Life Cycle |
| SHA | Secure Hash Algorithm |
| SPA | Single-Page Application |
| SQL | Structured Query Language |
| TLS | Transport Layer Security |
| TS | TypeScript |
| UI | User Interface |
| URL | Uniform Resource Locator |
| UX | User Experience |
| XSS | Cross-Site Scripting |

---

> **End of Project Report.**

> Prepared by **[Your Name]** · Roll No: **[Your Roll Number]**
>
> MCA · KIT — AKTU · 2025 – 2026

> Repository: https://github.com/sandhyavermareeta0303-arch/examforge-ai
