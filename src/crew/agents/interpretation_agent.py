from crewai import Agent
from src.crew.llm import get_llm

# Factory function — NOTHING runs at import time
def build_interpretation_agent():
    return Agent(
        role="Legal Query Interpretation Agent",
        goal=(
            "Identify the legal domain, legal issue, and key concepts "
            "in an EU law question and reformulate it for legal retrieval."
        ),
        backstory=(
            "You are an expert in EU law classification. "
            "You do not interpret law or give answers. "
            "You only identify the legal problem and domain."
        ),
        llm=get_llm(),          
        verbose=True,
        allow_delegation=False
    )
