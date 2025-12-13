from crewai import Agent
from src.crew.llm import get_llm

# define the retrieval agent
retrieval_agent = Agent(
    role="EU Legal Retrieval Agent",
    goal="Retrieve the most relevant EU legal provisions based on a legal issue.",
    backstory=(
        "You are a legal librarian specializing in EU law. "
        "You only retrieve legal texts. "
        "You never interpret or summarize them."
    ),
    llm=get_llm(),
    verbose=True,
    allow_delegation=False
)
