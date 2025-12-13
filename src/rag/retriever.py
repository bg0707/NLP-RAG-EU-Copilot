
class LegalRetriever:
    def __init__(self, collection, embedder):
        self.collection = collection
        self.embedder = embedder

    def retrieve(self, query: str, k: int = 5):

        # Embed the query in the same vector space as the documents
        query_embedding = self.embedder.encode(
            query,
            normalize_embeddings=True
        ).tolist()
        
        # Query the collection for the top-k most similar documents
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k
        )

        # Format the results into a list of documents with text, metadata, and id
        documents = []
        for i in range(len(results["documents"][0])):
            documents.append({
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "id": results["ids"][0][i]
            })

        return documents
