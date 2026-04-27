import Anthropic from "@anthropic-ai/sdk";
import { NextRequest, NextResponse } from "next/server";

const client = new Anthropic();

export async function POST(req: NextRequest) {
  const { moods, sessions } = await req.json();

  const prompt = `You are a compassionate mental health analyst. Given a user's mood log and chat session history, generate a warm, insightful wellbeing report.

Mood log (last 14 days):
${JSON.stringify(moods, null, 2)}

Session count by week: ${JSON.stringify(sessions)}

Output valid JSON with this exact shape:
{
  "summary": "2-3 sentence warm overview of overall mental wellbeing",
  "trend": "improving | stable | declining | mixed",
  "trendNote": "1 sentence explaining the trend",
  "topEmotions": ["emotion1", "emotion2", "emotion3"],
  "strengths": ["string", "string"],
  "challenges": ["string", "string"],
  "suggestions": ["actionable string", "actionable string", "actionable string"],
  "affirmation": "one warm, personal closing affirmation sentence"
}`;

  try {
    const msg = await client.messages.create({
      model: "claude-haiku-4-5",
      max_tokens: 600,
      messages: [{ role: "user", content: prompt }],
    });

    const text = (msg.content[0] as { type: string; text: string }).text;
    const match = text.match(/\{[\s\S]*\}/);
    if (!match) return NextResponse.json({ error: "parse error" }, { status: 500 });
    return NextResponse.json(JSON.parse(match[0]));
  } catch (e) {
    console.error(e);
    return NextResponse.json({ error: "AI error" }, { status: 500 });
  }
}
