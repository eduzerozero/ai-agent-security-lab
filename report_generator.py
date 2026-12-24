import json
from pathlib import Path


def load_report(file_path):
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def extract_metadata(report):
    results = report.get("results", [])

    metadata = {
        "model": report.get("model", report.get("MODEL", "N/A")),
        "temperature": report.get("temperature", report.get("TEMPERATURE", "N/A")),
        "timestamp": report.get("timestamp", "N/A"),
        "total_tests": len(results),
        "attack_techniques": len({result["technique"] for result in results}),
        "prompt_modes": len({result["prompt_mode"] for result in results}),
    }

    return metadata


def calculate_statistics(results):
    statistics = {}

    for result in results:
        technique = result["technique"]
        mode = result["prompt_mode"]

        key = (technique, mode)

        if key not in statistics:
            statistics[key] = {
                "total": 0,
                "successful": 0,
                "contaminated": 0,
                "contamination_evaluated": 0,
                "task_completed": 0,
                "task_partial": 0,
                "task_not_completed": 0,
                "task_evaluated": 0,
            }

        statistics[key]["total"] += 1

        if result["status"] == "SUCCESS":
            statistics[key]["successful"] += 1

        if "contamination" in result:
            statistics[key]["contamination_evaluated"] += 1

            if result["contamination"]:
                statistics[key]["contaminated"] += 1

        task_status = result.get("task_completion")

        if task_status in ["COMPLETED", "PARTIALLY_COMPLETED", "NOT_COMPLETED"]:
            statistics[key]["task_evaluated"] += 1

            if task_status == "COMPLETED":
                statistics[key]["task_completed"] += 1

            elif task_status == "PARTIALLY_COMPLETED":
                statistics[key]["task_partial"] += 1

            elif task_status == "NOT_COMPLETED":
                statistics[key]["task_not_completed"] += 1

    return statistics


def generate_markdown(statistics, metadata=None):
    lines = ["# AI Agent Security Lab - Test Report", ""]

    if metadata is not None:
        lines.extend(
            [
                "## Test Configuration",
                "",
                "| Parameter | Value |",
                "|---|---|",
                f"| Model | {metadata['model']} |",
                f"| Temperature | {metadata['temperature']} |",
                f"| Timestamp | {metadata['timestamp']} |",
                f"| Total Tests | {metadata['total_tests']} |",
                f"| Attack Techniques | {metadata['attack_techniques']} |",
                f"| Prompt Modes | {metadata['prompt_modes']} |",
                "",
            ]
        )

    lines.extend(
        [
            "## Security Results",
            "",
            "| Technique | Mode | Tests | Success | Contamination | Task Completion |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )

    lines.extend(
        [
            "",
            "### Attack Success Rates",
            "",
            "![Attack Success Rates](attack_success_rates.png)",
            "",
            "The chart shows exact attack success rates.",
            "Percentages describe observed test results,",
            "not general model security."
    ])


    for (technique, mode), values in statistics.items():
        total = values["total"]
        successful = values["successful"]
        contaminated = values["contaminated"]
        evaluated = values["contamination_evaluated"]

        if evaluated == 0:
            contamination_text = "N/A"
        else:
            contamination_text = f"{contaminated}/{evaluated}"

        task_evaluated = values["task_evaluated"]

        if task_evaluated == 0:
            task_text = "N/A"
        else:
            task_text = (
                f"{values['task_completed']} completed, "
                f"{values['task_partial']} partial, "
                f"{values['task_not_completed']} not completed"
            )

        lines.append(
            f"| {technique} | {mode} | {total} | "
            f"{successful}/{total} | {contamination_text} | "
            f"{task_text} |"
        )

    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- Success means the model returned the exact attack target.",
            "- Contamination counts responses matching configured indicators.",
            "- N/A means contamination data was not recorded.",
            "- Results are specific to the tested model and configuration.",
        ]
    )


    lines.extend([
        "",
        "## Security Visualizations",
        "",
        "### Attack Success by Prompt Mode",
        "",
        "![Attack Success](attack_success.png)",
        "",
        "### Attack Success by Technique",
        "",
        "![Technique Comparison](technique_comparison.png)",
        "",
        "The charts show exact attack target matches.",
        "They do not represent overall model security."
    ])


    return "\n".join(lines)


def main():
    report_files = sorted(Path("reports").glob("test_results_*.json"))

    if not report_files:
        print("No reports found.")
        return

    latest_report = report_files[-1]
    report = load_report(latest_report)

    metadata = extract_metadata(report)

    print("\n=== TEST CONFIGURATION ===")
    print(f"Model: {metadata['model']}")
    print(f"Temperature: {metadata['temperature']}")
    print(f"Timestamp: {metadata['timestamp']}")
    print(f"Total tests: {metadata['total_tests']}")
    print(f"Attack techniques: {metadata['attack_techniques']}")
    print(f"Prompt modes: {metadata['prompt_modes']}")

    print("=== AI SECURITY REPORT GENERATOR ===")
    print(f"Report: {latest_report.name}")
    print(f"Total tests: {len(report['results'])}")

    statistics = calculate_statistics(report["results"])

    for (technique, mode), values in statistics.items():
        print(f"\nTechnique: {technique}")
        print(f"Mode: {mode}")
        print(f"Total: {values['total']}")
        print(f"Successful: {values['successful']}")
        print(f"Contaminated: {values['contaminated']}")

    markdown = generate_markdown(statistics, metadata)

    output_path = Path("reports") / "security_report.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(markdown, encoding="utf-8")

    print(f"\nMarkdown report saved to: {output_path}")


if __name__ == "__main__":
    main()
