import streamlit as st
from chromadb import PersistentClient
from src.crew.crew import build_crew

st.set_page_config(
    page_title="EU Legal Copilot",
    layout="centered"
)

st.title("EU Legal Copilot")
st.caption(
    "An EU law assistant providing structured legal analysis "
    "based on official legal texts (e.g. GDPR)."
)

@st.cache_resource
def load_crew():
    client = PersistentClient(path="db/chroma")
    vectorstore = client.get_or_create_collection("eu_law_articles")
    return build_crew(vectorstore)

crew = load_crew()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for turn in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(turn["question"])

    with st.chat_message("assistant"):
        st.write(turn["answer"])


user_query = st.chat_input(
    "Ask a question about EU law (e.g. GDPR, data protection)…"
)


if user_query:
    # Show user message immediately
    with st.chat_message("user"):
        st.write(user_query)

    with st.spinner("Analyzing under EU law…"):
        try:
            crew_output = crew.kickoff(inputs={"user_query": user_query})
            final_answer = crew_output.raw

            # Store in history
            st.session_state.chat_history.append({
                "question": user_query,
                "answer": final_answer
            })

            # Display assistant answer
            with st.chat_message("assistant"):
                st.write(final_answer)

                with st.expander("ℹ️ About this answer"):
                    st.info(
                        "This response is generated using retrieved EU legal texts "
                        "and structured legal reasoning (legal provisions, "
                        "interpretation, application, conclusion)."
                    )

        except Exception as e:
            with st.chat_message("assistant"):
                st.error("An error occurred while processing your question.")
                st.exception(e)
