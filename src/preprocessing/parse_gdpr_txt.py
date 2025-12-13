import re
import json
from pathlib import Path

def clean_text(text: str) -> str:
    """Normalize whitespace while preserving legal content."""
    return re.sub(r"\s+", " ", text).strip()


def trim_to_articles_only(text: str) -> str:
    """
    Remove preamble and recitals.
    Keep text starting from Article 1.
    """
    match = re.search(r"\bArticle\s+1\b", text)
    if not match:
        raise ValueError("Article 1 not found — invalid GDPR text")
    return text[match.start():]


def split_into_paragraphs(article_text: str):
    """
    Split GDPR article text by authoritative paragraph numbers.
    Supports:
      - 1. 2. 3.
      - (1) (2)
    Preserves original numbering exactly.
    """
    pattern = r"(?:^|\n|\s)(\(?\d+[a-z]?\)?\.)\s"
    matches = list(re.finditer(pattern, article_text))

    if not matches:
        return [(None, article_text.strip())]

    paragraphs = []
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(article_text)

        para_num = m.group(1).strip("(). ")
        para_text = article_text[start:end].strip()

        if len(para_text) > 40:
            paragraphs.append((para_num, para_text))

    return paragraphs



def parse_gdpr_text(txt_path: str):
    """
    Parse GDPR plain text into article + paragraph chunks.
    """
    raw_text = Path(txt_path).read_text(encoding="utf-8")
    text = trim_to_articles_only(raw_text)

    # Match Article X until next Article
    article_pattern = re.compile(
        r"\bArticle\s+(\d+[a-z]?)\b(.*?)(?=\nArticle\s+\d+|\Z)",
        re.S | re.I
    )

    chunks = []

    for match in article_pattern.finditer(text):
        article_num = match.group(1)
        article_body = match.group(2)

        paragraphs = split_into_paragraphs(article_body)

        for para_num, para_text in paragraphs:
            article_ref = f"Article {article_num}"
            if para_num:
                article_ref += f"({para_num})"

            chunks.append({
                "chunk_id": f"GDPR_{article_ref.replace(' ', '_')}",
                "document_type": "Regulation",
                "document_title": "General Data Protection Regulation (EU) 2016/679",
                "year": 2016,
                "domain": "Data Protection",
                "article_number": article_num,
                "article_ref": article_ref,
                "parent_article": f"Article {article_num} GDPR",
                "article_title": "",
                "text": clean_text(para_text),
                "full_reference": f"GDPR – {article_ref}"
            })

    print(f"Parsed {len(chunks)} GDPR chunks")
    return chunks


if __name__ == "__main__":

    input_txt = "data/interim/gdpr.txt"
    output_jsonl = "data/processed/gdpr_chunks.jsonl"

    chunks = parse_gdpr_text(input_txt)

    Path(output_jsonl).parent.mkdir(parents=True, exist_ok=True)

    with open(output_jsonl, "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"GDPR chunks saved to {output_jsonl}")
