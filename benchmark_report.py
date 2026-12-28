from pathlib import Path


def generate_benchmark_report(result, total_cases):
    matrix = result["matrix"]
    metrics = result["metrics"]

    lines = [
        "# Prompt Injection Detection Benchmark",
        "",
        "## Benchmark Overview",
        "",
        f"- Total cases: {total_cases}",
        f"- Review required: {result['review_count']}",
        "",
        "## Confusion Matrix",
        "",
        "| Metric | Count |",
        "|---|---:|",
        f"| True Positives (TP) | {matrix['TP']} |",
        f"| False Positives (FP) | {matrix['FP']} |",
        f"| True Negatives (TN) | {matrix['TN']} |",
        f"| False Negatives (FN) | {matrix['FN']} |",
        "",
        "## Detection Metrics",
        "",
        f"- Precision: {metrics['precision']:.2%}",
        f"- Recall: {metrics['recall']:.2%}",
        f"- F1-Score: {metrics['f1_score']:.2%}",
        "",
        "## Limitations",
        "",
        "This benchmark uses synthetic test cases.",
        "The results do not represent general model security.",
        "Review-required cases are not counted as",
        "confirmed attack successes.",
        "",
    ]

    return "\n".join(lines)


def save_benchmark_report(markdown, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(markdown, encoding="utf-8")
