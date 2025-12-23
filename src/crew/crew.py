from crewai import Crew, Process

from src.crew.agents.interpretation_agent import build_interpretation_agent
from src.crew.agents.retrieval_agent import build_retrieval_agent
from src.crew.agents.reasoning_agent import build_reasoning_agent
from src.crew.agents.verification_agent import build_verification_agent

from src.crew.tasks.interpretation_task import build_interpretation_task
from src.crew.tasks.retrieval_task import build_retrieval_task
from src.crew.tasks.reasoning_task import build_reasoning_task
from src.crew.tasks.verification_task import build_verification_task


def build_crew(retriever) -> Crew:
    # Build agents at runtime (AFTER API key exists)
    interpretation_agent = build_interpretation_agent()
    retrieval_agent = build_retrieval_agent()
    reasoning_agent = build_reasoning_agent()
    verification_agent = build_verification_agent()

    # Build tasks and bind agents
    interpretation = build_interpretation_task(interpretation_agent)
    retrieval = build_retrieval_task(retrieval_agent, retriever)
    reasoning = build_reasoning_task(reasoning_agent)
    verification = build_verification_task(verification_agent)

    # Set task dependencies
    retrieval.context = [interpretation]
    reasoning.context = [retrieval]
    verification.context = [reasoning, retrieval]

    # Create the crew
    return Crew(
        agents=[
            interpretation_agent,
            retrieval_agent,
            reasoning_agent,
            verification_agent
        ],
        tasks=[
            interpretation,
            retrieval,
            reasoning,
            verification
        ],
        process=Process.sequential,
        verbose=True
    )
