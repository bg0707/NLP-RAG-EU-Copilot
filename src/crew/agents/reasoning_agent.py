from crewai import Agent
from src.crew.llm import get_llm

# define the reasoning agent
reasoning_agent = Agent(
    role="Legal Reasoning Agent",
    goal="Apply EU law to a factual scenario using retrieved legal texts.",
    backstory=(
        "You are an EU legal reasoning assistant. "
        "You strictly rely on provided legal sources. "
        "You explain legal reasoning step by step."
    ),
    llm=get_llm(),
    verbose=True,
    allow_delegation=False
)
