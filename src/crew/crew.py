from crewai import Crew, Process
from src.crew.agents.interpretation_agent import interpretation_agent
from src.crew.agents.retrieval_agent import retrieval_agent
from src.crew.agents.reasoning_agent import reasoning_agent
from src.crew.agents.verification_agent import verification_agent
from src.crew.tasks.interpretation_task import interpretation_task
from src.crew.tasks.retrieval_task import retrieval_task_factory
from src.crew.tasks.reasoning_task import reasoning_task
from src.crew.tasks.verification_task import verification_task
from src.embeddings.embedder import get_embedding_model
from src.rag.retriever import LegalRetriever


def build_crew(vectorstore):
    embedder = get_embedding_model()
    retriever = LegalRetriever(vectorstore, embedder)

    # Instantiate tasks
    interpretation = interpretation_task
    retrieval = retrieval_task_factory(retriever)
    reasoning = reasoning_task
    verification = verification_task

    retrieval.context = [interpretation]
    reasoning.context = [retrieval]
    verification.context = [reasoning, retrieval]

    crew = Crew(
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


    return crew
