# ExamForge AI Architecture

## System Overview

ExamForge AI is organized into four backend service domains plus a lightweight Next.js frontend:

- `ingestion`: scans, parses, OCRs, chunks, and indexes documents.
- `retrieval`: generates embeddings, stores them in FAISS, and retrieves grounded context.
- `generation`: builds prompts, calls the LLM, and renders PDFs.
- `agent`: fetches missing academic resources from the web and sends them back through ingestion.

## Request Flow

1. Users register courses and subjects.
2. Documents arrive through upload or web fetch.
3. The ingestion pipeline extracts text from PDF, DOCX, or TXT.
4. Extracted text is chunked and embedded.
5. FAISS stores vectors while PostgreSQL stores document and chunk metadata.
6. Generation endpoints retrieve top-ranked chunks for a topic.
7. The LLM generates questions and exam-paper JSON strictly from retrieved context.
8. The PDF renderer produces a downloadable exam paper.

## Storage Strategy

- PostgreSQL stores transactional entities and chunk metadata.
- FAISS stores dense vectors locally for fast retrieval.
- Local filesystem stores raw documents, processed text, and generated PDFs.
- S3 is left optional through environment variables for future offloading.

## Production Notes

- Prompting enforces grounded generation and asks the model to refuse unsupported claims.
- Local fallback behavior is included for environments without an OpenAI key, which keeps development flows working.
- OpenAI-compatible local endpoints such as Ollama can be used for both chat generation and embeddings through `OPENAI_BASE_URL`.
- The fetch agent is intentionally isolated so it can be replaced with Playwright-based crawling or task queues later.
- Folder boundaries align with service ownership to simplify future extraction into workers or microservices.
