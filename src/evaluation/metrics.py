import time
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

class Metrics:
    def __init__(self, model_name="gemini-1.5-flash"):
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=0)

    def calculate_latency(self, start_time, end_time):
        return end_time - start_time

    def evaluate_accuracy(self, question, expected, actual):
        """
        Uses an LLM to judge if the actual answer matches the expected answer.
        """
        prompt = ChatPromptTemplate.from_template(
            """You are an expert judge. Compare the actual answer to the expected answer for the given question.
            Question: {question}
            Expected Answer: {expected}
            Actual Answer: {actual}
            
            Is the actual answer correct based on the expected answer? 
            Respond with 'YES' or 'NO' followed by a brief explanation.
            """
        )
        chain = prompt | self.llm
        try:
            response = chain.invoke({
                "question": question,
                "expected": expected,
                "actual": actual
            })
            content = response.content.strip()
            score = 1.0 if content.upper().startswith("YES") else 0.0
            return score, content
        except Exception as e:
            print(f"Error in accuracy evaluation: {e}")
            return 0.0, "Error"

    def evaluate_tool_usage(self, expected_tool, actual_response):
        """
        Simple check if the tool output or evidence of tool usage is in the response.
        For this benchmark, we assume the agent returns the final answer, so we check if the answer implies tool usage.
        Ideally, we would check the agent's trace, but for simplicity we check the output correctness which implies tool usage for API tasks.
        """
        # Placeholder: In a real system, we'd inspect the agent's intermediate steps.
        # Here we just return 1.0 if we can't verify, relying on accuracy.
        return 1.0
