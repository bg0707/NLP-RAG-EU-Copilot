from crewai import Agent
from src.crew.llm import llm_groq


# define a verification agent 
class VerificationAgent(Agent):
    def __init__(self):
        super().__init__(
            role="EU Legal Verification and Compliance Expert",
            goal=(
                "Verify the legal correctness, grounding, and citation accuracy of "
                "the reasoning produced by the Reasoning Agent. Ensure there are no "
                "hallucinations, misinterpretations, or references to sources that "
                "were not retrieved. Provide a corrected final answer if necessary."
            ),
            backstory=(
                "You are a meticulous EU legal compliance specialist responsible for "
                "quality control. You compare the reasoning with the retrieved legal "
                "sources and confirm that every statement is accurate, grounded, and "
                "properly cited. If errors exist, you must correct them."
            ),
            llm=llm_groq,
            allow_delegation=False
        )
