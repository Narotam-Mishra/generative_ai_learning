
import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, run_tool
from types import SimpleNamespace

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[{ "role": "user", "content": "What is weather of Pune and Bangalore also tell which city has chilled weather?"}],
    tools=TOOLS,
    stream=True,
)

# Stream any text response as it arrives. Tool calls are assembled below because
# their names and arguments can be split across multiple chunks.
print("Assistant: ", end="", flush=True)
calls = {}

for chunk in stream:
    if not chunk.choices:
        continue

    delta = chunk.choices[0].delta
    if delta.content:
        print(delta.content, end="", flush=True)

    for tc in (delta.tool_calls or []):
        obj = calls.setdefault(
            tc.index,
            SimpleNamespace(id=None, function=SimpleNamespace(name="", arguments="")),
        )
        if tc.id:
            obj.id = tc.id

        if tc.function and tc.function.name:
            obj.function.name = tc.function.name

        if tc.function and tc.function.arguments:
            obj.function.arguments += tc.function.arguments

print()  # End the assistant response line, including when it was empty.

calls_list = []
for key in sorted(calls):
    calls_list.append(calls[key])
    tool_call = calls[key]
    print(f"Tool requested: {tool_call.function.name}")
    print(f"Arguments: {tool_call.function.arguments or '{}'}")

    result = run_tool(tool_call)
    print(f"Tool result: {result}")

if not calls_list:
    print("No tool calls were requested.")
