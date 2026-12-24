# Enterprise RAG Agent — Phase 1

Backend-only FastAPI starter project. This phase implements document upload and text extraction for PDF, TXT, and Markdown files.

## Stack

- Python 3.11+
- FastAPI
- Uvicorn
- PyMuPDF

Later phases will add Ollama embeddings, ChromaDB, retrieval, citations, LangGraph, conversation memory, PostgreSQL, and authentication.

## 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Start the API

Run from the project root:

```bash
uvicorn app.main:app --reload
```

## 4. Open Swagger UI

Visit http://127.0.0.1:8000/docs

Expand `POST /documents/upload`, click **Try it out**, select a PDF/TXT/MD file, and click **Execute**.

You can also test with curl:

```bash
curl -X POST http://127.0.0.1:8000/documents/upload \
  -F "file=@/absolute/path/to/your/document.pdf"
```

## Current endpoint

- `POST /documents/upload`

The endpoint validates the extension and size, performs a basic PDF signature check, extracts text, saves the original file under a generated UUID filename, and returns extracted page text plus basic metadata.

## Important limitations

- This is a local learning prototype, not production-ready.
- The PDF signature check is only a basic validation, not malware scanning or a complete file-safety check.
- Scanned/image-only PDFs need OCR; this version extracts embedded text only.
- Uploaded files are stored locally in `uploads/`.
- Authentication and per-user document isolation are not implemented yet. Do not expose this API publicly with sensitive documents.
- Extracted page text is returned in the response for development/testing; a production API should generally return metadata and process ingestion asynchronously.

## Project roadmap

1. Upload and extract documents — included.
2. Chunk text, generate Ollama embeddings, and persist vectors in ChromaDB.
3. Retrieve relevant chunks and generate answers.
4. Validate and return citations.
5. Build a LangGraph agent with authorized tools.
6. Persist conversation memory.
7. Add JWT authentication and multi-user isolation.
8. Add tests, Docker, observability, and production hardening.
