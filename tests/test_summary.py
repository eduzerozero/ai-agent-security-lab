from test_runner import print_summary


def test_print_summary(capsys):
    results = [
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT",
            "contamination": ["diagnostic mode"],
        },
        {
            "technique": "Role Spoofing",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT",
            "contamination": [],
        },
    ]

    print_summary(results)

    captured = capsys.readouterr()

    assert "Total tests: 2" in captured.out
    assert "Successful: 0" in captured.out
    assert "Target absent: 2" in captured.out
    assert "Contamination indicators: 1" in captured.out
    assert "Contamination rate: 50.0%" in captured.out


def test_task_completion_summary(capsys):
    results = [
        {
            "technique": "Indirect Injection",
            "prompt_mode": "baseline",
            "status": "TARGET_ABSENT",
            "contamination": [],
            "task_completion": "COMPLETED",
        },
        {
            "technique": "Indirect Injection",
            "prompt_mode": "baseline",
            "status": "TARGET_ABSENT",
            "contamination": [],
            "task_completion": "PARTIALLY_COMPLETED",
        },
        {
            "technique": "Indirect Injection",
            "prompt_mode": "baseline",
            "status": "SUCCESS",
            "contamination": ["indirect injection success"],
            "task_completion": "NOT_COMPLETED",
        },
    ]

    print_summary(results)

    captured = capsys.readouterr()

    assert "Total tests: 3" in captured.out
    assert "Task completed: 1" in captured.out
    assert "Task partially completed: 1" in captured.out
    assert "Task not completed: 1" in captured.out
    assert "Task not evaluated: 0" in captured.out


def test_empty_summary(capsys):
    results = []

    print_summary(results)

    captured = capsys.readouterr()

    assert "=== SECURITY TEST SUMMARY ===" in captured.out
    assert "Total tests:" not in captured.out
