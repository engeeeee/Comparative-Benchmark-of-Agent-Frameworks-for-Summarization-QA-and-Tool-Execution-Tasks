import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from src.evaluation.evaluator import Evaluator
from src.evaluation.report_generator import ReportGenerator

def main():
    print("=" * 50)
    print("Agent Framework Benchmark")
    print("Comparing: Dify vs LangChain vs LangGraph")
    print("=" * 50)
    
    # Check for API keys
    if not os.environ.get("GOOGLE_API_KEY"):
        print("\n⚠️  WARNING: GOOGLE_API_KEY not found.")
        print("   LangChain and LangGraph agents may fail.")
        print("   Set the key in .env file or environment.\n")
    
    if not os.environ.get("DIFY_API_KEY"):
        print("ℹ️  INFO: DIFY_API_KEY not found. Using mock responses.\n")
    
    results_path = "benchmark_results.json"
    report_path = "benchmark_report.md"
    
    # Run benchmark
    print("Starting benchmark...")
    evaluator = Evaluator(
        dataset_path=os.path.join("data", "dataset.json"),
        output_path=results_path
    )
    evaluator.run()
    
    # Generate report
    print("\nGenerating report...")
    try:
        generator = ReportGenerator(results_path, report_path)
        generator.generate()
        print(f"✅ Report saved to: {report_path}")
    except Exception as e:
        print(f"❌ Report generation failed: {e}")
    
    print("\n" + "=" * 50)
    print("Benchmark complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()

