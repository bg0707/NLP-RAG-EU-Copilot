from crewai import Task
from src.crew.agents.retrieval_agent import retrieval_agent
from src.crew.tools.legal_retrieval_tool import LegalRetrievalTool

# define the retrieval task factory
def retrieval_task_factory(retriever):
    retrieval_tool = LegalRetrievalTool(retriever)

    return Task(
        description=(
            "Retrieve the 3-7 most relevant EU legal provisions "
            "and RETURN them as JSON."
        ),
        expected_output="JSON list of EU legal documents.",
        agent=retrieval_agent,
        tools=[retrieval_tool],
        output_key="retrieved_documents"
    )

