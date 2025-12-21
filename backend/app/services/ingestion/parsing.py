from dataclasses import dataclass
import pdfplumber

@dataclass
class ParsedPaper:
    full_text: str


def parse_pdf(file_path: str) -> ParsedPaper:
    pages = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)

    return ParsedPaper(full_text="\n\n".join(pages))  # create 2 newlines between each page