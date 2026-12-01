"""Streaming chat with the OpenAI SDK.

Usage:
    export LINGSHU_API_KEY=sk-YOUR_KEY
    python python/chat_stream.py
"""
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["LINGSHU_API_KEY"],
    base_url="https://ai.lingapp.io/v1",
)

stream = client.chat.completions.create(
    model=os.environ.get("LINGSHU_MODEL", "flash-std"),
    messages=[{"role": "user", "content": "Explain server-sent events in two sentences."}],
    stream=True,
    stream_options={"include_usage": True},
)

for chunk in stream:
    # With include_usage, the last chunk carries token usage and has an empty `choices` list.
    if chunk.choices:
        print(chunk.choices[0].delta.content or "", end="", flush=True)
    elif chunk.usage:
        print(f"\n\n[usage] input={chunk.usage.prompt_tokens} output={chunk.usage.completion_tokens}")
