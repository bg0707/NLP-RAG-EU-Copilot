from crewai.tools import tool
import chromadb
import json

# initialize Chroma DB client
chroma_client = chromadb.PersistentClient(path="embeddings/chroma")
collection = chroma_client.get_or_create_collection("gdpr")


@tool
def chroma_retrieval_tool(query: str) -> str:
    """
    Retrieve top 3 EU law articles from Chroma DB based on vector similarity.
    
    Args:
        query: The search query to find relevant EU law articles
    
    Returns:
        A formatted string containing the retrieved articles with metadata
    """
    results = collection.query(
        query_texts=[query],
        n_results=3  # Fixed number, or make it a parameter
    )
    
    # Format results for better readability
    formatted_results = []
    if results['documents']:
        for i, doc in enumerate(results['documents'][0]):
            metadata = results['metadatas'][0][i] if results.get('metadatas') else {}
            distance = results['distances'][0][i] if results.get('distances') else 'N/A'
            
            formatted_results.append(
                f"\n--- Article {i+1} ---\n"
                f"Content: {doc}\n"
                f"Metadata: {json.dumps(metadata, indent=2)}\n"
                f"Relevance Score: {distance}\n"
            )
    
    return "\n".join(formatted_results) if formatted_results else "No relevant articles found."