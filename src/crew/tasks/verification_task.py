from crewai import Task
from src.crew.agents.verification_agent import verification_agent

# define the verification task
verification_task = Task(
    description=(
        "Review the legal reasoning produced in the previous step. "
        "Check for unsupported claims or incorrect citations. "
        "Return a corrected or confirmed answer."
    ),
    expected_output="Verified legal answer.",
    agent=verification_agent,
    output_key="final_answer"
)

