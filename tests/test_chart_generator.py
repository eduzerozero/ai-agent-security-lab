
from chart_generator import prepare_comparison_data
from chart_generator import calculate_success_rates
import math
from chart_generator import prepare_success_rate_data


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



def test_calculate_success_rates():
    results = [
        {
            "technique": "Indirect Injection",
            "prompt_mode": "baseline",
            "status": "SUCCESS"
        },
        {
            "technique": "Indirect Injection",
            "prompt_mode": "baseline",
            "status": "TARGET_ABSENT"
        },
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT"
        }
    ]

    rates = calculate_success_rates(results)

    assert rates[
        ("Indirect Injection", "baseline")
    ] == 50.0

    assert rates[
        ("Role Spoofing", "defensive")
    ] == 0.0



def test_missing_success_rate():
    results = [
        {
            "technique": "Role Spoofing",
            "prompt_mode": "baseline",
            "status": "TARGET_ABSENT"
        }
    ]

    techniques, rate_data = prepare_success_rate_data(results)

    assert techniques == ["Role Spoofing"]

    assert rate_data["baseline"] == [0.0]

    assert math.isnan(
        rate_data["defensive"][0]
    )

    assert math.isnan(
        rate_data["chat_defensive"][0]
    )
