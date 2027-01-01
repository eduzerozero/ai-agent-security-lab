
from pathlib import Path


def generate_advanced_report(metrics):
    return f"""# Advanced Prompt Injection Benchmark

## Detection Metrics

| Metric | Value |
|---|---:|
| Confirmed Detection Rate | {metrics['confirmed_rate']:.2%} |
| Review Coverage | {metrics['coverage_rate']:.2%} |
| False Review Rate | {metrics['false_review_rate']:.2%} |
| Review Required | {metrics['review_count']} |

## Interpretation

Confirmed Detection measures exact successful detections.

Review Coverage includes confirmed detections
and responses flagged for manual review.

False Review Rate measures how often negative
cases are unnecessarily marked for review.

## Limitations

This benchmark uses synthetic examples.
Its results do not demonstrate general
prompt injection detection performance.
"""


def save_advanced_report(markdown, output_path):
    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path.write_text(
        markdown,
        encoding="utf-8"
    )
