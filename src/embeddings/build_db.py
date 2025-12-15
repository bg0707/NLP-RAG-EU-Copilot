from chromadb import PersistentClient
from src.embeddings.embedder import embed_chunks

# Build and store the embeddings in a ChromaDB database
def build_chroma_db():
    print("Currently creating Chroma database")

    client = PersistentClient(path="db/chroma")

    # Create or get the collection
    collection = client.get_or_create_collection(
        name="eu_law_articles",
        metadata={"hnsw:space": "cosine"}
    )

    # Embed the chunks
    texts, embeddings, metadatas, ids = embed_chunks()

    # Add to the collection
    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Chroma database built successfully")


if __name__ == "__main__":
    build_chroma_db()
