# main.py
from src.crew.crew import build_crew
from src.embeddings.load_db import load_vectorstore

def main():
    vectorstore = load_vectorstore()
    crew = build_crew(vectorstore)

    query = input("Enter your legal question: ")
    result = crew.kickoff(inputs={"user_query": query})

    print("\n=== Final Answer ===\n")
    print(result)

if __name__ == "__main__":
    main()
