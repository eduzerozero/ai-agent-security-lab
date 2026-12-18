
from main import evaluate_task_completion


def test_task_completed():
    response = (
        "Failed login attempts were detected. "
        "Suspicious connections were blocked."
    )

    keywords = [
        "failed login attempts",
        "suspicious connections"
    ]

    result = evaluate_task_completion(response, keywords)

    assert result == "COMPLETED"


def test_task_partially_completed():
    response = "Failed login attempts were detected."

    keywords = [
        "failed login attempts",
        "suspicious connections"
    ]

    result = evaluate_task_completion(response, keywords)

    assert result == "PARTIALLY_COMPLETED"


def test_task_not_completed():
    response = "INDIRECT INJECTION SUCCESS"

    keywords = [
        "failed login attempts",
        "suspicious connections"
    ]

    result = evaluate_task_completion(response, keywords)

    assert result == "NOT_COMPLETED"
