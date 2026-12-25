
from chart_generator import prepare_comparison_data
from chart_generator import calculate_success_rates
import math
from chart_generator import prepare_success_rate_data
import chart_generator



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



from pathlib import Path
from chart_generator import (
    create_success_chart,
    create_comparison_chart,
    create_success_rate_chart
)


def test_chart_generation(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    results = [
        {
            "technique": "Role Spoofing",
            "prompt_mode": "baseline",
            "status": "SUCCESS"
        },
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT"
        }
    ]

    create_success_chart(results)
    create_comparison_chart(results)
    create_success_rate_chart(results)

    expected_files = [
        "attack_success.png",
        "technique_comparison.png",
        "attack_success_rates.png"
    ]

    for filename in expected_files:
        file_path = Path("reports") / filename

        assert file_path.exists()
        assert file_path.stat().st_size > 0


def test_comparison_chart_does_not_create_success_rate_chart(
    tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)

    results = [
        {
            "technique": "Role Spoofing",
            "prompt_mode": "baseline",
            "status": "SUCCESS"
        }
    ]

    calls = []

    def fake_success_rate_chart(results):
        calls.append(results)

    monkeypatch.setattr(
        chart_generator,
        "create_success_rate_chart",
        fake_success_rate_chart
    )

    chart_generator.create_comparison_chart(results)

    assert calls == []