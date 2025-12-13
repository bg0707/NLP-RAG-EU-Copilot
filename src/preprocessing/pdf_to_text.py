import pdfplumber
from pathlib import Path
import re


def extract_text_from_pdf(pdf_path: str) -> str:
    text_parts = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)

    text = "\n".join(text_parts)

    # Join hyphenated words broken across lines
    text = re.sub(r"-\n", "", text)

    # Join sentences broken by line breaks inside paragraphs
    text = re.sub(r"\n(?=[a-z])", " ", text)

    # Normalize whitespace
    text = re.sub(r"\n{2,}", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()


def save_text(text: str, output_path: str):
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    pdf_path = "data/raw/gdpr_raw.pdf"
    out_path = "data/interim/gdpr.txt"

    text = extract_text_from_pdf(pdf_path)
    save_text(text, out_path)

    print(f"GDPR text extracted to {out_path}")
