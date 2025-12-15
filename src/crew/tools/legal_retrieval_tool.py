from crewai.tools import BaseTool
from pydantic import PrivateAttr

# define the legal retrieval tool
# This tool uses the retriever from the RAG module
class LegalRetrievalTool(BaseTool):
    name: str = "eu_legal_retriever"
    description: str = (
        "Retrieves relevant EU legal provisions (articles, regulations, treaties) "
        "from the vector database based on a legal query."
    )

    _retriever: object = PrivateAttr()

    def __init__(self, retriever):
        super().__init__()
        self._retriever = retriever

    def _run(self, query: str):
        results = self._retriever.retrieve(query)

        return [
            {
                "text": doc["text"],
                "metadata": doc["metadata"]
            }
            for doc in results
        ]
