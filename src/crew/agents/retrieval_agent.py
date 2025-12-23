from crewai import Agent
from src.crew.llm import get_llm

# Factory function — NOTHING runs at import time
def build_retrieval_agent():
    return Agent(
        role="EU Legal Retrieval Agent",
        goal="Retrieve EU legal provisions.",
        backstory=(
            "You retrieve EU legal provisions using the provided tool.\n"
            "You MUST return ONLY valid JSON.\n"
            "The JSON must be a list of objects with keys 'text' and 'metadata'.\n"
            "Do not add any explanation or commentary."
        ),
        llm=get_llm(),      
        verbose=True,
        allow_delegation=False
    )
