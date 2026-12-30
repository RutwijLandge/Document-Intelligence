
from app.ingestion.table_extractor import extract_pdf_tables

pdf_path = "data/uploads/sample.pdf"

tables = extract_pdf_tables(pdf_path)

print("Total tables found:", len(tables))

for table in tables:
    print("\nPage:", table["page_number"])
    print("Table:", table["table_index"])

    for row in table["data"]:
        print(row)
