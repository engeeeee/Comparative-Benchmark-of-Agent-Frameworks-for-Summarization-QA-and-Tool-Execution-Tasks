import json
import time
import os
from src.agents.langchain_agent import LangChainAgent
from src.agents.langgraph_agent import LangGraphAgent
from src.agents.dify_client import DifyClient
from src.evaluation.metrics import Metrics

class Evaluator:
    def __init__(self, dataset_path="data/dataset.json", output_path="results.json"):
        self.dataset_path = dataset_path
        self.output_path = output_path
        self.metrics = Metrics()
        
        # Initialize agents
        # Note: In a real scenario, we might want to initialize them per run or handle errors if keys are missing
        self.agents = {}
        try:
            self.agents["langchain"] = LangChainAgent()
        except Exception as e:
            print(f"Failed to init LangChainAgent: {e}")
            
        try:
            self.agents["langgraph"] = LangGraphAgent()
        except Exception as e:
            print(f"Failed to init LangGraphAgent: {e}")
            
        try:
            self.agents["dify"] = DifyClient()
        except Exception as e:
            print(f"Failed to init DifyClient: {e}")

    def load_data(self):
        with open(self.dataset_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def run(self):
        data = self.load_data()
        results = []

        for item in data:
            print(f"Running test case: {item['id']} ({item['type']})")
            
            for agent_name, agent in self.agents.items():
                print(f"  - Agent: {agent_name}")
                
                start_time = time.time()
                try:
                    # Construct input based on type
                    if item["type"] == "multi_turn_qa" and item.get("history"):
                        # For simplicity in this benchmark, we just concatenate history or send the last query
                        # A more advanced benchmark would replay the history
                        query = f"Context: {json.dumps(item['history'])}\nQuestion: {item['input']}"
                    else:
                        query = item["input"]

                    response = agent.run(query)
                    end_time = time.time()
                    
                    latency = self.metrics.calculate_latency(start_time, end_time)
                    accuracy, reasoning = self.metrics.evaluate_accuracy(item["input"], item.get("expected_output", ""), response)
                    
                    result = {
                        "test_id": item["id"],
                        "type": item["type"],
                        "agent": agent_name,
                        "latency": latency,
                        "accuracy": accuracy,
                        "reasoning": reasoning,
                        "response": response
                    }
                    results.append(result)
                    
                except Exception as e:
                    print(f"    Error running {agent_name}: {e}")
                    results.append({
                        "test_id": item["id"],
                        "type": item["type"],
                        "agent": agent_name,
                        "error": str(e)
                    })

        # Save results
        with open(self.output_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
        
        print(f"Benchmark complete. Results saved to {self.output_path}")

if __name__ == "__main__":
    evaluator = Evaluator()
    evaluator.run()
