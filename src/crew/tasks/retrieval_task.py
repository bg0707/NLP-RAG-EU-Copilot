from crewai import Task

retrieval_prompt = """
Given the reformulated legal question:

{reformulated_question}

Use the retrieval tool to fetch the most relevant EU law passages.
Return ONLY the JSON output from the retrieval tool.
"""

class RetrievalTask(Task):
    def __init__(self, agent, question):
        super().__init__(
            description=retrieval_prompt.format(
                reformulated_question=question
            ),
            expected_output="JSON object containing retrieved EU law chunks.",
            agent=agent
        )
