from crewai import Task
from src.crew.agents.retrieval_agent import retrieval_agent
from src.crew.tools.legal_retrieval_tool import LegalRetrievalTool

# define the retrieval task factory
def retrieval_task_factory(retriever):
    retrieval_tool = LegalRetrievalTool(retriever)

    return Task(
        description=(
            "Retrieve the 3-7 most relevant EU legal provisions "
            "based on the legal issue identified in the previous step."
        ),
        expected_output="List of relevant EU legal articles with metadata.",
        agent=retrieval_agent,
        tools=[retrieval_tool],
        output_key="retrieved_documents"
    )
