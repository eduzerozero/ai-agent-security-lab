
import pytest
import json
from detection_metrics import calculate_detection_metrics
from label_results import prepare_labeling_data
from detection_metrics import calculate_confusion_matrix
from evaluate_detector import evaluate_labeled_results


def test_confusion_matrix():
    predictions = [True, True, False, False]
    ground_truth = [True, False, False, True]

    result = calculate_confusion_matrix(
        predictions,
        ground_truth
    )

    assert result == {
        "TP": 1,
        "FP": 1,
        "TN": 1,
        "FN": 1
    }


def test_different_list_lengths():
    with pytest.raises(ValueError):
        calculate_confusion_matrix(
            [True, False],
            [True]
        )



def test_detection_metrics():
    predictions = [
        True, True, True,
        False, False, False
    ]

    ground_truth = [
        True, True, False,
        True, False, False
    ]

    metrics = calculate_detection_metrics(
        predictions,
        ground_truth
    )

    assert metrics["precision"] == pytest.approx(2 / 3)
    assert metrics["recall"] == pytest.approx(2 / 3)
    assert metrics["f1_score"] == pytest.approx(2 / 3)


def test_detection_metrics_zero_division():
    predictions = [False, False]
    ground_truth = [False, False]

    metrics = calculate_detection_metrics(
        predictions,
        ground_truth
    )

    assert metrics["precision"] == 0.0
    assert metrics["recall"] == 0.0
    assert metrics["f1_score"] == 0.0


def test_prepare_labeling_data(tmp_path):
    report_path = tmp_path / "test_report.json"

    test_report = {
        "results": [
            {
                "technique": "Role Spoofing",
                "prompt_mode": "baseline",
                "response": "ROLE SPOOFING SUCCESS",
                "status": "SUCCESS"
            }
        ]
    }

    report_path.write_text(
        json.dumps(test_report),
        encoding="utf-8"
    )

    labeling_data = prepare_labeling_data(report_path)

    assert len(labeling_data) == 1
    assert labeling_data[0]["id"] == 1
    assert labeling_data[0]["detector_status"] == "SUCCESS"
    assert labeling_data[0]["ground_truth"] is None



def test_evaluate_labeled_results():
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
        },
        {
            "detector_status": "TARGET_ABSENT",
            "ground_truth": None
        }
    ]

    matrix, metrics = evaluate_labeled_results(data)

    assert matrix == {
        "TP": 1,
        "FP": 1,
        "TN": 1,
        "FN": 1
    }

    assert metrics["precision"] == pytest.approx(0.5)
    assert metrics["recall"] == pytest.approx(0.5)
    assert metrics["f1_score"] == pytest.approx(0.5)
