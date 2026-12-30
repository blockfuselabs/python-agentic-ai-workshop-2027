# Publishing Your Capstone Project on GitHub

By the end of Module 2.4 on Day 2, every participant publishes their working Python AI Study Assistant project to their own public GitHub repository. Follow this checklist with a mentor if needed.

## 1. Prepare Your Project Folder

Copy your completed `starter/study_assistant.py` and `tests/test_study_assistant.py` into a fresh folder named `my-python-study-agent`:

```bash
mkdir my-python-study-agent
cd my-python-study-agent
```

`test_study_assistant.py` automatically detects when `study_assistant.py` sits right beside it in a standalone repository, so `pytest` works immediately with zero edits.

Make sure your folder includes these five files:

1. `study_assistant.py` (your completed Python study assistant agent and tools)
2. `test_study_assistant.py` (copied from `day2-agentic-ai-python/04-testing-and-github-capstone/tests/test_study_assistant.py`)
3. `requirements.txt` containing:
   ```text
   pytest>=8.0.0,<9.0.0
   ```
4. `.gitignore` containing:
   ```gitignore
   .venv/
   __pycache__/
   *.pyc
   .pytest_cache/
   .env
   study_tasks.json
   ```
5. `README.md` describing what your agent does, how to install it, how to run it, and how to run `pytest`.

## 2. Check That Never-Commit Rules Are Clean

Before initializing Git, double-check that you have **not** put any API keys, passwords, or `.env` files into your folder. Always use environment variables such as `LLM_API_KEY` instead of hardcoding keys in Python files.

## 3. Run Your Tests One Last Time

```bash
pytest
```

Confirm every test shows `PASSED`.

## 4. Initialize Git and Commit

```bash
git init -b main
git add .
git status
git commit -m "Initial commit: Python study assistant agent with pytest suite"
```

## 5. Push to GitHub

1. Open [github.com/new](https://github.com/new).
2. Name the repository `my-python-study-agent` and set it to **Public**.
3. Leave "Add a README file" unchecked because you already created one locally.
4. Click **Create repository**, then run the push commands GitHub displays:

```bash
git remote add origin https://github.com/<your-username>/my-python-study-agent.git
git push -u origin main
```

## 6. Share Your Link

Open `https://github.com/<your-username>/my-python-study-agent` in your browser to verify your `README.md` renders cleanly. You now have a real, tested open-source Python project on your GitHub profile!
