# Claude Code

Ling World Lingshu also speaks the Anthropic Messages format, so Claude Code can use it.

Set two environment variables, then start Claude Code and choose a Lingshu model ID such as `flash-std`:

```bash
export ANTHROPIC_BASE_URL=https://ai.lingapp.io
export ANTHROPIC_AUTH_TOKEN=sk-YOUR_KEY
claude --model flash-std
```

Use the bare domain as the base URL. The client adds `/v1/messages` itself.

Model IDs are listed at https://ai.lingapp.io/en/models, or call `GET /v1/models` with your key.
