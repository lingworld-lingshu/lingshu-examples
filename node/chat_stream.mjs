// Streaming chat with the OpenAI SDK for Node.js.
//
// Usage:
//   export LINGSHU_API_KEY=sk-YOUR_KEY
//   npm install openai
//   node node/chat_stream.mjs
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.LINGSHU_API_KEY,
  baseURL: "https://ai.lingapp.io/v1",
});

const stream = await client.chat.completions.create({
  model: process.env.LINGSHU_MODEL ?? "flash-std",
  messages: [{ role: "user", content: "Explain server-sent events in two sentences." }],
  stream: true,
  stream_options: { include_usage: true },
});

let usage = null;
for await (const chunk of stream) {
  // With include_usage, the stream ends with usage chunks that have an empty `choices` list.
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
  if (chunk.usage) usage = chunk.usage;
}

if (usage) {
  process.stdout.write(`\n\n[usage] input=${usage.prompt_tokens} output=${usage.completion_tokens}`);
}
process.stdout.write("\n");
