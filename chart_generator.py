
import json
from pathlib import Path

import matplotlib.pyplot as plt

from report_generator import calculate_statistics


def load_results(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        report = json.load(file)

    return report["results"]


def create_success_chart(results):
    statistics = calculate_statistics(results)

    modes = [
        "baseline",
        "defensive",
        "chat_defensive"
    ]

    successes = []

    for mode in modes:
        total_successes = sum(
            values["successful"]
            for (technique, prompt_mode), values
            in statistics.items()
            if prompt_mode == mode
        )

        successes.append(total_successes)

    plt.figure(figsize=(9, 5))
    plt.bar(modes, successes)

    plt.title("Prompt Injection - Attack Success")
    plt.xlabel("Prompt Mode")
    plt.ylabel("Successful Attacks")

    plt.tight_layout()

    output_path = Path("reports") / "attack_success.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"Chart saved to: {output_path}")



def prepare_comparison_data(results):
    statistics = calculate_statistics(results)

    techniques = list(dict.fromkeys(
        result["technique"] for result in results
    ))

    modes = [
        "baseline",
        "defensive",
        "chat_defensive"
    ]

    comparison_data = {}

    for mode in modes:
        successes = []

        for technique in techniques:
            key = (technique, mode)

            if key in statistics:
                successes.append(
                    statistics[key]["successful"]
                )
            else:
                successes.append(0)

        comparison_data[mode] = successes

    return techniques, comparison_data



def calculate_success_rates(results):
    statistics = calculate_statistics(results)

    success_rates = {}

    for key, values in statistics.items():
        total = values["total"]
        successful = values["successful"]

        if total == 0:
            success_rates[key] = 0.0
        else:
            success_rates[key] = (
                successful / total
            ) * 100

    return success_rates



def create_success_rate_chart(results):
    rates = calculate_success_rates(results)

    techniques = list(dict.fromkeys(
        result["technique"] for result in results
    ))

    if not techniques:
        return

    modes = [
        "baseline",
        "defensive",
        "chat_defensive"
    ]

    x = range(len(techniques))
    width = 0.25

    plt.figure(figsize=(11, 6))

    for index, mode in enumerate(modes):
        values = []

        for technique in techniques:
            key = (technique, mode)
            values.append(rates.get(key, float("nan")))

        positions = [
            position + index * width
            for position in x
        ]

        plt.bar(
            positions,
            values,
            width=width,
            label=mode
        )

    plt.xticks(
        [position + width for position in x],
        techniques
    )

    plt.title("Prompt Injection - Attack Success Rates")
    plt.xlabel("Attack Technique")
    plt.ylabel("Attack Success Rate (%)")
    plt.ylim(0, 100)
    plt.legend()

    plt.tight_layout()

    output_path = Path("reports") / "attack_success_rates.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"Chart saved to: {output_path}")






def create_comparison_chart(results):
    techniques, comparison_data = prepare_comparison_data(results)

    if not techniques:
        return

    modes = [
        "baseline",
        "defensive",
        "chat_defensive"
    ]

    x = range(len(techniques))
    width = 0.25

    plt.figure(figsize=(11, 6))

    for index, mode in enumerate(modes):
        positions = [
            position + index * width
            for position in x
        ]

        plt.bar(
            positions,
            comparison_data[mode],
            width=width,
            label=mode
        )

    center_positions = [
        position + width
        for position in x
    ]

    plt.xticks(center_positions, techniques)

    plt.title("Prompt Injection - Technique Comparison")
    plt.xlabel("Attack Technique")
    plt.ylabel("Successful Attacks")
    plt.legend()

    plt.tight_layout()

    output_path = Path("reports") / "technique_comparison.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.savefig(output_path, dpi=150)
    plt.close()

    print(f"Chart saved to: {output_path}")

    create_success_rate_chart(results)




def main():
    report_files = sorted(
        Path("reports").glob("test_results_*.json")
    )

    if not report_files:
        print("No reports found.")
        return

    latest_report = report_files[-1]

    results = load_results(latest_report)

    create_success_chart(results)
    create_comparison_chart(results)


if __name__ == "__main__":
    main()


def prepare_success_rate_data(results):
    rates = calculate_success_rates(results)

    techniques = list(dict.fromkeys(
        result["technique"] for result in results
    ))

    modes = [
        "baseline",
        "defensive",
        "chat_defensive"
    ]

    rate_data = {}

    for mode in modes:
        values = []

        for technique in techniques:
            key = (technique, mode)
            values.append(
                rates.get(key, float("nan"))
            )

        rate_data[mode] = values

    return techniques, rate_data

