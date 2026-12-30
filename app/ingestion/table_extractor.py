
from pathlib import Path
import pdfplumber


def extract_pdf_tables(file_path: str) -> list[dict]:
    """
    Extract tables from every page of a PDF.

    Returns table data with page-level metadata.
    """

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    extracted_tables = []

    try:
        with pdfplumber.open(pdf_path) as pdf:

            for page_number, page in enumerate(
                pdf.pages, start=1
            ):
                tables = page.extract_tables()

                for table_index, table in enumerate(tables, start=1):

                    if not table:
                        continue

                    extracted_tables.append({
                        "filename": pdf_path.name,
                        "page_number": page_number,
                        "table_index": table_index,
                        "data": table,
                        "metadata": {
                            "source": pdf_path.name,
                            "page": page_number,
                            "type": "table"
                        }
                    })

    except Exception as error:
        raise RuntimeError(
            f"Failed to extract PDF tables: {error}"
        ) from error

    return extracted_tables
