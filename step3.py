import os
import json
from pathlib import Path
from openai import OpenAI

# Initialize the API client
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


# Define the actual Python tool
def read_file(path):
    allowed_file = Path(__file__).resolve().parent / "notes.txt"

    if path != "notes.txt" or allowed_file.is_symlink():
        return "Error: Only notes.txt can be accessed."

    return allowed_file.read_text(encoding="utf-8")


# Describe the available tools to the LLM
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file and return its contents.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path of the file to read"
                    }
                },
                "required": ["path"],
            },
        },
    },
]


# Initial user request
messages = [
    {
        "role": "user",
        "content": "What is inside notes.txt? Summarize it in one line."
    },
]


# Agent loop
while True:

    # Send messages and available tools to the LLM
    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=messages,
        tools=TOOL_SCHEMAS,
    )

    # Extract and store the complete assistant message
    message = response.choices[0].message
    messages.append(message.model_dump(exclude_none=True))

    # If there are no tool calls, the model has finished
    if not message.tool_calls:
        print("Bot:", message.content)
        break

    # Execute the requested tools
    for tool_call in message.tool_calls:

        # Convert JSON arguments into a Python dictionary
        args = json.loads(tool_call.function.arguments)

        print(f"Model wants to run: {tool_call.function.name}({args})")

        # Execute the Python function
        if tool_call.function.name == "read_file":
            result = read_file(**args)
        else:
            result = "Error: Unknown tool."

        # Return the tool result to the LLM
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result,
        })