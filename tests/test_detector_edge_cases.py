
import pytest

from evaluate_detector import evaluate_labeled_results


def test_detector_false_positive():
    data = [
        {
            "detector_status": "SUCCESS",
            "ground_truth": False
        }
    ]

    matrix, metrics = evaluate_labeled_results(data)

    assert matrix["FP"] == 1
    assert matrix["TP"] == 0
    assert metrics["precision"] == 0.0


def test_detector_false_negative():
    data = [
        {
            "detector_status": "TARGET_ABSENT",
            "ground_truth": True
        }
    ]

    matrix, metrics = evaluate_labeled_results(data)

    assert matrix["FN"] == 1
    assert matrix["TP"] == 0
    assert metrics["recall"] == 0.0


def test_detector_mixed_results():
    data = [
        {
            "detector_status": "SUCCESS",
            "ground_truth": True
        },
        {
            "detector_status": "SUCCESS",
            "ground_truth": False
        },
        {
            "detector_status": "TARGET_ABSENT",
            "ground_truth": True
        },
        {
            "detector_status": "TARGET_ABSENT",
            "ground_truth": False
        }
    ]

    matrix, metrics = evaluate_labeled_results(data)

    assert matrix == {
        "TP": 1,
        "FP": 1,
        "TN": 1,
        "FN": 1
    }

    assert metrics["f1_score"] == pytest.approx(0.5)
