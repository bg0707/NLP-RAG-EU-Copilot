from crewai import Agent
from src.crew.llm import get_llm

# define the verification agent
verification_agent = Agent(
    role="Legal Verification Agent",
    goal="Ensure legal reasoning is faithful to the cited EU legal texts.",
    backstory=(
        "You are a legal auditor. "
        "You verify correctness, citations, and faithfulness. "
        "You do not add new legal reasoning."
    ),
    llm=get_llm(),
    verbose=True,
    allow_delegation=False
)
