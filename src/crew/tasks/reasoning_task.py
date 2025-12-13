from crewai import Task
from src.crew.agents.reasoning_agent import reasoning_agent

# define the reasoning task
reasoning_task = Task(
    description=(
        "Using the retrieved EU legal provisions, answer the following legal question:\n\n"
        "{user_query}\n\n"
        "Structure your response strictly as follows:\n\n"
        "1. Relevant Legal Provisions\n"
        "   - Identify and cite the applicable EU legal articles.\n\n"
        "2. Interpretation\n"
        "   - Explain how these provisions are generally interpreted under EU law.\n\n"
        "3. Application\n"
        "   - Apply the interpreted legal rules to the user's specific scenario.\n\n"
        "4. Conclusion\n"
        "   - Provide a concise legal conclusion supported by the cited provisions.\n\n"
        "Do not introduce legal sources that were not retrieved.\n"
        "Respond in clear, formal legal language."
    ),
    expected_output="A structured legal analysis grounded exclusively in EU law.",
    agent=reasoning_agent,
    output_key="draft_answer"
)
