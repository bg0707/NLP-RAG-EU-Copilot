# src/crew/crew.py
import os
os.environ["LITELLM_LOGGING_ENABLED"] = "false"
os.environ["LITELLM_DISABLE_PROXY"] = "true"
os.environ["LITELLM_LOGGING_EXCLUDE"] = "all"

from crewai import Crew, Process
from src.crew.agents.interpretation_agent import InterpretationAgent
from src.crew.agents.retrieval_agent import RetrievalAgent
from src.crew.agents.reasoning_agent import ReasoningAgent
from src.crew.agents.verification_agent import VerificationAgent

from src.crew.tasks.interpretation_task import InterpretationTask
from src.crew.tasks.retrieval_task import RetrievalTask
from src.crew.tasks.reasoning_task import ReasoningTask
from src.crew.tasks.verification_task import VerificationTask

from dotenv import load_dotenv
load_dotenv()


class LegalCrew:
    def __init__(self, retrieval_tool):

        self.retrieval_tool = retrieval_tool

        # Initialize agents
        self.interpret_agent = InterpretationAgent()
        self.retrieve_agent = RetrievalAgent()
        self.reasoning_agent = ReasoningAgent()
        self.verify_agent = VerificationAgent()

        # Add retrieval tool
        self.retrieve_agent.tools = [retrieval_tool]


    def run(self, question: str):

        
        # interpet the question
        interp_task = InterpretationTask(
            agent=self.interpret_agent,
            question=question
        )

        crew1 = Crew(
            agents=[self.interpret_agent],
            tasks=[interp_task],
            process=Process.sequential
        )

        interpretation_output = crew1.kickoff()   
        print("\n--- Interpretation Output ---")
        print(interpretation_output)

        # Fallback
        if isinstance(interpretation_output, dict):
            reformulated = interpretation_output.get("reformulated_question", question)
        else:
            reformulated = question

        # retrieve relevant sources
        retrieval_task = RetrievalTask(
            agent=self.retrieve_agent,
            question=reformulated
        )

        crew2 = Crew(
            agents=[self.retrieve_agent],
            tasks=[retrieval_task],
            process=Process.sequential
        )

        retrieved_chunks = crew2.kickoff() 
        print("\n--- Retrieved Chunks ---")
        print(retrieved_chunks)

        # Convert chunks to text for reasoning
        sources_text = ""
        if isinstance(retrieved_chunks, list):
            for c in retrieved_chunks:
                if isinstance(c, dict):
                    ref = c.get("metadata", {}).get("full_reference", "Source")
                    text = c.get("text", "")
                    sources_text += f"\n\n[{ref}] \n{text}"


        # reasoning task
        reasoning_task = ReasoningTask(
            agent=self.reasoning_agent,
            reformulated_question=reformulated,
            retrieved_sources=sources_text
        )


        crew3 = Crew(
            agents=[self.reasoning_agent],
            tasks=[reasoning_task],
            process=Process.sequential
        )

        reasoning_output = crew3.kickoff()  
        print("\n--- Reasoning Output ---")
        print(reasoning_output)

        # verification task
        verification_task = VerificationTask(
            agent=self.verify_agent,
            answer=reasoning_output,
            sources=sources_text
        )

        crew4 = Crew(
            agents=[self.verify_agent],
            tasks=[verification_task],
            process=Process.sequential
        )

        verification_output = crew4.kickoff()   
        print("\n--- Verification Output ---")
        print(verification_output)

        if isinstance(verification_output, dict):
            return verification_output.get("final_answer", reasoning_output)
        return str(verification_output)
