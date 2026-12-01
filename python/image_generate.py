"""Image generation with the `lingshu-image` model.

Each successful image is billed (see https://ai.lingapp.io/en/pricing).
The API returns base64 by default; this script saves it with the right
extension for the image format it receives (currently WebP).
Do not call /v1/chat/completions for this model.

Usage:
    export LINGSHU_API_KEY=sk-YOUR_KEY
    python python/image_generate.py
"""
import base64
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.environ["LINGSHU_API_KEY"],
    base_url="https://ai.lingapp.io/v1",
)

result = client.images.generate(
    model="lingshu-image",
    prompt="An orange cat sitting by a window in sunlight, photorealistic",
    size="1024x1024",
    response_format="b64_json",
)

image = base64.b64decode(result.data[0].b64_json)

# Pick the file extension from the image header instead of assuming a format.
if image[:8] == b"\x89PNG\r\n\x1a\n":
    extension = "png"
elif image[:3] == b"\xff\xd8\xff":
    extension = "jpg"
else:
    extension = "webp"

filename = f"output.{extension}"
with open(filename, "wb") as f:
    f.write(image)
print(f"saved {filename}")
