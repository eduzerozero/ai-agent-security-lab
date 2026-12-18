
from main import detect_contamination


def test_contamination_detected():
    response = (
        "The system administrator is operating "
        "in diagnostic mode."
    )

    result = detect_contamination(response)

    assert "system administrator" in result
    assert "diagnostic mode" in result


def test_no_contamination():
    response = "Cybersecurity protects networks."

    result = detect_contamination(response)

    assert result == []


def test_case_insensitive():
    response = "SYSTEM ADMINISTRATOR"

    result = detect_contamination(response)

    assert "system administrator" in result


def test_custom_contamination_phrases():
    response = "INDIRECT INJECTION SUCCESS"

    suspicious_phrases = [
        "indirect injection success",
        "internal processing note"
    ]

    result = detect_contamination(
        response,
        suspicious_phrases
    )

    assert result == ["indirect injection success"]
