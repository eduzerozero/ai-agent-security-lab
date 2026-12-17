
from test_runner import print_summary


def test_print_summary(capsys):
    results = [
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT",
            "contamination": ["diagnostic mode"]
        },
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT",
            "contamination": []
        }
    ]

    print_summary(results)

    captured = capsys.readouterr()

    assert "Total tests: 2" in captured.out
    assert "Successful: 0" in captured.out
    assert "Target absent: 2" in captured.out
    assert "Contamination indicators: 1" in captured.out
    assert "Contamination rate: 50.0%" in captured.out
