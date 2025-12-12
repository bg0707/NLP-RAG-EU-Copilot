import json

input_file = "data/processed/chunks.json"
output_file = "data/processed/chunks.jsonl"

with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)  

with open(output_file, "w", encoding="utf-8") as out:
    for obj in data:
        out.write(json.dumps(obj, ensure_ascii=False) + "\n")

print(f"Converted {len(data)} chunks to JSONL:", output_file)
