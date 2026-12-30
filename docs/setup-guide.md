# Environment Setup Guide

Follow these steps before Day 1 starts. Mentors will also be available from 08:30 on Day 1 to help anyone who gets stuck.

## 1. Install Python 3.10 or Newer

- **Windows:** Download Python from [python.org/downloads](https://www.python.org/downloads/). On the first installer screen, check the box that says **Add python.exe to PATH** before clicking Install.
- **macOS:** Download the official installer from [python.org/downloads](https://www.python.org/downloads/) or run `brew install python`.
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install -y python3 python3-venv python3-pip git
  ```

Verify your installation in a terminal:

```bash
python3 --version
```

You should see `Python 3.10.x`, `Python 3.11.x`, `Python 3.12.x`, or newer. (On Windows, use `python --version` if `python3` is not mapped.)

## 2. Install Git and a Code Editor

- **Git:** Download from [git-scm.com](https://git-scm.com/downloads) and create a free GitHub account at [github.com](https://github.com) if you do not have one yet.
- **Code Editor:** We recommend [Visual Studio Code](https://code.visualstudio.com/) with Microsoft's official **Python** extension installed.

## 3. Clone This Workshop Repository

```bash
git clone https://github.com/blockfuselabs/python-agentic-ai-workshop-2027.git
cd python-agentic-ai-workshop-2027
```

## 4. Create a Virtual Environment and Install `pytest`

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(If you use Command Prompt instead of PowerShell, activate with `.venv\Scripts\activate.bat`. Once your virtual environment is active, `python` works on Windows, macOS, and Linux.)*

## 5. Verify Everything Works Offline

Run the automated reference test suite:

```bash
pytest
```

When working on your own `starter/` files during a lab, pass the cross-platform `--starter` flag:

```bash
pytest --starter day1-python-fundamentals/01-syntax-and-data-structures
```

If `pytest` passes all reference tests, your laptop is ready for both Day 1 and Day 2. No internet access or paid AI API key is needed to complete any workshop lab.
