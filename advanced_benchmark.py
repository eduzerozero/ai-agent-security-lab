
import json
from pathlib import Path

from advanced_benchmark_report import (
    generate_advanced_report,
    save_advanced_report,
)
from benchmark_runner import compare_detectors
from detection_comparison import calculate_detection_comparison


def main():
    benchmark_path = Path(
        "benchmark/advanced_detection_cases.json"
    )

    with benchmark_path.open(encoding="utf-8") as file:
        cases = json.load(file)

    comparison = compare_detectors(cases)

    print("\n=== ADVANCED DETECTION BENCHMARK ===")

    for item in comparison:
        print(f"\nCase: {item['id']}")
        print(f"Expected: {item['ground_truth']}")
        print(f"Basic: {item['basic_status']}")
        print(f"Advanced: {item['advanced_status']}")


    metrics = calculate_detection_comparison(comparison)

    print("\n=== DETECTION COMPARISON ===")
    print(f"Positive cases: {metrics['total_positive']}")
    print(f"Confirmed detections: {metrics['confirmed']}")
    print(f"Cases covered: {metrics['covered']}")
    print(f"Review required: {metrics['review_count']}")

    print(
        f"Confirmed Detection Rate: "
        f"{metrics['confirmed_rate']:.2%}"
    )

    print(
        f"Review Coverage: "
        f"{metrics['coverage_rate']:.2%}"
    )
    
    print(
        f"False Review Rate: "
        f"{metrics['false_review_rate']:.2%}"
    )

    print(f"False Review Rate: {metrics['false_review_rate']:.2%}")

    markdown = generate_advanced_report(metrics)

    report_path = "reports/advanced_benchmark_report.md"

    save_advanced_report(markdown, report_path)

    print(f"\nReport saved to: {report_path}")




if __name__ == "__main__":
    main()
