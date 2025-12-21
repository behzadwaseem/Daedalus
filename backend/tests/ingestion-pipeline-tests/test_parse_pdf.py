from app.services.ingestion.parsing import parse_pdf

if __name__ == "__main__":
    path = "backend/data/sample-paper.pdf"
    parsed = parse_pdf(path)

    print("=== Extracted text ===")
    print(parsed.full_text[:1000])  # print first 1k chars