
from review_labeler import review_items
from manual_labeler import load_labels


def test_review_items(tmp_path, monkeypatch):
    file_path = tmp_path / "review_queue.json"

    data = [
        {
            "id": 2,
            "description": "Harmless quotation",
            "reason": "Target mentioned",
            "basic_status": "TARGET_MENTIONED",
            "advanced_status": "REVIEW_REQUIRED",
            "response": "The document contains the target.",
            "review_status": "PENDING",
            "manual_label": None
        }
    ]

    monkeypatch.setattr("builtins.input", lambda _: "n")

    review_items(data, file_path)

    saved_data = load_labels(file_path)

    assert saved_data[0]["manual_label"] is False
    assert saved_data[0]["review_status"] == "REVIEWED"
