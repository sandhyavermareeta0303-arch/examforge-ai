const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000/api";

export type Role = "admin" | "teacher" | "student" | "staff";

export type Course = {
  id: number;
  name: string;
  code: string;
  subjects: Array<{ id: number; name: string; code: string }>;
};

export type LLMStatus = {
  provider: string;
  model: string;
  embedding_model: string;
  base_url: string | null;
  configured: boolean;
};

export type AuthUser = {
  id: number;
  username: string;
  email: string;
  full_name: string;
  role: Role;
  is_active: boolean;
  created_at: string;
};

export type LoginResponse = {
  access_token: string;
  token_type: string;
  user: AuthUser;
};

export type AdminLoginResponse = {
  access_token: string;
  token_type: string;
  username: string;
  full_name: string;
};

export type AdminOverview = {
  admin: {
    id: number;
    username: string;
    full_name: string;
    is_active: boolean;
    created_at: string;
  };
  totals: Record<string, number>;
  llm: Record<string, string>;
};

function authHeaders(token?: string | null): Record<string, string> {
  return token ? { Authorization: `Bearer ${token}` } : {};
}

async function handle<T>(response: Response, fallbackError: string): Promise<T> {
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || fallbackError);
  }
  return response.json() as Promise<T>;
}

export async function login(payload: { username: string; password: string }): Promise<LoginResponse> {
  const response = await fetch(`${API_BASE}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handle<LoginResponse>(response, "Login failed");
}

export async function getMe(token: string): Promise<AuthUser> {
  const response = await fetch(`${API_BASE}/auth/me`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<AuthUser>(response, "Failed to load profile");
}

export async function listAuthUsers(token: string): Promise<AuthUser[]> {
  const response = await fetch(`${API_BASE}/auth/users`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<AuthUser[]>(response, "Failed to load users");
}

export async function createAuthUser(
  token: string,
  payload: { username: string; email: string; password: string; full_name: string; role: Role }
): Promise<AuthUser> {
  const response = await fetch(`${API_BASE}/auth/users`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify(payload),
  });
  return handle<AuthUser>(response, "Failed to create user");
}

export async function updateAuthUser(
  token: string,
  userId: number,
  payload: Partial<{ full_name: string; email: string; role: Role; is_active: boolean; password: string }>
): Promise<AuthUser> {
  const response = await fetch(`${API_BASE}/auth/users/${userId}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify(payload),
  });
  return handle<AuthUser>(response, "Failed to update user");
}

export async function deleteAuthUser(token: string, userId: number): Promise<void> {
  const response = await fetch(`${API_BASE}/auth/users/${userId}`, {
    method: "DELETE",
    headers: authHeaders(token),
  });
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || "Failed to delete user");
  }
}

export async function getCourses(): Promise<Course[]> {
  const response = await fetch(`${API_BASE}/courses`, { cache: "no-store" });
  return handle<Course[]>(response, "Failed to load courses");
}

export async function createCourse(
  token: string,
  payload: { name: string; code: string; description?: string }
): Promise<Course> {
  const response = await fetch(`${API_BASE}/courses`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify(payload),
  });
  return handle<Course>(response, "Failed to create course");
}

export async function createSubject(
  token: string,
  payload: { course_id: number; name: string; code: string; description?: string }
): Promise<{ id: number; name: string; code: string }> {
  const response = await fetch(`${API_BASE}/subjects`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify(payload),
  });
  return handle<{ id: number; name: string; code: string }>(response, "Failed to create subject");
}

export type DocumentRow = {
  id: number;
  course_id: number;
  subject_id: number;
  title: string;
  source_type: string;
  source_url: string | null;
  status: string;
  processed_text_path: string | null;
  created_at: string;
};

export async function listDocuments(token: string): Promise<DocumentRow[]> {
  const response = await fetch(`${API_BASE}/documents`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<DocumentRow[]>(response, "Failed to list documents");
}

export type GeneratedPaperRow = {
  id: number;
  course_id: number;
  subject_id: number;
  title: string;
  slug: string;
  output_path: string;
  created_at: string;
};

export async function listGeneratedPapers(token: string): Promise<GeneratedPaperRow[]> {
  const response = await fetch(`${API_BASE}/generated-papers`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<GeneratedPaperRow[]>(response, "Failed to list papers");
}

export function paperDownloadUrl(paperId: number): string {
  return `${API_BASE}/generated-papers/${paperId}/download`;
}

export async function downloadPaper(token: string, paperId: number, filename?: string): Promise<void> {
  const response = await fetch(paperDownloadUrl(paperId), {
    headers: authHeaders(token),
  });
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || "Failed to download paper");
  }
  const blob = await response.blob();
  const objectUrl = window.URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = objectUrl;
  link.download = filename || `paper-${paperId}.pdf`;
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.URL.revokeObjectURL(objectUrl);
}

export async function getLLMStatus(): Promise<LLMStatus> {
  const response = await fetch(`${API_BASE}/system/llm-status`, { cache: "no-store" });
  return handle<LLMStatus>(response, "Failed to load LLM status");
}

export async function generatePaper(token: string, payload: Record<string, unknown>) {
  const response = await fetch(`${API_BASE}/generate-paper`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify(payload),
  });
  return handle<{ download_url?: string; paper?: { title?: string; output_path?: string } }>(
    response,
    "Failed to generate paper"
  );
}

export async function uploadDocument(token: string, payload: { courseId: number; subjectId: number; file: File }) {
  const formData = new FormData();
  formData.append("course_id", String(payload.courseId));
  formData.append("subject_id", String(payload.subjectId));
  formData.append("file", payload.file);

  const response = await fetch(`${API_BASE}/documents/upload`, {
    method: "POST",
    headers: authHeaders(token),
    body: formData,
  });
  return handle<{ id: number; title: string }>(response, "Failed to upload document");
}

export async function scanDocuments(
  token: string,
  payload: { courseId: number; subjectId: number; directoryPath: string }
) {
  const response = await fetch(`${API_BASE}/documents/scan`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...authHeaders(token) },
    body: JSON.stringify({
      course_id: payload.courseId,
      subject_id: payload.subjectId,
      directory_path: payload.directoryPath,
      recursive: true,
    }),
  });
  return handle<{ indexed: number }>(response, "Failed to scan documents");
}

export async function adminLogin(payload: { username: string; password: string }): Promise<AdminLoginResponse> {
  const response = await fetch(`${API_BASE}/admin/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handle<AdminLoginResponse>(response, "Failed to log in as admin");
}

export async function getAdminOverview(token: string): Promise<AdminOverview> {
  const response = await fetch(`${API_BASE}/admin/overview`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<AdminOverview>(response, "Failed to load admin overview");
}

export async function getAdminCourses(token: string): Promise<Course[]> {
  const response = await fetch(`${API_BASE}/admin/courses`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<Course[]>(response, "Failed to load admin courses");
}

export async function getAdminDocuments(token: string) {
  const response = await fetch(`${API_BASE}/admin/documents`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<Array<{ id: number; title: string; source_type: string; status: string; processed_text_path: string | null }>>(
    response,
    "Failed to load admin documents"
  );
}

export async function getAdminGeneratedPapers(token: string) {
  const response = await fetch(`${API_BASE}/admin/generated-papers`, {
    headers: authHeaders(token),
    cache: "no-store",
  });
  return handle<Array<{ id: number; title: string; slug: string; output_path: string }>>(
    response,
    "Failed to load admin papers"
  );
}
