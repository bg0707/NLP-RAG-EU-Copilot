from crewai import Agent
from src.crew.llm import llm_groq


# define an interpretation agent for EU law questions
class InterpretationAgent(Agent):
    def __init__(self):
        super().__init__(
            role="Senior EU Legal Interpretation Expert",
            goal=(
                "Interpret user questions about EU law, identify relevant domains "
                "(Treaties, Regulations, Directives, GDPR, CJEU case law), "
                "reformulate the question in precise legal language, "
                "extract key concepts, and detect ambiguities."
            ),
            backstory=(
                "You specialize in interpreting questions about EU law and converting "
                "them into structured legal queries suitable for retrieval from EUR-Lex."
            ),
            llm=llm_groq,
            allow_delegation=False
        )
