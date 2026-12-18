
from pypdf import PdfReader
from pathlib import Path


def extract_pdf_text(file_path: str) -> str:
    """Extract text from a PDF document."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(path)

    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")

    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text() or ""

        if page_text.strip():
            extracted_text.append(page_text)

    return "\n".join(extracted_text)
