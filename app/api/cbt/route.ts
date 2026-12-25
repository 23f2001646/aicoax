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
      // JSON mode fails hard, not softly: if the model runs out of budget
      // mid-object the host rejects the whole response rather than returning
      // partial text, so the route throws instead of reporting a parse error.
      // Output length varies run to run, so any budget near the typical size
      // fails intermittently on identical input. The cap only bounds output
      // and billing is on tokens produced, so it is set far clear of the
      // margin rather than tuned close to it.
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
