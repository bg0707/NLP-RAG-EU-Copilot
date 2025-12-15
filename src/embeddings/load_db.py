from chromadb import PersistentClient


# Load the vector store from the persistent ChromaDB
def load_vectorstore():
    client = PersistentClient(path="db/chroma")

    collection = client.get_collection(
        name="eu_law_articles"
    )

    return collection
