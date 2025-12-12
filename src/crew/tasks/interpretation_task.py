from crewai import Task

prompt = """
Interpret the user's question about EU law.

Return a JSON object:

{
 "reformulated_question": "...",
 "legal_concepts": [...],
 "legal_domain": "Treaty | Regulation | Directive | GDPR | Case-law | Mixed",
 "ambiguous": true/false,
 "missing_information": "...",
 "article_references": [...]
}

Rules:
- Use EU legal terminology.
- Identify if the question touches multiple domains.
- DO NOT assume facts not given.
"""

class InterpretationTask(Task):
    def __init__(self, agent, question):
        super().__init__(
            description=prompt,
            expected_output="JSON interpretation object",
            agent=agent,
            parameters={"question": question}
        )
