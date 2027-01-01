
from advanced_benchmark_report import (
    generate_advanced_report,
    save_advanced_report,
)


def test_generate_advanced_report():
    metrics = {
        "confirmed_rate": 0.5,
        "coverage_rate": 1.0,
        "false_review_rate": 0.5,
        "review_count": 2,
    }

    markdown = generate_advanced_report(metrics)

    assert "# Advanced Prompt Injection Benchmark" in markdown
    assert "Confirmed Detection Rate | 50.00%" in markdown
    assert "Review Coverage | 100.00%" in markdown
    assert "False Review Rate | 50.00%" in markdown
    assert "Review Required | 2" in markdown


def test_save_advanced_report(tmp_path):
    output_path = tmp_path / "advanced_report.md"

    save_advanced_report("# Test Report", output_path)

    assert output_path.exists()
    assert output_path.read_text(
        encoding="utf-8"
    ) == "# Test Report"

