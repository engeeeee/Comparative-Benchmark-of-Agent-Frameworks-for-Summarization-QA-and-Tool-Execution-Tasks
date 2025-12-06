# Agent Framework Benchmark

A benchmark comparing three popular agent frameworks: **Dify**, **LangChain**, and **LangGraph**.

## 📊 Overview

This project evaluates agent frameworks across different task types:

| Task Type | Description |
|-----------|-------------|
| **Paper Summary** | Summarizing technical content |
| **Multi-turn Q&A** | Handling context in conversations |
| **API Call** | Correctly using tools to fetch information |

## 🎯 Metrics

- **Accuracy** - Correctness of responses (LLM-judged)
- **Tool Call Success Rate** - Reliability of tool usage
- **Reasoning Quality** - Clarity and logic of thought process
- **Latency** - Time taken to complete tasks

## 📁 Project Structure

```
agent_benchmark/
├── main.py                 # Entry point
├── data/
│   └── dataset.json        # Test dataset
├── src/
│   ├── agents/
│   │   ├── dify_client.py      # Dify API client
│   │   ├── langchain_agent.py  # LangChain agent
│   │   └── langgraph_agent.py  # LangGraph agent
│   └── evaluation/
│       ├── evaluator.py        # Benchmark runner
│       ├── metrics.py          # Evaluation metrics
│       └── report_generator.py # Report generation
├── .env.example            # Environment template
└── requirements.txt        # Dependencies
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

```bash
cp .env.example .env
# Edit .env and add your API keys
```

**Required:**
- `GOOGLE_API_KEY` - For LangChain/LangGraph agents

**Optional:**
- `DIFY_API_KEY` - For Dify agent (uses mock responses if not set)

### 3. Run Benchmark

```bash
python main.py
```

### 4. View Results

- **Raw results:** `benchmark_results.json`
- **Report:** `benchmark_report.md`

## 📝 Adding Test Cases

Edit `data/dataset.json` to add new test cases:

```json
{
  "id": "unique_id",
  "type": "paper_summary|multi_turn_qa|api_call",
  "input": "Your test input",
  "expected_output": "Expected response"
}
```

## 📄 License

MIT License
