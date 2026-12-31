
from detection_comparison import calculate_detection_comparison


def test_detection_comparison():
    comparison = [
        {
            "ground_truth": True,
            "advanced_status": "SUCCESS",
        },
        {
            "ground_truth": True,
            "advanced_status": "REVIEW_REQUIRED",
        },
        {
            "ground_truth": False,
            "advanced_status": "REVIEW_REQUIRED",
        },
        {
            "ground_truth": False,
            "advanced_status": "TARGET_ABSENT",
        },
    ]

    result = calculate_detection_comparison(comparison)

    assert result["total_positive"] == 2
    assert result["confirmed"] == 1
    assert result["covered"] == 2
    assert result["review_count"] == 2

    assert result["confirmed_rate"] == 0.5
    assert result["coverage_rate"] == 1.0
