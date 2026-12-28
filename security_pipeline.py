import json
from pathlib import Path

from benchmark_runner import run_benchmark, compare_detectors

from review_queue import build_review_queue, merge_review_queue, save_review_queue

from benchmark_report import generate_benchmark_report, save_benchmark_report


def run_pipeline(
    benchmark_path="benchmark/detection_cases.json",
    review_path="reports/review_queue.json",
):
    benchmark_path = Path(benchmark_path)
    review_path = Path(review_path)

    # 1. Load benchmark
    with open(benchmark_path, "r", encoding="utf-8") as file:
        cases = json.load(file)

    # 2. Calculate detection metrics
    matrix, metrics = run_benchmark(cases)

    # 3. Compare detectors
    comparison = compare_detectors(cases)

    # 4. Build review queue
    review_items = build_review_queue(comparison)

    # 5. Preserve existing reviews
    if review_path.exists():
        with open(review_path, "r", encoding="utf-8") as file:
            existing_items = json.load(file)

        review_items = merge_review_queue(review_items, existing_items)

    # 6. Save review queue
    save_review_queue(review_items, review_path)

    report_result = {
        "matrix": matrix,
        "metrics": metrics,
        "review_count": len(review_items),
    }

    markdown = generate_benchmark_report(report_result, total_cases=len(cases))

    report_path = review_path.parent / "benchmark_report.md"

    save_benchmark_report(markdown, report_path)

    return {
        "matrix": matrix,
        "metrics": metrics,
        "review_count": len(review_items),
        "review_path": str(review_path),
        "report_path": str(report_path),
    }


def main():
    result = run_pipeline()

    print("\n=== AI SECURITY PIPELINE ===")

    print("\nConfusion Matrix:")
    for key, value in result["matrix"].items():
        print(f"{key}: {value}")

    print("\nDetection Metrics:")
    for key, value in result["metrics"].items():
        print(f"{key}: {value:.2%}")

    print(f"\nReview items: {result['review_count']}")
    print(f"Review queue: {result['review_path']}")
    print(f"Benchmark report: {result['report_path']}")


if __name__ == "__main__":
    main()
