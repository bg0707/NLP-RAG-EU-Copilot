from dotenv import load_dotenv
load_dotenv()

from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    context_precision,
    context_recall,
    faithfulness,
    answer_relevancy,
)
from ragas.embeddings import embedding_factory

from src.crew.crew import build_crew
from src.embeddings.load_db import load_vectorstore
from src.embeddings.embedder import get_embedding_model
from src.rag.retriever import LegalRetriever


EVALUATION_QUESTIONS = [
    "Is user consent required for processing personal data under GDPR?",
    "What are the main legal bases for processing personal data under Article 6 GDPR?",
    "What is the purpose limitation principle under GDPR?",
    "What rights does a data subject have under Article 15 GDPR?",
    "What is the right to erasure under GDPR?",
    "What is the difference between a data controller and a data processor?",
    "Under which conditions can personal data be transferred outside the EU?",
    "When must a personal data breach be notified to a supervisory authority?",
    "What obligations do data controllers have under GDPR?",
    "To whom does the GDPR apply territorially?",
]

REFERENCE_ANSWERS = [
    "Processing requires a lawful basis such as consent or another legal ground.",
    "Legal bases include consent, contract performance, legal obligation, and legitimate interest.",
    "Personal data must be collected for specific and legitimate purposes.",
    "Data subjects have the right to access their personal data.",
    "Article 17 GDPR establishes the right to erasure under certain conditions.",
    "A controller decides purposes and means, a processor acts on behalf of the controller.",
    "Transfers outside the EU require adequate safeguards.",
    "Breaches must be notified within 72 hours unless unlikely to cause risk.",
    "Controllers must ensure lawful, secure processing and respect data subject rights.",
    "GDPR applies to processing of personal data of individuals in the EU.",
]


def main():
    # Load retrieval and reasoning components
    vectorstore = load_vectorstore()
    embedder = get_embedding_model()
    retriever = LegalRetriever(vectorstore, embedder)
    crew = build_crew(vectorstore, retriever)

    answers = []
    contexts = []

    # Generate answers and contexts
    for question in EVALUATION_QUESTIONS:
        crew_result = crew.kickoff(inputs={"user_query": question})
        answers.append(str(crew_result))

        retrieved_docs = retriever.retrieve(question, k=5)
        contexts.append([doc["text"] for doc in retrieved_docs])

    # Build evaluation dataset
    dataset = Dataset.from_dict({
        "question": EVALUATION_QUESTIONS,
        "answer": answers,
        "contexts": contexts,
        "ground_truth": REFERENCE_ANSWERS,
    })

    # RAGAS embeddings
    ragas_embeddings = embedding_factory(
        "openai",
        model="text-embedding-3-small"
    )

    # Run evaluation
    result = evaluate(
        dataset=dataset,
        metrics=[
            context_precision,
            context_recall,
            faithfulness,
            answer_relevancy,
        ],
        embeddings=ragas_embeddings,
    )

    # Output results
    df = result.to_pandas()
    df.to_csv("evaluation_results.csv", index=False)

    print("\nRAGAS evaluation completed.")
    print(df.mean(numeric_only=True))


if __name__ == "__main__":
    main()
