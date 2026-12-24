from app.ingestion.pdf_loader import extract_pdf_text


def extract_document(file_bytes: bytes, extension: str) -> list[dict]:
    """Extract text from supported formats into page-like records."""
    extension = extension.lower()

    if extension == ".pdf":
        return extract_pdf_text(file_bytes)

    if extension in {".txt", ".md"}:
        text = file_bytes.decode("utf-8-sig").strip()
        if not text:
            raise ValueError("The document contains no text.")

        return [{"page_number": 1, "text": text}]

    raise ValueError(f"Unsupported file type: {extension}")
