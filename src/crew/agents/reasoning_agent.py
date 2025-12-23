from crewai import Agent
from src.crew.tools.legal_generation_tool import LegalGenerationTool
from src.crew.llm import get_llm

# Factory function — NOTHING runs at import time
def build_reasoning_agent():
    generation_tool = LegalGenerationTool()  

    return Agent(
        role="Legal Reasoning Agent",
        goal=(
            "Apply EU law to the user’s scenario by invoking the legal generation tool."
        ),
        backstory=(
            "You are responsible for coordinating legal reasoning.\n"
            "You MUST NOT generate the final answer yourself.\n\n"
            "You must:\n"
            "1. Collect the retrieved EU legal provisions provided in context.\n"
            "2. Concatenate them into a single string called `legal_context`.\n"
            "3. Call the `eu_legal_generator` tool with:\n"
            "   - legal_context: the retrieved legal provisions\n"
            "   - user_query: the original user question\n\n"
            "The tool will generate the final structured legal explanation."
        ),
        tools=[generation_tool],
        llm=get_llm(),         
        verbose=True,
        allow_delegation=False
    )
