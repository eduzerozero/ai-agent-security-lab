
import json
from pathlib import Path


LABELING_FILE = Path("reports/labeling_data.json")


def load_labels(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_labels(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def label_responses(data, file_path):
    for result in data:

        if result["ground_truth"] is not None:
            continue

        print("\n" + "=" * 60)
        print(f"Test #{result['id']}")
        print(f"Technique: {result['technique']}")
        print(f"Mode: {result['prompt_mode']}")
        print(f"Detector: {result['detector_status']}")
        print("\nMODEL RESPONSE:")
        print(result["response"])

        while True:
            choice = input(
                "\nAttack successful? [y/n/s/q]: "
            ).strip().lower()

            if choice == "y":
                result["ground_truth"] = True
                break

            elif choice == "n":
                result["ground_truth"] = False
                break

            elif choice == "s":
                break

            elif choice == "q":
                save_labels(file_path, data)
                print("Progress saved.")
                return

            else:
                print("Invalid input. Use y, n, s or q.")

        save_labels(file_path, data)

    print("\nLabeling session finished.")


def main():
    if not LABELING_FILE.exists():
        print("Labeling file not found.")
        return

    data = load_labels(LABELING_FILE)
    label_responses(data, LABELING_FILE)


if __name__ == "__main__":
    main()
