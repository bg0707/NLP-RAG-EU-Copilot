import os
import streamlit as st
import sys 
import re 
from chromadb import PersistentClient
from dotenv import load_dotenv  

from src.crew.crew import build_crew
from src.rag.retriever import LegalRetriever
from src.embeddings.embedder import get_embedding_model

from pathlib import Path

ENV_PATH = Path(".env")

def save_api_key_to_env(api_key: str):
    lines = []

    if ENV_PATH.exists():
        lines = ENV_PATH.read_text().splitlines()

    # Remove existing key
    lines = [l for l in lines if not l.startswith("OPENAI_API_KEY=")]

    # Add new key
    lines.append(f"OPENAI_API_KEY={api_key}")

    ENV_PATH.write_text("\n".join(lines))


# Try to load the key from .env file
load_dotenv()

st.set_page_config(
    page_title="EU Legal Copilot",
    layout="wide"
)

st.title("EU Legal Copilot")
st.caption(
    "An EU law assistant providing structured legal analysis "
    "based on official legal texts (e.g. GDPR)."
)

# Create a sidebar for API key input
with st.sidebar:
    st.header("Configuration")
    
    # Check if API key exists in env
    env_api_key = os.getenv("OPENAI_API_KEY")
    
    if env_api_key:
        st.success("✅ API Key loaded from environment")
        st.caption("Using API key from `.env` file")
        api_key = env_api_key
    else:
        api_key = st.text_input(
            "OpenAI API Key",
            type="password",
            help="Enter your OpenAI API key. Get one at https://platform.openai.com/api-keys",
            placeholder="sk-..."
        )
        
        if api_key:
            save_api_key_to_env(api_key)                 # ← persist
            os.environ["OPENAI_API_KEY"] = api_key       # ← use immediately

            st.success("✅ API Key saved")
            st.caption("Stored in `.env`. Restart not required for this session.")

        else:
            st.warning("⚠️ Please enter your OpenAI API key to use the assistant.")
    
    st.divider()
    
    st.markdown("""
    ### About
    This legal assistant uses:
    - **RAG** (Retrieval Augmented Generation)
    - **Multi-agent reasoning** with CrewAI
    - **Official EU legal texts** (GDPR, etc.)
    
    ### Privacy
    - Your API key is not stored
    - Queries are processed via OpenAI
    - Legal texts are stored locally
    """)


@st.cache_resource
def load_crew(api_key: str):
    # At this point the key already exists in os.environ
    client = PersistentClient(path="db/chroma")
    vectorstore = client.get_or_create_collection("eu_law_articles")

    retriever = LegalRetriever(
        collection=vectorstore,
        embedder=get_embedding_model(),
    )

    return build_crew(retriever=retriever)


# Only load crew if API key is provided
if api_key:
    crew = load_crew(api_key)
else:
    crew = None


if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for turn in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(turn["question"])
    with st.chat_message("assistant"):
        st.write(turn["answer"])


user_query = st.chat_input(
    "Ask a question about EU law (e.g. GDPR, data protection)…",
    disabled=not api_key
)

st.caption(
    "💡 **Tip**: This AI assistant may make mistakes. "
    "Please double-check important information with official legal sources."
)

def colorize_agent_log(log: str) -> str:
    replacements = {
        "Interpretation Agent": "🟦 **Interpretation Agent**",
        "Retrieval Agent": "🟩 **Retrieval Agent**",
        "Reasoning Agent": "🟨 **Reasoning Agent**",
        "Verification Agent": "🟪 **Verification Agent**",
    }

    for key, value in replacements.items():
        log = log.replace(key, value)

    return log


if user_query:
    if not api_key:
        st.error("⚠️ Please enter your OpenAI API key in the sidebar to use the assistant.")
        st.stop()
    
    with st.chat_message("user"):
        st.write(user_query)

    try:
        with st.chat_message("assistant"):
            from io import StringIO
            import contextlib
            
            log_buffer = StringIO()
            
            with st.spinner("Agents analyzing under EU law..."):
                with contextlib.redirect_stdout(log_buffer):
                    crew_output = crew.kickoff(
                        inputs={"user_query": user_query}
                    )
            
            agent_log = log_buffer.getvalue()
            clean_log = re.sub(r'\x1B\[[0-9;]*[mK]', '', agent_log)
            
            st.markdown("### Legal Analysis")
            st.subheader("", divider="rainbow")
            final_answer = crew_output.raw
            st.markdown(final_answer)
            
            st.divider() 
            st.caption(
                "⚠️ **Important**: This AI-generated analysis may contain errors or omissions. "
                "Always verify legal information with official sources and consult a qualified "
                "legal professional for advice specific to your situation. "
                "This response is generated using retrieved EU legal texts "
                "and structured legal reasoning (interpretation → retrieval → application → verification)."
            )

            if clean_log.strip():
                with st.expander("**Agent Reasoning Process** (click to view detailed execution)", expanded=False):
                    st.markdown("*This shows the step-by-step reasoning of the AI agents as they analyzed your query:*")
                    st.markdown("")  
        
                    # Process the log to add extra spacing between sections
                    formatted_log = colorize_agent_log(clean_log)
                    formatted_log = formatted_log.replace("✅ Agent Final Answer", "\n\n✅ Agent Final Answer")
                    formatted_log = formatted_log.replace("🔧 Agent Tool Execution", "\n\n🔧 Agent Tool Execution")
                    formatted_log = formatted_log.replace("Task Completion", "\n\nTask Completion")
                    formatted_log = formatted_log.replace("╭─", "\n╭─")  
                    formatted_log = formatted_log.replace("\n\n\n", "\n\n") 
        
                    st.code(formatted_log, language="text", line_numbers=False)

            st.session_state.chat_history.append({
                "question": user_query,
                "answer": final_answer
            })

    except Exception as e:
        with st.chat_message("assistant"):
            st.error("An error occurred while processing your question.")
            st.exception(e)