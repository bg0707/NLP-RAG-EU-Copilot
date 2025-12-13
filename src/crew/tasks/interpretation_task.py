from crewai import Task
from src.crew.agents.interpretation_agent import interpretation_agent

# define the interpretation task
interpretation_task = Task(
    description=(
        "Analyze the user question:\n\n"
        "{user_query}\n\n"
        "Return a structured JSON object with:\n"
        "- jurisdiction\n"
        "- legal_domain\n"
        "- legal_issue\n"
        "- key_concepts\n"
        "- retrieval_query"
    ),
    expected_output="Structured JSON describing the legal issue.",
    agent=interpretation_agent,
    output_key="interpretation_output"
)
