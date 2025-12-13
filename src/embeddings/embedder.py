import json
import uuid
from sentence_transformers import SentenceTransformer


_MODEL_NAME = "sentence-transformers/all-mpnet-base-v2"
_model = None

def get_embedding_model():
    """
    Returns a singleton SentenceTransformer model
    for runtime query embedding.
    """
    global _model
    if _model is None:
        _model = SentenceTransformer(_MODEL_NAME)
    return _model


def load_chunks(path="data/processed/chunks.jsonl"):
    texts = []
    metadatas = []
    ids = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)

            # FORCE UNIQUE IDS
            unique_id = f'{obj["chunk_id"]}_{uuid.uuid4().hex}'

            ids.append(unique_id)
            texts.append(obj["text"])

            metadata = {k: obj[k] for k in obj if k != "text"}
            metadatas.append(metadata)

    return texts, metadatas, ids


def embed_chunks(
    model_name=_MODEL_NAME,
    chunk_path="data/processed/all_chunks.jsonl"
):
    print("Loading embedding model:", model_name)
    model = SentenceTransformer(model_name)

    print("Loading chunks...")
    texts, metadatas, ids = load_chunks(chunk_path)

    print(f"Encoding {len(texts)} chunks...")
    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return texts, embeddings.tolist(), metadatas, ids
