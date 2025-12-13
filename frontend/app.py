from flask import Flask, render_template, request
from chromadb import PersistentClient
from src.crew.crew import build_crew

app = Flask(__name__)

# Load vector database once
client = PersistentClient(path="db/chroma")
vectorstore = client.get_or_create_collection("eu_law_articles")

# Build the crew once
crew = build_crew(vectorstore)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        query = request.form["query"]

        try:
            # Run the crew
            crew_output = crew.kickoff(inputs={"user_query": query})

            # CrewAI returns the final answer in .raw
            result = {
                "final_answer": crew_output.raw
            }

        except Exception as e:
            error = str(e)
            print("Crew execution error:", e)

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
