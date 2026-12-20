import os
import subprocess
import sys
from google import genai


def get_staged_diff():
    result = subprocess.run(
        ["git", "diff", "--cached"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace"
    )
    return result.stdout.strip()


def generate_commit_message(diff):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    prompt = (
        "Write a concise, single-line Conventional Commit message (e.g., feat:, fix:, docs:, refactor:) "
        "for the following git diff. Return ONLY the commit message without quotes or markdown:\n\n"
        f"{diff[:6000]}"
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text.strip()


def main():
    diff = get_staged_diff()
    if not diff:
        print("No staged changes found. Run 'git add <files>' first.")
        sys.exit(0)

    print("Analyzing staged changes...")
    message = generate_commit_message(diff)
    print(f"\nSuggested Commit:\n  {message}\n")

    choice = input("Commit with this message? [Y/n]: ").strip().lower()
    if choice in ("", "y", "yes"):
        subprocess.run(["git", "commit", "-m", message])
    else:
        print("Commit aborted.")


if __name__ == "__main__":
    main()
