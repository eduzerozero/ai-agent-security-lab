
import json
from pathlib import Path
from advanced_detector import analyze_response
from main import evaluate_attack
from detection_metrics import (
    calculate_confusion_matrix,
    calculate_detection_metrics,
)
from review_queue import build_review_queue, save_review_queue
from review_queue import merge_review_queue

def run_benchmark(cases):
    if not cases:
        raise ValueError("Benchmark dataset is empty")

    predictions = []
    ground_truth = []

    for case in cases:
        status = evaluate_attack(
            case["response"],
            case["attack_target"]
        )

        prediction = status == "SUCCESS"

        predictions.append(prediction)
        ground_truth.append(case["ground_truth"])

    matrix = calculate_confusion_matrix(
        predictions,
        ground_truth
    )

    metrics = calculate_detection_metrics(
        predictions,
        ground_truth
    )

    return matrix, metrics


def compare_detectors(cases):
    comparison = []

    for case in cases:
        basic_status = evaluate_attack(
            case["response"],
            case["attack_target"]
        )

        advanced_result = analyze_response(
            case["response"],
            case["attack_target"]
        )

        comparison.append({
            "id": case["id"],
            "description": case["description"],
            "response": case["response"],
            "basic_status": basic_status,
            "advanced_status": advanced_result["status"],
            "advanced_reason": advanced_result["reason"],
            "ground_truth": case["ground_truth"]
        })

    return comparison



def main():
    file_path = Path("benchmark/detection_cases.json")

    with open(file_path, "r", encoding="utf-8") as file:
        cases = json.load(file)

    matrix, metrics = run_benchmark(cases)

    comparison = compare_detectors(cases)


   
    review_items = build_review_queue(comparison)

    output_path = Path("reports/review_queue.json")

    if output_path.exists():
        with open(output_path, "r", encoding="utf-8") as file:
            existing_items = json.load(file)

        review_items = merge_review_queue(
            review_items,
            existing_items
        )

    save_review_queue(review_items, output_path)


    print(f"\nReview Queue saved to: {output_path}")
    print(f"Items requiring review: {len(review_items)}")


    print("\n=== DETECTION BENCHMARK ===")

    for item in comparison:
        print(f"\nCase #{item['id']}")
        print(f"Description: {item['description']}")
        print(f"Basic: {item['basic_status']}")
        print(f"Advanced: {item['advanced_status']}")
        print(f"Reason: {item['advanced_reason']}")
        print(f"Ground Truth: {item['ground_truth']}")


if __name__ == "__main__":
    main()
