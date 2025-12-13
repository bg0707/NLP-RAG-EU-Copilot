import re
import json
from pathlib import Path


OJ_HEADER_RE = re.compile(
    r"\d{1,2}\.\d{1,2}\.\d{4}\s+EN\s+Official Journal of the European Union\s+C\s+\d+/\d+"
)

FOOTNOTE_RE = re.compile(r"\(\s*\d+\s*\)")

TITLE_RE = re.compile(r"TITLE\s+[IVXLC]+\b.*", re.IGNORECASE)


def clean_text(text: str) -> str:
    # Remove Official Journal headers
    text = OJ_HEADER_RE.sub("", text)

    # Remove footnote markers like (1), ( 1 )
    text = FOOTNOTE_RE.sub("", text)

    # Remove TITLE headings
    text = TITLE_RE.sub("", text)

    # Normalise whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()

def parse_teu_text(
    text_path: str,
    document_code="TEU",
    document_type="Treaty",
    document_title="Treaty on European Union",
    year=2012,
    domain="EU Constitutional Law"
):
    text_path = Path(text_path)
    print(f"Parsing TEU from {text_path}")

    raw_text = text_path.read_text(encoding="utf-8")

    # Strong article boundary: newline + Article NUMBER at line start
    article_splits = re.split(
        r"\n(?=Article\s+\d+\b)",
        raw_text
    )

    chunks = []

    for block in article_splits:
        block = block.strip()
        if not block.startswith("Article"):
            continue

        # Extract article number
        m = re.match(r"Article\s+(\d+)\b", block)
        if not m:
            continue

        article_num = m.group(1)

        # Remove article header
        body = block[m.end():].strip()

        body = clean_text(body)

        # Safety check
        if len(body) < 80:
            continue

        chunks.append({
            "chunk_id": f"{document_code}_Article_{article_num}",
            "document_type": document_type,
            "document_title": document_title,
            "year": year,
            "domain": domain,
            "article_number": article_num,
            "article_ref": f"Article {article_num}",
            "parent_article": f"Article {article_num} {document_code}",
            "article_title": "",
            "text": body,
            "full_reference": f"{document_title} – Article {article_num}"
        })

    print(f"Parsed {len(chunks)} clean TEU articles")
    return chunks

def save_chunks_jsonl(chunks, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Saved to {output_path}")

if __name__ == "__main__":
    chunks = parse_teu_text("data/interim/teu.txt")
    save_chunks_jsonl(chunks, "data/processed/teu_chunks.jsonl")
