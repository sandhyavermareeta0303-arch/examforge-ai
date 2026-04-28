import "./globals.css";
import type { Metadata } from "next";

import { AuthProvider } from "../lib/auth-context";
import { NavBar } from "../components/nav-bar";

export const metadata: Metadata = {
  title: "ExamForge AI",
  description: "AI-powered generation of sample papers, quizzes, and question banks.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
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
