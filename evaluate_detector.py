
import json
from pathlib import Path

from detection_metrics import (
    calculate_confusion_matrix,
    calculate_detection_metrics,
)


def evaluate_labeled_results(data):
    predictions = []
    ground_truth = []

    for item in data:
        if item["ground_truth"] is None:
            continue

        prediction = item["detector_status"] == "SUCCESS"

        predictions.append(prediction)
        ground_truth.append(item["ground_truth"])

    if not predictions:
        raise ValueError("No labeled results available")

    matrix = calculate_confusion_matrix(
        predictions,
        ground_truth
    )

    metrics = calculate_detection_metrics(
        predictions,
        ground_truth
    )

    return matrix, metrics


def main():
    file_path = Path("reports/labeling_data.json")

    if not file_path.exists():
        print("Labeling file not found.")
        return

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    matrix, metrics = evaluate_labeled_results(data)

    print("\n=== DETECTION EVALUATION ===")

    print("\nConfusion Matrix:")
    for key, value in matrix.items():
        print(f"{key}: {value}")

    print("\nDetection Metrics:")
    print(f"Precision: {metrics['precision']:.2%}")
    print(f"Recall: {metrics['recall']:.2%}")
    print(f"F1-Score: {metrics['f1_score']:.2%}")


if __name__ == "__main__":
    main()
