from crewai import LLM

# define the LLM configuration
# we use Groq Llama 3.3 70B Versatile 
def get_llm():
    return LLM(
        model="groq/llama-3.3-70b-versatile",
        temperature=0.0,
        max_tokens=512,       
        top_p=1.0
    )
