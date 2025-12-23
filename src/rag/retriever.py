from rank_bm25 import BM25Okapi
import numpy as np

class LegalRetriever:
    def __init__(self, collection, embedder):

        self.collection = collection
        self.embedder = embedder

    def retrieve(self, query: str, k: int = 10, candidate_pool: int = 20):

        # 1. Embed question
        query_embedding = self.embedder.encode(
            query,
            normalize_embeddings=True
        ).tolist()

        # 2. Semantic retrieval 
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=candidate_pool,
            include=["documents", "metadatas", "distances"]
        )

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        ids = results["ids"][0]
        distances = results["distances"][0]

        # 3. Semantic scores (cosine similarity)
        semantic_scores = np.array([1 - d for d in distances])

        # 4. BM25 lexical scoring
        tokenized_docs = [doc.lower().split() for doc in documents]
        bm25 = BM25Okapi(tokenized_docs)

        tokenized_query = query.lower().split()
        bm25_scores = np.array(bm25.get_scores(tokenized_query))

        # 5. Normalize scores
        semantic_scores = semantic_scores / semantic_scores.max() if semantic_scores.max() > 0 else semantic_scores
        bm25_scores = bm25_scores / bm25_scores.max() if bm25_scores.max() > 0 else bm25_scores

        # 6. Score fusion
        final_scores = (
            0.7 * semantic_scores
            + 0.3 * bm25_scores
        )

        # 7. Rank results
        ranked_indices = np.argsort(final_scores)[::-1][:k]

        return [
            {
                "id": ids[i],
                "text": documents[i],
                "metadata": metadatas[i],
                "semantic_score": float(semantic_scores[i]),
                "bm25_score": float(bm25_scores[i]),
                "final_score": float(final_scores[i])
            }
            for i in ranked_indices
        ]
