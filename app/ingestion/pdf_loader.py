
from pathlib import Path
import uuid

import fitz  # PyMuPDF


def extract_pdf_text(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.

    Returns:
        A list containing extracted text and metadata
        for each page.
    """

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    document_id = str(uuid.uuid4())
    extracted_pages = []

    try:
        with fitz.open(pdf_path) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text("text").strip()

                extracted_pages.append({
                    "document_id": document_id,
                    "filename": pdf_path.name,
                    "page_number": page_number,
                    "text": text,
                    "metadata": {
                        "source": pdf_path.name,
                        "page": page_number
                    }
                })

    except Exception as error:
        raise RuntimeError(
            f"Failed to process PDF: {error}"
        ) from error

    return extracted_pages
