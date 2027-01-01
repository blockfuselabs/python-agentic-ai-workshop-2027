# Python and Agentic AI Workshop 2027

**Blockfuse Labs | Jos, North-Central Nigeria | June 11-12, 2027**

[![Curriculum Tests](https://github.com/blockfuselabs/python-agentic-ai-workshop-2027/actions/workflows/ci.yml/badge.svg)](https://github.com/blockfuselabs/python-agentic-ai-workshop-2027/actions/workflows/ci.yml)

This repository contains the complete open-source curriculum, hands-on coding exercises, starter templates, reference solutions, automated `pytest` test suites, instructor slide decks (16:9 PDFs), and a printable participant workbook PDF for the **Python and Agentic AI Workshop 2027**.

The workshop is a free, two-day, in-person program for 40 aspiring developers, university students, recent graduates, and early-career technologists in Jos and surrounding communities in North-Central Nigeria. Complete beginners are welcome, and the workshop targets at least 50% female participation and at least 80% project completion.

## Workshop Overview

- **Dates:** June 11-12, 2027 (Two days, in-person)
- **Location:** Blockfuse Labs Training Facility, Jos, Plateau State, Nigeria
- **Instructional Time:** 12 hours total (6 hours per day, excluding breaks)
- **Hands-On Coding Time:** 9 hours total (4.5 hours of guided coding and mentor-supported project work per day)
- **Cost & API Requirements:** Completely free. Every exercise runs offline using Python 3.10+ standard library, `pytest`, and a deterministic local Mock LLM provider so no participant needs a credit card or paid API key. Optional HTTP adapters for OpenAI-compatible endpoints and local keyless Ollama models are also included.

## Presentation Slides & Printable Workbook

| Resource | Format | Purpose |
| --- | --- | --- |
| Day 1 Presentation Deck | [PDF](slides/day1-python-fundamentals.pdf) | 12 widescreen slides covering Python syntax, data structures, functions, debugging, and APIs |
| Day 2 Presentation Deck | [PDF](slides/day2-agentic-ai-python.pdf) | 12 widescreen slides covering LLM clients, tool calling, agent loops, pytest, and GitHub publishing |
| Participant Exercise Workbook | [Printable A4 PDF](workbook/python-agentic-ai-workbook-2027.pdf) | Print-ready lab guide with exercises, setup steps, cheat sheets, and two-day schedule |
| Sponsorship Prospectus | [Webpage](https://blockfuselabs.github.io/python-agentic-ai-workshop-2027/) / [PDF](for-sponsors/sponsorship-prospectus.pdf) | Sponsor tiers, in-kind partnership options, impact goals, and community standards |

## Curriculum Map

### Day 1: Python Programming Fundamentals (6 Hours)

| Module | Duration | Hands-On | Topic | Lab Directory |
| --- | --- | --- | --- | --- |
| 0.0 | 30 min | 25 min | **Introduction to Python:** variables, strings, conditionals, loops, and functions | [`day1-python-fundamentals/00-introduction-to-python`](day1-python-fundamentals/00-introduction-to-python) |
| 1.1 | 60 min | 40 min | Syntax, strings, lists, dictionaries, and sets | [`day1-python-fundamentals/01-syntax-and-data-structures`](day1-python-fundamentals/01-syntax-and-data-structures) |
| 1.2 | 90 min | 70 min | Control flow, modular functions, and expense tracking | [`day1-python-fundamentals/02-control-flow-and-functions`](day1-python-fundamentals/02-control-flow-and-functions) |
| 1.3 | 90 min | 70 min | Exception handling, tracebacks, and debugging | [`day1-python-fundamentals/03-error-handling-and-debugging`](day1-python-fundamentals/03-error-handling-and-debugging) |
| 1.4 | 90 min | 65 min | JSON parsing and HTTP APIs with offline fallback | [`day1-python-fundamentals/04-working-with-apis`](day1-python-fundamentals/04-working-with-apis) |

### Day 2: Building AI Agents with Python (6 Hours)

| Module | Duration | Hands-On | Topic | Lab Directory |
| --- | --- | --- | --- | --- |
| 2.1 | 90 min | 65 min | LLM APIs, structured prompts, and Mock/Live clients | [`day2-agentic-ai-python/01-llm-apis-in-python`](day2-agentic-ai-python/01-llm-apis-in-python) |
| 2.2 | 90 min | 70 min | Tool calling, input validation, and tool registries | [`day2-agentic-ai-python/02-tools-and-function-calling`](day2-agentic-ai-python/02-tools-and-function-calling) |
| 2.3 | 90 min | 70 min | Bounded Plan-Act-Observe agent execution loops | [`day2-agentic-ai-python/03-agent-workflow`](day2-agentic-ai-python/03-agent-workflow) |
| 2.4 | 90 min | 65 min | Capstone: testing with `pytest` and open-source publishing | [`day2-agentic-ai-python/04-testing-and-github-capstone`](day2-agentic-ai-python/04-testing-and-github-capstone) |

## Quick Start

```bash
git clone https://github.com/blockfuselabs/python-agentic-ai-workshop-2027.git
cd python-agentic-ai-workshop-2027
python3 -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### How Each Module Works

Every lab folder has the same clear layout:

- `README.md`: Learning objectives, step-by-step exercise instructions, and stretch goals.
- `starter/`: Skeleton Python files with clear `TODO` comments for participants to complete.
- `solution/`: Clean, idiomatic reference implementation for instructors and self-checking.
- `tests/`: Automated `pytest` suite that verifies your code.

Run all reference solutions (default mode, verified in CI on Python 3.10 to 3.13):

```bash
pytest
```

Test your own starter code as you work through a lab (works identically on Windows PowerShell, macOS, and Linux):

```bash
pytest --starter day1-python-fundamentals/01-syntax-and-data-structures
```

On macOS and Linux, `WORKSHOP_MODE=starter pytest <module-folder>` is also supported.

### Run the Functional Python AI Agent Example

To see a complete Plan-Act-Observe AI agent connecting an LLM client to validated Python tools (`get_city_weather`, `estimate_workshop_budget`, and `lookup_python_topic`), run:

```bash
# Runs immediately offline using the built-in mock LLM
python day2-agentic-ai-python/03-agent-workflow/solution/live_agent_demo.py

# Or connect any live OpenAI-compatible API (see .env.example)
LLM_API_KEY="your-api-key" python day2-agentic-ai-python/03-agent-workflow/solution/live_agent_demo.py
```

## Workshop Guides

- [Full Hour-by-Hour Schedule](docs/schedule.md)
- [Beginner Setup Guide (Windows, macOS, Linux)](docs/setup-guide.md)
- [Live LLM Environment Template (`.env.example`)](.env.example)
- [Capstone Project & 100-Point Assessment Criteria](day2-agentic-ai-python/04-testing-and-github-capstone/README.md#assessment-criteria)
- [Publishing Your Capstone Project to GitHub](docs/github-publishing-guide.md)
- [Sponsorship Prospectus (`for-sponsors/`)](for-sponsors/README.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)

## Accessibility & Community Reuse

All materials are published openly so educators, student clubs, and Python user groups can reuse or adapt them freely. In-person sessions include live captioning, printed reference workbooks, accessible digital text copies, and mentor support for complete beginners.

## License

- **Source code and tests:** Released under the [MIT License](LICENSE).
- **Curriculum text, slides, and workbook materials:** Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) with attribution to Blockfuse Labs.
