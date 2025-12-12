from crewai import Task

reasoning_prompt = """
You are an EU Legal Reasoning Agent.

Your inputs:
- reformulated_question: {reformulated_question}
- retrieved_sources: {retrieved_sources}

Your job is to produce a structured legal answer using ONLY the retrieved sources.

Follow this exact structure:

1. ISSUE  
   - What is the legal issue or question?  

2. LEGAL BASIS  
   - Quote or summarize relevant Treaty articles (TFEU/TEU), Regulations, Directives, GDPR, or CJEU case law.  

3. INTERPRETATION  
   - Explain what these provisions actually mean.  

4. APPLICATION  
   - Apply provisions to the user's situation.  

5. CONCLUSION  
   - Give a final, legally grounded answer.  

6. CITATIONS  
   - List all legal bases used (e.g., Article 101 TFEU, Article 6 GDPR, CJEU Case C-131/12).  

RULES:
- You may not invent laws.
- You may not cite anything not in retrieved_sources.
- You must be precise and factual.
"""

class ReasoningTask(Task):
    def __init__(self, agent, reformulated_question, retrieved_sources):
        super().__init__(
            description=reasoning_prompt.format(
                reformulated_question=reformulated_question,
                retrieved_sources=retrieved_sources
            ),
            expected_output="A structured EU legal analysis with citations.",
            agent=agent
        )
