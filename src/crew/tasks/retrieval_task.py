from crewai import Task
from src.crew.tools.legal_retrieval_tool import LegalRetrievalTool

# define the retrieval task factory
def build_retrieval_task(agent, retriever):
    retrieval_tool = LegalRetrievalTool(retriever)

    return Task(
        description=(
            "Retrieve the 3-7 most relevant EU legal provisions "
            "and RETURN them as JSON."
        ),
        expected_output="JSON list of EU legal documents.",
        agent=agent,
        tools=[retrieval_tool],
        output_key="retrieved_documents"
    )
