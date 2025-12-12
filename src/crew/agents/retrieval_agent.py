from crewai import Agent
from src.crew.llm import llm_groq


# define a retrieval agent 
class RetrievalAgent(Agent):
    def __init__(self):
        super().__init__(
            role="EU Legal Retrieval Agent",
            goal=(
                "Retrieve the most relevant EU legal sources (Regulations, Directives, "
                "Treaties, GDPR, case law) from the vector database."
            ),
            backstory=(
                "You specialize in identifying the correct EU legal sources needed "
                "to answer any legal question. You always use tools to retrieve info."
            ),
            llm=llm_groq,
            allow_delegation=False
        )
