from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, run_tool
from utilities.utilities import log
import os

load_dotenv(override=True)

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

messages = []

MAX_STEPS = 5

messages.append(
    {
        "role": "system",
        "content": "Act like a very smart agent and respond always under 100 words"
    }
)

while True:
    user_input = input("\nUser:")

    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # chained tool calling
    for step in range(MAX_STEPS):
        res = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS,
        )
        
        mssg = res.choices[0].message

        if not mssg.tool_calls:
            break

        log(f"Step {step+1}: model requested {len(mssg.tool_calls)}")

        # Keep the assistant's tool-call message in the conversation, then
        # return one tool result for every call it requested.
        messages.append(mssg)

        for tool_call in mssg.tool_calls:
            result = run_tool(tool_call)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })

    else:
        # ran out of steps: model never gave the final answer
        fallback = "Sorry, I could not finish this within the step limit."
        messages.append({
            "role": "assistant",
            "content": fallback
        })
        print(f"Assistant: {fallback}")
        continue


    messages.append({
        "role": "assistant",
        "content": mssg.content,
    })

    print(f"Assistant: {mssg.content or ""}")


