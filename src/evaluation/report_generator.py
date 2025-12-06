"""
Report Generator for Agent Framework Benchmark
Generates a markdown report from benchmark results.
"""

import json
from datetime import datetime
from collections import defaultdict


class ReportGenerator:
    def __init__(self, results_path: str, output_path: str = "benchmark_report.md"):
        self.results_path = results_path
        self.output_path = output_path

    def load_results(self) -> list:
        with open(self.results_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def generate(self) -> str:
        results = self.load_results()
        
        # Aggregate metrics by agent
        agent_stats = defaultdict(lambda: {
            "total": 0,
            "accuracy_sum": 0,
            "latency_sum": 0,
            "errors": 0,
            "by_type": defaultdict(list)
        })

        for r in results:
            agent = r["agent"]
            agent_stats[agent]["total"] += 1
            
            if "error" in r:
                agent_stats[agent]["errors"] += 1
            else:
                agent_stats[agent]["accuracy_sum"] += r.get("accuracy", 0)
                agent_stats[agent]["latency_sum"] += r.get("latency", 0)
                agent_stats[agent]["by_type"][r["type"]].append(r)

        # Generate report
        report = []
        report.append("# Agent Framework Benchmark Report\n")
        report.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report.append("---\n")
        
        # Summary table
        report.append("## Summary\n")
        report.append("| Agent | Total Tests | Accuracy | Avg Latency (s) | Errors |")
        report.append("|-------|-------------|----------|-----------------|--------|")
        
        for agent, stats in agent_stats.items():
            successful = stats["total"] - stats["errors"]
            avg_accuracy = stats["accuracy_sum"] / successful if successful > 0 else 0
            avg_latency = stats["latency_sum"] / successful if successful > 0 else 0
            report.append(
                f"| {agent} | {stats['total']} | {avg_accuracy:.1%} | {avg_latency:.2f} | {stats['errors']} |"
            )
        
        report.append("\n---\n")
        
        # Detailed results by task type
        report.append("## Results by Task Type\n")
        
        task_types = set(r["type"] for r in results)
        for task_type in sorted(task_types):
            report.append(f"### {task_type.replace('_', ' ').title()}\n")
            
            for agent, stats in agent_stats.items():
                type_results = stats["by_type"].get(task_type, [])
                if type_results:
                    avg_acc = sum(r.get("accuracy", 0) for r in type_results) / len(type_results)
                    avg_lat = sum(r.get("latency", 0) for r in type_results) / len(type_results)
                    report.append(f"- **{agent}**: Accuracy {avg_acc:.1%}, Latency {avg_lat:.2f}s")
            
            report.append("")
        
        report.append("---\n")
        
        # Detailed individual results
        report.append("## Detailed Results\n")
        report.append("<details>")
        report.append("<summary>Click to expand individual test results</summary>\n")
        
        for r in results:
            report.append(f"### Test: {r['test_id']}")
            report.append(f"- **Agent:** {r['agent']}")
            report.append(f"- **Type:** {r['type']}")
            
            if "error" in r:
                report.append(f"- **Error:** {r['error']}")
            else:
                report.append(f"- **Accuracy:** {r.get('accuracy', 'N/A')}")
                report.append(f"- **Latency:** {r.get('latency', 'N/A'):.2f}s")
                if r.get("reasoning"):
                    report.append(f"- **Reasoning:** {r['reasoning'][:200]}...")
            
            report.append("")
        
        report.append("</details>\n")
        
        # Write report
        report_content = "\n".join(report)
        with open(self.output_path, "w", encoding="utf-8") as f:
            f.write(report_content)
        
        return report_content


if __name__ == "__main__":
    generator = ReportGenerator("benchmark_results.json")
    print(generator.generate())
