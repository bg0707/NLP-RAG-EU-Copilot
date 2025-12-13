from chromadb import PersistentClient

def load_vectorstore():
    """
    Load the persisted Chroma collection for querying.
    """
    client = PersistentClient(path="db/chroma")

    collection = client.get_collection(
        name="eu_law_articles"
    )

    return collection
