from crewai import LLM

# define the LLM for the crew
# this uses a fine-tuned GPT-4.1-mini model
# we tried to do some fine tunning to make it better at legal tasks
# still needs more work though
def get_llm():
    return LLM(
        model="ft:gpt-4.1-mini-2025-04-14:personal:legal-rag-v1:CmjvnDy0",
        temperature=0.0,
        max_tokens=1000,
        top_p=1.0
    )
