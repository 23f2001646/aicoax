import { CBT_PROMPT } from "@/lib/prompts";
import { complete, parseJsonReply } from "@/lib/llm";

export async function POST(req: Request) {
  const { situation, thought, emotion } = await req.json();

  try {
    const text = await complete({
      system: CBT_PROMPT,
      messages: [{
        role: "user",
        content: `Situation: ${situation}\nAutomatic thought: ${thought}\nEmotion felt: ${emotion}`,
      }],
      maxTokens: 1000,
      json: true,
    });

    const parsed = parseJsonReply(text);
    if (!parsed) return Response.json({ error: "parse_failed" }, { status: 500 });
    return Response.json(parsed);
  } catch (e) {
    console.error("[api/cbt]", e);
    return Response.json({ error: "ai_error" }, { status: 500 });
  }
}
