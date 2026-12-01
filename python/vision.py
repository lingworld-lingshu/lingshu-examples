"""Image input in the OpenAI format.

Sends a local image as a base64 data URL. Use a model that is marked as
vision-capable on https://ai.lingapp.io/en/models (for example flash-std).

Usage:
    export LINGSHU_API_KEY=sk-YOUR_KEY
    python python/vision.py path/to/photo.jpg
"""
import base64
import mimetypes
import os
import sys

from openai import OpenAI

if len(sys.argv) != 2:
    sys.exit("usage: python python/vision.py path/to/image")

path = sys.argv[1]
mime = mimetypes.guess_type(path)[0] or "image/jpeg"
with open(path, "rb") as f:
    data_url = f"data:{mime};base64,{base64.b64encode(f.read()).decode()}"

client = OpenAI(
    api_key=os.environ["LINGSHU_API_KEY"],
    base_url="https://ai.lingapp.io/v1",
)

response = client.chat.completions.create(
    model=os.environ.get("LINGSHU_MODEL", "flash-std"),
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe this image in one sentence."},
                {"type": "image_url", "image_url": {"url": data_url}},
            ],
        }
    ],
)
print(response.choices[0].message.content)
