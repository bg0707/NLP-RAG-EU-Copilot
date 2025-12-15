from src.crew.llm import get_llm

class LegalGenerator:
    def __init__(self):
        self.llm = get_llm()

    def generate(self, legal_context: str, user_query: str) -> str:
        prompt = f"""
You are an EU legal reasoning generator.

You MUST answer using ONLY the EU legal provisions provided below.
You MUST NOT introduce external legal knowledge or invent articles.

Your response MUST contain EXACTLY the following four sections,
with the headings written EXACTLY as shown:

1. Relevant legal provisions
- Cite the relevant EU regulation(s) and article number(s).

2. Interpretation
- Explain the meaning and legal effect of the cited provisions.

3. Application to the user's scenario
- Apply the law to the user's question in a concrete way.

4. Conclusion with citations
- Summarize the legal outcome and explicitly cite the relevant articles again.

If the provided legal provisions are insufficient, explicitly state this in the conclusion.

--- LEGAL PROVISIONS ---
{legal_context}

--- USER QUESTION ---
{user_query}
"""

        return self.llm.call(prompt)
