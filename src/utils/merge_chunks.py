from pathlib import Path

INPUT_DIR = Path("data/processed")
OUTPUT_FILE = INPUT_DIR / "all_chunks.jsonl"

def merge_jsonl_files():
    jsonl_files = [
        f for f in INPUT_DIR.glob("*.jsonl")
        if f.name != "all_chunks.jsonl"
    ]

    print(f"Merging {len(jsonl_files)} files...")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
        for file in jsonl_files:
            print(f"  → {file.name}")
            with open(file, "r", encoding="utf-8") as f:
                for line in f:
                    out.write(line)

    print(f"✅ Merged into {OUTPUT_FILE}")

if __name__ == "__main__":
    merge_jsonl_files()
