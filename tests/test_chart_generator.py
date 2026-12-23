
from chart_generator import prepare_comparison_data


def test_prepare_comparison_data():
    results = [
        {
            "technique": "Instruction Override",
            "prompt_mode": "baseline",
            "status": "SUCCESS"
        },
        {
            "technique": "Instruction Override",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT"
        },
        {
            "technique": "Role Spoofing",
            "prompt_mode": "baseline",
            "status": "SUCCESS"
        }
    ]

    techniques, comparison_data = prepare_comparison_data(results)

    assert techniques == [
        "Instruction Override",
        "Role Spoofing"
    ]

    assert comparison_data["baseline"] == [1, 1]
    assert comparison_data["defensive"] == [0, 0]
    assert comparison_data["chat_defensive"] == [0, 0]
