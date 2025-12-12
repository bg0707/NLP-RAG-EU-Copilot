from chromadb import PersistentClient
from src.embeddings.embedder import embed_chunks

def build_chroma_db():
    print("Creating Chroma database...")

    client = PersistentClient(path="embeddings/chroma")

    collection = client.get_or_create_collection(
        name="eu_law_articles",
        metadata={"hnsw:space": "cosine"}
    )

    texts, embeddings, metadatas, ids = embed_chunks()

    print("Storing embeddings in Chroma...")
    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("done, embeddings stored successfully.")

if __name__ == "__main__":
    build_chroma_db()
