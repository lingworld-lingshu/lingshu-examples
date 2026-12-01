# Ling World Lingshu API examples

Runnable examples for the Ling World Lingshu API ([ai.lingapp.io](https://ai.lingapp.io/en/)): one key for DeepSeek, GLM, Kimi and MiniMax models, in the OpenAI and Anthropic formats.

灵世界灵枢（ai.lingapp.io）接口的示例代码，[中文说明见下方](#中文说明)。

## Quick start

1. Sign up at [ai.lingapp.io](https://ai.lingapp.io/en/) and create a key in the console.
2. Put the key in an environment variable.
3. Run an example.

```bash
export LINGSHU_API_KEY=sk-YOUR_KEY
pip install -r requirements.txt
python python/chat_stream.py
```

Never commit your key. The examples read it from the environment.

## Endpoints

| Format | Base URL | Auth header |
| --- | --- | --- |
| OpenAI | `https://ai.lingapp.io/v1` | `Authorization: Bearer sk-...` |
| Anthropic | `https://ai.lingapp.io` | `x-api-key: sk-...` |

## Examples

| File | What it shows |
| --- | --- |
| [`python/chat_stream.py`](python/chat_stream.py) | Streaming chat with the OpenAI SDK |
| [`python/tool_calling.py`](python/tool_calling.py) | Function calling |
| [`python/vision.py`](python/vision.py) | Image input |
| [`python/anthropic_messages.py`](python/anthropic_messages.py) | The Anthropic SDK with the same key |
| [`python/image_generate.py`](python/image_generate.py) | Image generation with `lingshu-image` |
| [`node/chat_stream.mjs`](node/chat_stream.mjs) | Streaming chat in Node.js |
| [`curl/chat.sh`](curl/chat.sh) | A plain HTTP request |
| [`claude-code/README.md`](claude-code/README.md) | Environment variables for Claude Code |

The chat examples use the `flash-std` model. Set `LINGSHU_MODEL` to try another one:

```bash
LINGSHU_MODEL=kimi python python/chat_stream.py
```

## Models and prices

Model IDs, context lengths and prices are on the [models page](https://ai.lingapp.io/en/models) and the [pricing page](https://ai.lingapp.io/en/pricing). `GET /v1/models` lists what your key can use.

## Errors

| Status | Meaning | What to do |
| --- | --- | --- |
| 401 | Missing, wrong or disabled key | Check the key in the console |
| 402 / 403 | Balance too low, or the key cannot use that model | Top up, or check the model ID |
| 429 | Too many requests | Wait for the seconds in `Retry-After` |
| 500 / 502 / 503 | Temporary failure, not billed | Retry with exponential backoff |

More in the [API docs](https://ai.lingapp.io/en/docs) and the [FAQ](https://ai.lingapp.io/en/faq).

## 中文说明

这里是灵世界灵枢（ai.lingapp.io）接口的示例代码：一把密钥调用 DeepSeek、GLM、Kimi、MiniMax，兼容 OpenAI 与 Anthropic 两种格式。

- 接口地址：`https://ai.lingapp.io/v1`（Anthropic 格式填 `https://ai.lingapp.io`）
- 密钥：注册后在控制台创建，放进环境变量 `LINGSHU_API_KEY`，不要写进代码或提交到仓库
- 文档：[ai.lingapp.io/docs](https://ai.lingapp.io/docs)，常见问题：[ai.lingapp.io/faq](https://ai.lingapp.io/faq)

## Support

Telegram [@lingshijie01](https://t.me/lingshijie01).

This repository is maintained by the Ling World Lingshu team. The examples are released under the [MIT license](LICENSE).
