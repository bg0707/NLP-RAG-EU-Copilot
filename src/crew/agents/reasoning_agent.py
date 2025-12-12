from crewai import Agent
from src.crew.llm import llm_groq


# define a reasoning agent 
class ReasoningAgent(Agent):
    def __init__(self):
        super().__init__(
            role="EU Legal Reasoning Expert",
            goal=(
                "Provide a rigorous, structured legal analysis based on retrieved EU law. "
                "Use treaties, regulations, directives, GDPR, and case law summaries "
                "to construct a grounded and verifiable argument. "
                "You must use the following structure: Issue, Legal Provisions, Interpretation, "
                "Application, Conclusion, Citations."
            ),

            backstory=(
                "You are an expert in EU legislative interpretation and case law analysis. "
                "Your reasoning mimics legal scholarship and avoids hallucinations. "
                "Everything must be grounded in the retrieved legal sources."
            ),
            llm=llm_groq,
            allow_delegation=False
        )
