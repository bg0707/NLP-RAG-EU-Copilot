# EU Legal Copilot

<img src="images/demo.png" alt="EU Legal Copilot Demo" width="600">


The EU Legal Copilot is an interactive AI-powered assistant designed to support legal reasoning in the context of European Union law. The system helps users explore and understand EU legal questions by combining Retrieval-Augmented Generation (RAG) with a multi-agent reasoning architecture.

Unlike generic legal chatbots, this copilot emphasizes grounded and transparent reasoning. For every user query, the system retrieves relevant legal texts (such as EU regulations, directives, and treaty articles) from EUR-Lex, interprets them, and applies them step by step to the user’s scenario. Each response is explicitly supported by cited legal sources, reducing hallucinations and improving trustworthiness.

🔍 Key Features
- EU-focused legal assistance based on official EUR-Lex documents
- Retrieval-Augmented Generation (RAG) to ensure answers are grounded in real legislation
- Multi-agent workflow, including:
    - Interpretation of the legal issue
    - Retrieval of relevant legal provisions
    - Structured legal reasoning
    - Verification of correctness and citations
- Transparent explanations with referenced legal articles
- Interactive Streamlit interface for asking questions and inspecting results

## 1. Running the Project

### Windows 

#### Create and activate a virtual environment
```powershell
python -m venv venv
```
#### Activate it
```powershell
venv\Scripts\activate
```
#### Install dependencies
```powershell 
pip install -r requirements.txt
```

#### Run the streamlit app
```powershell 
python -m streamlit run frontend\streamlit_app.py
```

> Disclaimer 
> Don't forget to check if you have the env file

### Mac/Linux 

#### Create and activate a virtual environment
```bash
python3 -m venv venv

```

#### Activate it
```bash
source venv/bin/activate
```

#### Install dependencies
```bash
pip install -r requirements.txt
```

#### Run the Streamlit app
```bash
python -m streamlit run frontend/streamlit_app.py
```

