import json
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

def load_chunks(path="data/chunks.jsonl"):
    texts = []
    metadatas = []
    ids = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)

            ids.append(obj["chunk_id"])   
            texts.append(obj["text"])       

            # All other fields = metadata
            metadata = {k: obj[k] for k in obj if k not in ("text",)}
            metadatas.append(metadata)

    return texts, metadatas, ids


def embed_chunks(
    model_name="sentence-transformers/all-mpnet-base-v2",
    chunk_path="data/processed/chunks.jsonl"
):
    print("Loading embedding model:", model_name)
    model = SentenceTransformer(model_name)

    print("Loading chunks...")
    texts, metadatas, ids = load_chunks(chunk_path)

    print(f"Encoding {len(texts)} chunks into embeddings...")
    embeddings = model.encode(texts, show_progress_bar=True)

    return texts, embeddings, metadatas, ids
