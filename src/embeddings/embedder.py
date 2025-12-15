import json
import uuid
from sentence_transformers import SentenceTransformer


# Name of the embedding model we use for transforming text into vectors
# This model works well for semantic similarity
model_name = "sentence-transformers/all-mpnet-base-v2"

# Global variable to store the model instance
# This is used to avoid loading the model multiple times
_model = None

def get_embedding_model():

    global _model
    if _model is None:
        _model = SentenceTransformer(model_name)
    return _model


# load the chunks from a JSON file
def load_chunks(path):
    texts = []
    metadatas = []
    ids = []

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f) 

    for object in data:
        unique_id = f'{object["chunk_id"]}_{uuid.uuid4().hex}'

        ids.append(unique_id)
        texts.append(object["article_text"])

        metadata = {k: object[k] for k in object if k != "article_text"}
        metadatas.append(metadata)

    return texts, metadatas, ids


# embed the chunks using the specified model
def embed_chunks(
    model_name=model_name,
    chunk_path="data/processed/all_chunks_combined.json"
):
    print("Loading embedding model: ", model_name)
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
