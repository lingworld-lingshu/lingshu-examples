"""The Anthropic Messages format with the same key.

The Anthropic SDK takes the bare domain as its base URL and adds /v1/messages itself.

Usage:
    export LINGSHU_API_KEY=sk-YOUR_KEY
    pip install anthropic
    python python/anthropic_messages.py
"""
import os

from anthropic import Anthropic

client = Anthropic(
    api_key=os.environ["LINGSHU_API_KEY"],
    base_url="https://ai.lingapp.io",
)

message = client.messages.create(
    model=os.environ.get("LINGSHU_MODEL", "flash-std"),
    max_tokens=1024,
    messages=[{"role": "user", "content": "Say hello in three languages."}],
)
# The first content block can be a thinking block, so pick the first text block.
print(next(block.text for block in message.content if block.type == "text"))
