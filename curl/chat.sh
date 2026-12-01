#!/usr/bin/env bash
# A plain HTTP request to the chat endpoint.
#
# Usage:
#   export LINGSHU_API_KEY=sk-YOUR_KEY
#   bash curl/chat.sh
set -euo pipefail

curl -sS https://ai.lingapp.io/v1/chat/completions \
  -H "Authorization: Bearer ${LINGSHU_API_KEY:?Set LINGSHU_API_KEY first}" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "flash-std",
    "messages": [{"role": "user", "content": "Say hello in three languages."}]
  }'
echo
