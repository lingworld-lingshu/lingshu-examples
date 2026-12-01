"""Function calling (tools) in the OpenAI format.

The model asks for `get_weather`, we run it locally, then send the result back.

Usage:
    export LINGSHU_API_KEY=sk-YOUR_KEY
    python python/tool_calling.py
"""
import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["LINGSHU_API_KEY"],
    base_url="https://ai.lingapp.io/v1",
)
MODEL = os.environ.get("LINGSHU_MODEL", "flash-std")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City name, e.g. Hanoi"}},
                "required": ["city"],
            },
        },
    }
]


def get_weather(city: str) -> dict:
    # A stand-in for a real weather lookup.
    return {"city": city, "temperature_c": 24, "condition": "cloudy"}


messages = [{"role": "user", "content": "What is the weather in Hanoi right now?"}]
first = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
reply = first.choices[0].message

if not reply.tool_calls:
    print(reply.content)
else:
    messages.append(reply)
    for call in reply.tool_calls:
        args = json.loads(call.function.arguments)
        result = get_weather(**args)
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
    final = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    print(final.choices[0].message.content)
