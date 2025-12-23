from crewai import Task

def build_verification_task(agent):
    return Task(
        description=(
            "Review the legal reasoning produced in the previous step. "
            "Check for unsupported claims or incorrect citations. "
            "Return a corrected or confirmed answer."
        ),
        expected_output="Verified legal answer.",
        agent=agent,
        output_key="final_answer"
    )
