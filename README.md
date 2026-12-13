# Pure Python AI Agent

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/LLM-Gemini-4285F4?logo=google&logoColor=white)
![uv](https://img.shields.io/badge/Package_Manager-uv-5546A3)
![Architecture](https://img.shields.io/badge/Architecture-Pure_Python-374151)
![Version](https://img.shields.io/badge/Version-1.0-green)

A lightweight AI coding agent built from scratch in Python,
without relying on agent orchestration frameworks such as
LangChain or LangGraph.

The project explores the fundamental mechanisms behind modern
AI agents: LLM inference, conversational memory, dynamic tool
calling, autonomous execution and environmental feedback.

## Overview

Unlike a traditional chatbot, this agent can interact with
a local workspace, generate and modify Python code, execute
tests and use execution results to guide subsequent actions.

The objective is to understand agent architectures from first
principles while progressively introducing software engineering,
evaluation and observability practices.

## Features

- LLM integration through the Gemini API
- Conversation history and context management
- Dynamic tool selection using JSON schemas
- Centralized tool registry and execution
- Autonomous multi-step execution loop
- Code generation and feedback-based debugging
- Human-in-the-loop command approval
- Workspace path validation
- Exception handling and iteration limits

## Architecture

```mermaid
flowchart TD
    U[User / CLI] --> M[Main Conversation Loop]
    M --> A[Agent Orchestrator]
    A --> L[Gemini API]
    A <--> H[Conversation History]
    S[Tool Schemas] --> L
    L --> D{Tool requested?}
    D -->|No| R[Final Response]
    D -->|Yes| E[Tool Executor]
    E --> T[Tool Registry]
    T --> F[List Files]
    T --> RF[Read File]
    T --> W[Write File]
    T --> C[Run Command]
    C --> P{Human Approval}
    P -->|Approved| X[Execute Command]
    P -->|Declined| O[Tool Result]
    F --> O
    RF --> O
    W --> O
    X --> O
    O --> H
    O --> A
```

The language model acts as the decision-making component.
Python is responsible for executing the selected tools,
managing state and returning observations to the model.

## Available Tools

| Tool | Description |
|------|-------------|
| `list_files` | Explore workspace directories |
| `read_file` | Inspect existing text files |
| `write_file` | Create or modify source code |
| `run_command` | Execute commands with user approval |

## Tech Stack

- Python 3.14
- Gemini API
- OpenAI-compatible Python SDK
- uv for dependency and environment management
- Python standard library: pathlib, subprocess, json, os
- unittest for generated code verification
- Git and GitHub

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/amedeone03/pure-python-ai-agent.git
cd pure-python-ai-agent
```

### 2. Install dependencies

Install uv if it is not already available.

```bash
uv sync --locked
```

### 3. Configure the API key

Create a Gemini API key through Google AI Studio:

https://aistudio.google.com/app/apikey

Create a local environment file:

```bash
cp .env.example .env
```

Add your API key to `.env`:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

API availability and free-tier quotas depend on your
Google AI Studio project configuration.

### 4. Run the agent

```bash
uv run --env-file .env agent.py
```

## Example Usage

Ask the agent to create a calculator, generate unit tests
and verify the implementation.

```text
You: Create calculator.py with arithmetic functions.
Create unit tests and run them.

[Agent iteration 1]
[Tool] write_file

[Agent iteration 2]
[Tool] write_file

[Agent iteration 3]
[Tool] read_file

[Agent iteration 4]
[Tool] read_file

[Agent iteration 5]
[Tool] run_command

Exit code: 0
Ran 4 tests
OK

[Agent iteration 6]

Agent: Created the calculator and verified that all
tests passed.
```

This is an abbreviated trace from a successful local run.

## Evaluation

The initial implementation was manually evaluated using
component tests and controlled end-to-end experiments.

| Experiment | Result |
|------------|--------|
| Conversation memory | Passed |
| Single-tool execution | Passed |
| Individual tool checks | 5/5 |
| Tool registry checks | 7/7 |
| Calculator generation | Passed |
| Generated calculator unit tests | 4/4 |
| Controlled debugging experiment | Passed |

In the debugging experiment, the agent introduced a
deliberate multiplication bug, observed a failed unit test,
corrected the implementation and verified that all tests
passed without modifying the test file.

| Experiment | LLM requests | Tool calls |
|------------|-------------:|-----------:|
| Calculator generation | 6 | 5 |
| Controlled bug correction | 6 | 5 |

These results demonstrate initial functionality rather
than general reliability across arbitrary coding tasks.

## Testing

Run the manual component checks:

```bash
uv run --env-file .env test_tools.py
uv run --env-file .env test_registry.py
```

Run test_tools.py first because it creates the example
file used by the registry checks.

The command execution check requires manual approval.

## Project Structure

```text
pure-python-ai-agent/
├── agent.py            # Main coding agent
├── step1.py            # Basic LLM communication
├── step2.py            # Conversational memory
├── step3.py            # Single-tool agent
├── test_tools.py       # Manual tool checks
├── test_registry.py    # Registry and executor checks
├── notes.txt           # Tool-calling example
├── workspace/          # Local agent-generated files
├── .env.example        # Environment variable template
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

## Security and Limitations

This project is an educational prototype, not a fully
sandboxed production coding agent.

- File tools validate paths against a dedicated workspace.
- Shell commands require explicit user approval.
- Commands still execute with operating-system permissions.
- Generated code must be reviewed before execution.
- File writes can overwrite existing workspace files.
- Conversation memory is currently stored in RAM.
- Each task has a maximum of 15 LLM iterations.
- API latency and quotas depend on the model provider.

## Roadmap

### V1 — Agent Fundamentals

- [x] LLM communication
- [x] Conversational memory
- [x] Function calling
- [x] Tool registry
- [x] Autonomous execution loop
- [x] Controlled debugging
- [x] Human-in-the-loop command approval

### V2 — Observability and Evaluation

- [ ] Structured execution traces
- [ ] Token usage and latency monitoring
- [ ] Persistent execution logs
- [ ] Automated agent benchmark suite
- [ ] Task success and tool efficiency metrics

### V3 — Architecture and Reliability

- [ ] Modular Python architecture
- [ ] Multiple LLM providers
- [ ] Persistent memory
- [ ] Improved execution isolation
- [ ] Automated tests and CI/CD
- [ ] Agent architecture comparison

## Acknowledgements

The initial implementation was inspired by the
[Building AI Agents in Pure Python - Beginner Course](https://www.youtube.com/watch?v=c9AnqCeyxbI)
by Tech With Tim.

The project extends the initial tutorial with Gemini
integration, workspace restrictions, centralized tool
execution, manual validation and an independent
development roadmap.

## Author

**Amedeo Bozzoli**

[GitHub](https://github.com/amedeone03)