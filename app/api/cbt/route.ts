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
      // JSON mode fails hard, not softly: if generation runs out of budget
      // mid-object the host rejects the whole response rather than returning
      // partial text, so the route throws instead of reporting a parse error.
      // The cap only bounds output and billing is on tokens produced, so it
      // is set clear of the largest observed response rather than tuned near
      // it. Note that a 500 here is far more often a rate limit than a
      // truncation — check the provider's limits page before changing this.
      maxTokens: 6000,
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
