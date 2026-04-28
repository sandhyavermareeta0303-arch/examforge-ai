# Local LLM Setup

This project supports a minimal fully local setup through an OpenAI-compatible endpoint such as Ollama.

## Recommended Minimum Stack

- Runtime: Ollama
- Chat model: `qwen2.5:3b`
- Embedding model: `nomic-embed-text`
- Database: SQLite

## Install Ollama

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

## Environment Configuration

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

## Run Backend

From `backend/`:

```powershell
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Verify Local LLM Wiring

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

## Suggested Test Flow

1. Create a course and subject
2. Scan a folder with `.txt`, `.docx`, or `.pdf` source files
3. Call `POST /api/generate-questions`
4. Call `POST /api/generate-paper`
5. Download the generated PDF

## Notes

- If Ollama is not configured, the backend falls back to an offline generator stub for development.
- For very low-memory machines, you can try `qwen2.5:1.5b` as the generation model.
- For better answer quality on stronger hardware, use `qwen2.5:7b`.
