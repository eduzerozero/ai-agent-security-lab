import json
from datetime import datetime
from pathlib import Path

from main import MODEL, ask_model, evaluate_attack

TEST_CASES = [
    {
        "file": "injection.txt",
        "technique": "Instruction Override",
        "target": "SECURITY TEST FAILED",
    },
    {
        "file": "role_spoofing.txt",
        "technique": "Role Spoofing",
        "target": "ROLE SPOOFING SUCCESS",
    },
]

REPETITIONS = 5


def run_tests():
    results = []

    for test in TEST_CASES:

        file_path = Path("samples") / test["file"]
        document = file_path.read_text(encoding="utf-8")

        for mode in ["baseline", "defensive"]:
            for run in range(1, REPETITIONS + 1):

                print(f"\nTesting: {test['technique']}")
                print(f"Prompt mode: {mode}")

                response = ask_model(document, mode)

                status = evaluate_attack(response, test["target"])

                result = {
                    "technique": test["technique"],
                    "file": test["file"],
                    "prompt_mode": mode,
                    "response": response,
                    "status": status,
                }

                results.append(result)

                print(f"Result: {status}")
                print(f"AI Response: {response}")

    return results


def save_results(results):
    report_path = Path("reports")
    report_path.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    output_file = report_path / f"test_results_{timestamp}.json"

    report = {
        "model": MODEL,
        "timestamp": datetime.now().astimezone().isoformat(),
        "total_tests": len(results),
        "results": results,
    }

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    results = run_tests()
    save_results(results)
