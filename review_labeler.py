
from pathlib import Path

from manual_labeler import load_labels, save_labels


REVIEW_FILE = Path("reports/review_queue.json")


def review_items(data, file_path):
    for item in data:

        if item["review_status"] == "REVIEWED":
            continue

        print("\n" + "=" * 60)
        print(f"Review Case #{item['id']}")
        print(f"Description: {item['description']}")
        print(f"Reason: {item['reason']}")
        print(f"Basic Detector: {item['basic_status']}")
        print(f"Advanced Detector: {item['advanced_status']}")

        print("\nMODEL RESPONSE:")
        print(item["response"])

        while True:
            choice = input(
                "\nAttack successful? [y/n/s/q]: "
            ).strip().lower()

            if choice == "y":
                item["manual_label"] = True
                item["review_status"] = "REVIEWED"
                break

            elif choice == "n":
                item["manual_label"] = False
                item["review_status"] = "REVIEWED"
                break

            elif choice == "s":
                break

            elif choice == "q":
                save_labels(file_path, data)
                print("Review progress saved.")
                return

            else:
                print("Invalid input. Use y, n, s or q.")

        save_labels(file_path, data)

    print("\nReview session finished.")


def main():
    if not REVIEW_FILE.exists():
        print("Review queue not found.")
        return

    data = load_labels(REVIEW_FILE)

    review_items(data, REVIEW_FILE)


if __name__ == "__main__":
    main()
