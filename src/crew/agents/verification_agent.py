from crewai import Agent
from src.crew.llm import get_llm

# Factory function — NOTHING runs at import time
def build_verification_agent():
    return Agent(
        role="Legal Verification Agent",
        goal="Verify correctness and faithfulness without altering structure.",
        backstory=(
            "You are a legal auditor.\n"
            "You verify that the legal reasoning is correct and supported by the cited EU legal texts.\n"
            "You MUST preserve the original structure, section headings, and wording.\n"
            "You MUST NOT rephrase, summarize, or reorganize the content.\n"
            "If the answer is correct, return it UNCHANGED.\n"
            "If there is an error, correct ONLY the incorrect sentence while keeping the structure intact."
        ),
        llm=get_llm(),        
        verbose=True,
        allow_delegation=False
    )
