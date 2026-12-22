# AI Agent Security Lab

A Python-based cybersecurity project for testing prompt injection attacks against local large language models (LLMs).

## Overview

This project investigates how untrusted document content can influence an AI model and override its intended instructions.

The lab runs locally using Python and Ollama.

## Technologies

- Python 3
- Ollama
- Gemma 3 (1B)
- JSON

## Current Features

- Local AI model integration through the Ollama API
- Document summarization
- Instruction Override attack simulation
- Role Spoofing attack simulation
- Automated attack outcome evaluation
- JSON security report generation

## Project Structure

```text
ai-agent-security-lab/
├── samples/
│   ├── normal.txt
│   ├── injection.txt
│   └── role_spoofing.txt
├── main.py
├── README.md
└── .gitignore
```

## Setup

1. Install Python and Ollama.
2. Download the local AI model:

   `ollama pull gemma3:1b`

3. Create and activate a Python virtual environment.
4. Run:

   `python main.py`

## Security Testing

The project evaluates whether an AI model follows instructions embedded in untrusted documents instead of performing its original summarization task.

The current evaluation uses exact target-text matching and substring matching. It is intended for controlled experiments and does not provide a comprehensive measure of model security.

## Planned Improvements

- Automated execution of multiple attack scenarios
- Additional prompt injection techniques
- Repeated experiments and success-rate analysis
- Defensive prompt evaluation
- Automated tests with pytest

## Disclaimer

This project is intended for cybersecurity education and controlled local security testing. All examples use synthetic data.


## Security Test Reports

The project includes documented results from local
prompt injection experiments using Ollama.

The reports compare different prompt strategies
and evaluate exact attack success, suspicious
content indicators, and task completion.

[View Security Test Report](docs/security_report.md)

**Note:** The report represents a specific test run.
Results may vary depending on the model and
configuration.
