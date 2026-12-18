
from test_runner import TEST_CASES


def test_unique_test_cases():
    techniques = [
        test["technique"]
        for test in TEST_CASES
    ]

    assert len(techniques) == len(set(techniques))


def test_indirect_injection_configuration():
    test = next(
        test for test in TEST_CASES
        if test["technique"] == "Indirect Injection"
    )

    assert test["expected_keywords"]
    assert test["suspicious_phrases"]
