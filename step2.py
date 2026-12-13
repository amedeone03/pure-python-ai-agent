import os
import time
from openai import OpenAI, APIError

# Initialize the API client
client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=0,
    timeout=20.0
)

# Initialize conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. "
                   "Keep your responses concise and direct."
    }
]

while True:

    # Get user input
    user_input = input("You: ")

    # Exit condition
    if user_input.strip().lower() in ("exit", "quit"):
        break

    if not user_input.strip():
        continue

    # Store user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Start measuring response time
    start = time.perf_counter()
    first_token_time = None
    reply = ""

    try:
        # Send request with streaming enabled
        stream = client.chat.completions.create(
            model="gemini-3.5-flash-lite",
            messages=messages,
            stream=True,
        )

        print("Bot: ", end="", flush=True)

        # Receive and display response chunks
        for chunk in stream:
            if chunk.choices:
                content = chunk.choices[0].delta.content

                if content:
                    if first_token_time is None:
                        first_token_time = time.perf_counter() - start

                    print(content, end="", flush=True)
                    reply += content

        print()

        # Store complete assistant response
        messages.append({
            "role": "assistant",
            "content": reply
        })

        # Calculate response time
        elapsed = time.perf_counter() - start

        if first_token_time is not None:
            print(f"Time to first token: {first_token_time:.2f}s")

        print(f"Total response time: {elapsed:.2f}s")
        print()

    except APIError as error:
        print(f"\nAPI error: {error}")

        # Remove the unsuccessful user message
        messages.pop()