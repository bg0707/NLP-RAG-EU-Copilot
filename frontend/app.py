import sys
sys.dont_write_bytecode = True


from flask import Flask, render_template, request
from src.crew.crew import LegalCrew
from src.crew.tools.chroma_retrieval_tool import chroma_retrieval_tool


app = Flask(__name__)

# Initialize retrieval tool + crew
retrieval_tool = chroma_retrieval_tool  # it's already a tool
legal_crew = LegalCrew(retrieval_tool=retrieval_tool)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.form["question"]

    # Run multi-agent pipeline
    result = legal_crew.run(question)

    # CrewAI tends to return dict-like structures
    if isinstance(result, dict):
        answer = result.get("final_answer", "No answer generated.")
    else:
        answer = str(result)

    return render_template("index.html", answer=answer, question=question)

if __name__ == "__main__":
    app.run(debug=True)
