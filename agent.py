import os
import json
import subprocess
from pathlib import Path
from openai import OpenAI

# API configuration
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

MODEL = "gemini-3.5-flash-lite"

# Agent workspace
WORKSPACE = Path(__file__).resolve().parent / "workspace"
WORKSPACE.mkdir(exist_ok=True)

# System prompt
SYSTEM_PROMPT = """You are a coding agent running in the user's terminal.
You can list files, read files, write files, and run commands.
Use your tools to complete the user's task, then briefly summarize what you did.
All file operations must be inside the workspace directory.
Use relative file paths.
"""


def resolve_path(path):
    target = (WORKSPACE / path).resolve()

    if not target.is_relative_to(WORKSPACE):
        raise ValueError("Access outside the workspace is not allowed.")

    return target


def list_files(path="."):
    target = resolve_path(path)
    entries = []

    for entry in os.scandir(target):
        entries.append(
            entry.name + ("/" if entry.is_dir() else "")
        )

    return "\n".join(sorted(entries)) or "(empty directory)"


def read_file(path):
    target = resolve_path(path)

    with open(target, "r", encoding="utf-8") as f:
        return f.read()


def write_file(path, content):
    target = resolve_path(path)

    target.parent.mkdir(parents=True, exist_ok=True)

    with open(target, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Saved {path} ({len(content)} characters)"


def run_command(command):
    answer = input(f"Run '{command}'? [y/N] ")

    if answer.strip().lower() != "y":
        return "The user declined to run this command."

    # Avoid passing API keys to subprocesses
    safe_env = {
        "PATH": os.environ.get("PATH", ""),
        "LANG": "en_US.UTF-8",
    }

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=120,
        cwd=WORKSPACE,
        env=safe_env,
    )

    return (
        f"Exit code: {result.returncode}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )