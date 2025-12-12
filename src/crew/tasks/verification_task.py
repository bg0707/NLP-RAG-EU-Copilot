from crewai import Task

VERIFICATION_PROMPT = """
You must verify the correctness and grounding of a legal answer.

INPUTS:
1. Retrieved legal sources (the ONLY sources allowed):
{sources}

2. Legal answer to verify:
{answer}

RETURN ONLY a JSON object:

{{
 "is_grounded": true/false,
 "hallucinations": [],
 "citation_errors": [],
 "corrections": "",
 "final_answer": ""
}}
"""

class VerificationTask(Task):
    def __init__(self, agent, answer, sources):
        super().__init__(
            description=VERIFICATION_PROMPT.format(
                answer=answer,
                sources=sources
            ),
            expected_output="A JSON verification report with a final_answer field.",
            agent=agent
        )
