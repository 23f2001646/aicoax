import { streamText, TEXT_STREAM_HEADERS } from "@/lib/llm";



const JOURNAL_PROMPT = `You are a compassionate journaling guide. The user has written a journal entry about their feelings and experiences.

Provide a warm, insightful reflection that:
1. Validates what they're feeling (never dismisses)
2. Gently names any patterns or themes you notice
3. Asks one meaningful question to help them go deeper
4. Offers one small, concrete next step if appropriate

Keep it short: 3-4 sentences max. Warm, human, non-clinical.`;

export async function POST(req: Request) {
  const { entry } = await req.json();

  const stream = await streamText({
    system: JOURNAL_PROMPT,
    messages: [{ role: "user", content: entry }],
    maxTokens: 300,
  });

  return new Response(stream, { headers: TEXT_STREAM_HEADERS });
}
