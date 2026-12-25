import { COMPANION_PROMPT } from "@/lib/prompts";
import { streamText, TEXT_STREAM_HEADERS } from "@/lib/llm";

export async function POST(req: Request) {
  const { messages } = await req.json();

  const stream = await streamText({
    system: COMPANION_PROMPT,
    messages,
    maxTokens: 600,
  });

  return new Response(stream, { headers: TEXT_STREAM_HEADERS });
}
