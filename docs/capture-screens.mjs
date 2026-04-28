// Playwright capture script for the UI guide.
// Run with: node docs/capture-screens.mjs
// Pre-req: backend on :8000 and frontend on :3000.

import { chromium } from "playwright";
import path from "node:path";
import fs from "node:fs/promises";

const FRONTEND = "http://127.0.0.1:3000";
const API = "http://127.0.0.1:8000/api";
const OUT = path.resolve("docs/screenshots");

const ROLES = [
  { role: "admin",   username: "admin",   password: "ExamForge@123" },
  { role: "teacher", username: "teacher", password: "Teacher@123" },
  { role: "student", username: "student", password: "Student@123" },
  { role: "staff",   username: "staff",   password: "Staff@123" },
];

const VIEWPORT = { width: 1440, height: 900 };

await fs.mkdir(OUT, { recursive: true });

async function login(page, { username, password }) {
  // Use the API to get a token, then seed localStorage so the app boots authenticated.
  const response = await page.request.post(`${API}/auth/login`, { data: { username, password } });
  if (!response.ok()) throw new Error(`Login failed: ${response.status()}`);
  const data = await response.json();
  const session = JSON.stringify({ token: data.access_token, user: data.user });
  await page.addInitScript((s) => {
    window.localStorage.setItem("examforge-session", s);
  }, session);
}

async function clearLogin(page) {
  await page.addInitScript(() => {
    window.localStorage.removeItem("examforge-session");
    window.localStorage.removeItem("examforge-admin-token");
  });
}

async function snap(page, name) {
  const target = path.join(OUT, `${name}.png`);
  await page.waitForLoadState("networkidle").catch(() => {});
  await page.waitForTimeout(800);
  await page.screenshot({ path: target, fullPage: true });
  console.log("  saved", path.relative(process.cwd(), target));
}

async function captureRole(browser, who) {
  console.log(`\n=== capturing ${who.role} ===`);
  const ctx = await browser.newContext({ viewport: VIEWPORT });
  const page = await ctx.newPage();
  await login(page, who);

  const targets = {
    admin: [
      ["admin-dashboard", "/admin"],
      ["admin-users", "/admin/users"],
      ["admin-courses", "/courses"],
      ["admin-documents", "/documents"],
      ["admin-papers", "/papers"],
      ["admin-generate", "/generate"],
    ],
    teacher: [
      ["teacher-workspace", "/teacher"],
      ["teacher-courses", "/courses"],
      ["teacher-documents", "/documents"],
      ["teacher-papers", "/papers"],
      ["teacher-generate", "/generate"],
    ],
    student: [
      ["student-workspace", "/student"],
      ["student-courses", "/courses"],
      ["student-papers", "/papers"],
      ["student-generate", "/generate"],
    ],
    staff: [
      ["staff-workspace", "/staff"],
      ["staff-courses", "/courses"],
      ["staff-documents", "/documents"],
    ],
  };

  for (const [name, route] of targets[who.role]) {
    console.log("  visit", route);
    await page.goto(`${FRONTEND}${route}`, { waitUntil: "networkidle" });
    await snap(page, name);
  }
  await ctx.close();
}

async function captureAccessDenied(browser) {
  console.log("\n=== capturing access denied ===");
  const ctx = await browser.newContext({ viewport: VIEWPORT });
  const page = await ctx.newPage();
  // Login as a student, then visit /admin which requires admin role
  await login(page, ROLES.find((r) => r.role === "student"));
  await page.goto(`${FRONTEND}/admin`, { waitUntil: "networkidle" });
  await snap(page, "access-denied");
  await ctx.close();
}

async function captureAnonymous(browser) {
  console.log("\n=== capturing anonymous screens ===");
  const ctx = await browser.newContext({ viewport: VIEWPORT });
  const page = await ctx.newPage();
  await clearLogin(page);

  const screens = [
    ["home-public", "/"],
    ["login", "/login"],
    ["login-with-logged-out-banner", "/login?loggedOut=1"],
  ];
  for (const [name, route] of screens) {
    console.log("  visit", route);
    await page.goto(`${FRONTEND}${route}`, { waitUntil: "networkidle" });
    await snap(page, name);
  }
  await ctx.close();
}

const browser = await chromium.launch();
try {
  await captureAnonymous(browser);
  for (const role of ROLES) {
    await captureRole(browser, role);
  }
  await captureAccessDenied(browser);
  console.log("\nDone. Screenshots saved to", OUT);
} finally {
  await browser.close();
}
