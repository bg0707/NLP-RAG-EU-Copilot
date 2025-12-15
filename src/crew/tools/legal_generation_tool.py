from crewai.tools import BaseTool
from pydantic import PrivateAttr
from src.rag.generator import LegalGenerator

# define the legal generation tool
# We use the already implemented generator from the RAG module
class LegalGenerationTool(BaseTool):
    name: str = "eu_legal_generator"
    description: str = (
        "Generates a structured EU legal explanation (provisions, interpretation, "
        "application, conclusion) based ONLY on retrieved legal texts."
    )

    _generator: LegalGenerator = PrivateAttr()

    def __init__(self):
        super().__init__()
        self._generator = LegalGenerator()

    def _run(self, legal_context: str, user_query: str) -> str:
        return self._generator.generate(
            legal_context=legal_context,
            user_query=user_query
        )
