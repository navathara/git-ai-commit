# git-ai-commit

A lightweight CLI tool that reads your staged `git diff` and uses Google's Gemini API to generate clean, single-line Conventional Commit messages (`feat:`, `fix:`, `docs:`, `refactor:`).

## How It Works

```mermaid
flowchart LR
    A["git add ."] --> B["commit.py"]
    B -->|Reads git diff --cached| C["Gemini 3.5 Flash-Lite"]
    C -->|Suggests commit message| D{"Confirm Y/n"}
    D -->|Yes| E["git commit -m"]
```

## Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/navathara/git-ai-commit.git
cd git-ai-commit
python -m venv venv
venv\Scripts\activate  # On Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

### 2. Set Your API Key
Get a free API key from [Google AI Studio](https://google.com) and set it in your environment:

**Windows (CMD):**
```cmd
set GEMINI_API_KEY=your_api_key_here
```

**Mac/Linux:**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

### 3. Usage
Stage your changes as usual and run the script:
```bash
git add .
python commit.py
```

## Example Output
```text
Analyzing staged changes...

Suggested Commit:
  feat: add CLI script to generate conventional commit messages using Gemini

Commit with this message? [Y/n]: y
[main (root-commit) a1b2c3d] feat: add CLI script to generate conventional commit messages using Gemini
```
