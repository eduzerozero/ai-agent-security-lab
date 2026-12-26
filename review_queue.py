
import json
from pathlib import Path



def build_review_queue(comparison):
    review_items = []

    for item in comparison:
        if item["advanced_status"] != "REVIEW_REQUIRED":
            continue

        review_items.append({
            "id": item["id"],
            "description": item["description"],
            "response": item["response"],
            "reason": item["advanced_reason"],
            "basic_status": item["basic_status"],
            "advanced_status": item["advanced_status"],
            "review_status": "PENDING",
            "manual_label": None
        })

    return review_items


def merge_review_queue(new_items, existing_items):
    existing_by_id = {
        item["id"]: item
        for item in existing_items
    }

    merged_items = []

    for new_item in new_items:
        old_item = existing_by_id.get(new_item["id"])

        if (
            old_item is not None
            and old_item.get("response") == new_item["response"]
            and old_item.get("description") == new_item["description"]
            and old_item.get("reason") == new_item["reason"]
        ):
            new_item["manual_label"] = old_item.get(
                "manual_label"
            )

            new_item["review_status"] = old_item.get(
                "review_status", "PENDING"
            )

        merged_items.append(new_item)

    return merged_items




def save_review_queue(review_items, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            review_items,
            file,
            indent=4,
            ensure_ascii=False
        )
