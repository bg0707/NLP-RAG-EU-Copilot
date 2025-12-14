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


def load_chunks(path):
    texts = []
    metadatas = []
    ids = []

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f) 

    if not isinstance(data, list):
        raise ValueError("Expected a JSON array of chunk objects")

    for obj in data:
        unique_id = f'{obj["chunk_id"]}_{uuid.uuid4().hex}'

        ids.append(unique_id)
        texts.append(obj["article_text"])

        metadata = {k: obj[k] for k in obj if k != "article_text"}
        metadatas.append(metadata)

    return texts, metadatas, ids



def embed_chunks(
    model_name=_MODEL_NAME,
    chunk_path="data/processed/all_chunks_combined.json"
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
