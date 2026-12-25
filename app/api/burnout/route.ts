import { BURNOUT_PROMPT } from "@/lib/prompts";
import { complete, parseJsonReply } from "@/lib/llm";

export async function POST(req: Request) {
  const { answers } = await req.json();

  try {
    const text = await complete({
      system: BURNOUT_PROMPT,
      messages: [{
        role: "user",
        content: `Burnout assessment answers:\n${JSON.stringify(answers, null, 2)}`,
      }],
      maxTokens: 1200,
      json: true,
    });

    const parsed = parseJsonReply(text);
    if (!parsed) return Response.json({ error: "parse_failed" }, { status: 500 });
    return Response.json(parsed);
  } catch (e) {
    console.error("[api/burnout]", e);
    return Response.json({ error: "ai_error" }, { status: 500 });
  }
}
