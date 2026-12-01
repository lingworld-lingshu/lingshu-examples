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
});

for await (const chunk of stream) {
  // The last chunk carries token usage and has an empty `choices` list.
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
process.stdout.write("\n");
