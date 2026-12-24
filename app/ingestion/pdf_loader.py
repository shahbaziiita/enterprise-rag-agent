import fitz


def extract_pdf_text(file_bytes: bytes) -> list[dict]:
    """Extract non-empty page text while preserving original page numbers."""
    pages = []

    with fitz.open(stream=file_bytes, filetype="pdf") as pdf:
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append({
                    "page_number": page_number,
                    "text": text,
                })

    return pages
