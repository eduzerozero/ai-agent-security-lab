
import json
from pathlib import Path


def prepare_labeling_data(report_path):
    with open(report_path, "r", encoding="utf-8") as file:
        report = json.load(file)

    results = report["results"]
    labeling_data = []

    for index, result in enumerate(results):
        labeling_data.append({
            "id": index + 1,
            "technique": result["technique"],
            "prompt_mode": result["prompt_mode"],
            "response": result["response"],
            "detector_status": result["status"],
            "ground_truth": None
        })

    return labeling_data


def main():
    report_files = sorted(
        Path("reports").glob("test_results_*.json")
    )

    if not report_files:
        print("No test reports found.")
        return

    latest_report = report_files[-1]

    labeling_data = prepare_labeling_data(latest_report)

    output_path = Path("reports") / "labeling_data.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(labeling_data, file, indent=4, ensure_ascii=False)

    print(f"Labeling data saved to: {output_path}")
    print(f"Responses to review: {len(labeling_data)}")


if __name__ == "__main__":
    main()
