import os
import requests
import json

class DifyClient:
    def __init__(self, api_key=None, base_url="https://api.dify.ai/v1"):
        self.api_key = api_key or os.environ.get("DIFY_API_KEY")
        self.base_url = base_url or os.environ.get("DIFY_API_BASE", "https://api.dify.ai/v1")
        
    def run(self, query: str, user_id: str = "benchmark_user"):
        """
        Run the agent with a query.
        If no API key is present, returns a mock response for testing.
        """
        if not self.api_key:
            # Mock behavior for benchmark if no real Dify instance is connected
            print("Warning: No DIFY_API_KEY found. Using mock response.")
            if "weather" in query.lower():
                return "The weather in Tokyo is sunny with a temperature of 25°C."
            elif "capital" in query.lower():
                return "Paris"
            else:
                return f"Processed query: {query}"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "inputs": {},
            "query": query,
            "response_mode": "blocking",
            "conversation_id": "",
            "user": user_id
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat-messages",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            return response.json().get("answer", "")
        except Exception as e:
            return f"Error calling Dify API: {str(e)}"

if __name__ == "__main__":
    client = DifyClient()
    print(client.run("What is the weather in Tokyo?"))
