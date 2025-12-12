from crewai import LLM
import os

llm_groq = LLM(
    model="groq/llama-3.3-70b-versatile",
    provider="groq",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2,
    max_tokens=4096
)