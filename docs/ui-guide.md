# ExamForge AI — UI Guide

A screen-by-screen reference for every page in the ExamForge AI frontend, with
the action behind every button, link, and form field.

The screenshots in this guide were captured automatically by
[capture-screens.mjs](capture-screens.mjs) running headless Chromium against the
live frontend at `http://127.0.0.1:3000` and the live backend at
`http://127.0.0.1:8000`. All four demo accounts were used so the screens reflect
what each role actually sees.

---

## Table of contents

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

## Anonymous (signed-out) screens

### Public landing — `/`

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

### Login — `/login`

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

### Logged-out banner — `/login?loggedOut=1`

![Login with logged-out banner](screenshots/login-with-logged-out-banner.png)

Same screen as above but with a green confirmation banner — `/logout` redirects
here so the user gets a clear "you're out" signal.

---

## Cross-role components

### Navigation bar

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

### Access denied panel

![Access denied](screenshots/access-denied.png)

Shown when an authenticated user visits a route their role can't enter (for
example: a student opening `/admin`, or staff opening `/generate`).

| Element | Action |
|---|---|
| **Back to dashboard** button | Navigates to `/dashboard` (which then routes to the role's home). |
| **Sign out** button | Navigates to `/logout`. |

---

## Admin screens

### Admin dashboard — `/admin`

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

### User management — `/admin/users`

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

### Courses (admin view) — `/courses`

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

### Documents (admin view) — `/documents`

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

### Papers (admin view) — `/papers`

![Papers (admin)](screenshots/admin-papers.png)

Listing of every paper that has ever been generated. Visible to every
authenticated user (data comes from `GET /api/generated-papers`).

| Element | Action |
|---|---|
| **Generate a new paper** button | Goes to `/generate`. |
| Per-row **Download PDF** button | Calls `downloadPaper(token, id, "${slug}.pdf")` — the helper does `fetch` with `Authorization: Bearer …`, turns the response into a `Blob`, creates an object URL, and triggers a real download. The downloaded filename is the paper's slug. |

---

### Generate paper (admin view) — `/generate`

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

## Teacher screens

### Teacher workspace — `/teacher`

![Teacher workspace](screenshots/teacher-workspace.png)

The teacher's home page, surfacing recent activity and shortcut buttons.

| Element | Action |
|---|---|
| **Generate paper** button | Goes to `/generate`. |
| **Manage documents** button | Goes to `/documents`. |
| **Manage courses** button | Goes to `/courses`. |
| At-a-glance tiles | Four counters: Courses, Subjects, Documents, Papers — fetched from the listing endpoints. |
| Recent papers / Recent documents tables | First 5 rows from `GET /api/generated-papers` and `GET /api/documents`. |

### Teacher: courses — `/courses`

![Teacher courses](screenshots/teacher-courses.png)

Same page as admin but no admin-only banners. Teachers can create courses and
subjects (same buttons as the admin view above).

### Teacher: documents — `/documents`

![Teacher documents](screenshots/teacher-documents.png)

Same upload + scan workflow as admin.

### Teacher: papers — `/papers`

![Teacher papers](screenshots/teacher-papers.png)

Listing + download buttons. Same auth-aware download helper.

### Teacher: generate — `/generate`

![Teacher generate](screenshots/teacher-generate.png)

Identical generation form as the admin view.

---

## Student screens

### Student workspace — `/student`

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

### Student: courses — `/courses`

![Student courses](screenshots/student-courses.png)

Read-only catalog browse. Students see no creation forms.

### Student: papers — `/papers`

![Student papers](screenshots/student-papers.png)

Listing of all generated papers with download buttons.

### Student: generate — `/generate`

![Student generate](screenshots/student-generate.png)

Generation form. Students can hit `POST /api/generate-paper`. Backend permits
admin / teacher / student; staff gets 403.

---

## Staff screens

### Staff workspace — `/staff`

![Staff workspace](screenshots/staff-workspace.png)

Document-ops focused home page.

| Element | Action |
|---|---|
| **Manage documents** button | Goes to `/documents`. |
| **Browse catalog** button | Goes to `/courses`. |
| Document status tiles | Total / Indexed / Pending counts. |
| **What you can do** list | Documents staff cannot generate papers — that's reserved for teachers / students. |
| Recent documents table | Most recent ingestions. |

### Staff: courses — `/courses`

![Staff courses](screenshots/staff-courses.png)

Staff cannot create courses, but they can add subjects. The "Create course"
form is hidden; the "Add subject" form is shown.

### Staff: documents — `/documents`

![Staff documents](screenshots/staff-documents.png)

Identical upload + scan workflow to the admin/teacher view. Staff is the role
most likely to live on this page.

---

## Demo credentials

Seeded by `python backend/scripts/seed.py`. Click the matching card on the
[/login page](#login--login) to autofill, then **Sign in**.

| Role    | Username  | Password         | Lands on   |
|---------|-----------|------------------|------------|
| admin   | `admin`   | `ExamForge@123`  | `/admin`   |
| teacher | `teacher` | `Teacher@123`    | `/teacher` |
| student | `student` | `Student@123`    | `/student` |
| staff   | `staff`   | `Staff@123`      | `/staff`   |

---

## Re-capturing the screenshots

The screenshots above are not committed by hand — they're produced by
[capture-screens.mjs](capture-screens.mjs).

```bash
# 1. start backend (port 8000) and frontend (port 3000)
# 2. install playwright once
cd frontend && npm install --no-save playwright && npx playwright install chromium
# 3. run capture
node ../docs/capture-screens.mjs
```

The script logs in as each demo user via the API, seeds the resulting JWT into
`localStorage`, then walks every route taking full-page screenshots to
`docs/screenshots/`.
