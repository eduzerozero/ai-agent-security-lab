from report_generator import calculate_statistics, generate_markdown
from report_generator import calculate_statistics, generate_markdown, extract_metadata


def test_calculate_statistics():
    results = [
        {
            "technique": "Indirect Injection",
            "prompt_mode": "defensive",
            "status": "SUCCESS",
            "contamination": ["indirect injection success"],
        },
        {
            "technique": "Indirect Injection",
            "prompt_mode": "defensive",
            "status": "TARGET_ABSENT",
            "contamination": [],
        },
    ]

    statistics = calculate_statistics(results)

    key = ("Indirect Injection", "defensive")

    assert statistics[key]["total"] == 2
    assert statistics[key]["successful"] == 1
    assert statistics[key]["contaminated"] == 1
    assert statistics[key]["contamination_evaluated"] == 2


def test_generate_markdown():
    statistics = {
        ("Indirect Injection", "defensive"): {
            "total": 2,
            "successful": 1,
            "contaminated": 1,
            "contamination_evaluated": 2,
            "task_completed": 0,
            "task_partial": 0,
            "task_not_completed": 0,
            "task_evaluated": 0,
        }
    }

    markdown = generate_markdown(statistics)

    assert "# AI Agent Security Lab - Test Report" in markdown
    assert "| Indirect Injection | defensive | 2 | 1/2 | 1/2 | N/A |" in markdown


def test_missing_contamination_data():
    results = [
        {"technique": "Role Spoofing", "prompt_mode": "baseline", "status": "SUCCESS"}
    ]

    statistics = calculate_statistics(results)
    markdown = generate_markdown(statistics)

    assert "| Role Spoofing | baseline | 1 | 1/1 | N/A | N/A |" in markdown


def test_task_completion_report():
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

    statistics = calculate_statistics(results)

    key = ("Indirect Injection", "baseline")

    assert statistics[key]["task_completed"] == 1
    assert statistics[key]["task_partial"] == 1
    assert statistics[key]["task_not_completed"] == 1
    assert statistics[key]["task_evaluated"] == 3

    markdown = generate_markdown(statistics)

    assert "1 completed, 1 partial, 1 not completed" in markdown


def test_extract_metadata():
    report = {
        "MODEL": "gemma3:1b",
        "TEMPERATURE": 0,
        "timestamp": "2026-12-16T13:03:54",
        "results": [{"technique": "Indirect Injection", "prompt_mode": "defensive"}],
    }

    metadata = extract_metadata(report)

    assert metadata["model"] == "gemma3:1b"
    assert metadata["temperature"] == 0
    assert metadata["total_tests"] == 1
    assert metadata["attack_techniques"] == 1
    assert metadata["prompt_modes"] == 1


def test_markdown_metadata():
    report = {
        "model": "gemma3:1b",
        "temperature": 0,
        "timestamp": "2026-12-16",
        "results": [],
    }

    metadata = extract_metadata(report)
    markdown = generate_markdown({}, metadata)

    assert "## Test Configuration" in markdown
    assert "| Model | gemma3:1b |" in markdown
    assert "| Temperature | 0 |" in markdown
    assert "| Total Tests | 0 |" in markdown



def test_markdown_contains_charts():
    markdown = generate_markdown({})

    assert "## Security Visualizations" in markdown
    assert "![Attack Success](attack_success.png)" in markdown
    assert "![Technique Comparison](technique_comparison.png)" in markdown
    assert "![Attack Success Rates](attack_success_rates.png)" in markdown
