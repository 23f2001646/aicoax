/**
 * Provider-agnostic LLM access for the API routes.
 *
 * Three backends:
 *   - "ollama"    → local Ollama native /api/chat, thinking disabled.
 *   - "anthropic" → the hosted Claude API via @anthropic-ai/sdk.
 *   - "openai"    → any OpenAI-compatible host (Groq, Together, OpenRouter,
 *                   DeepInfra, Ollama Cloud, OpenAI). Use this in production:
 *                   "ollama" points at localhost, which does not exist inside
 *                   a serverless function.
 *
 * Why Ollama's NATIVE endpoint and not its Anthropic-compatible /v1/messages:
 * reasoning models such as qwen3 emit a `thinking` content block first and
 * there is no way to switch that off over the compatible endpoint, so the
 * reasoning eats the max_tokens budget and lands in content[0] where callers
 * expect text. The native endpoint takes `think: false`, which removes both
 * problems. Models that have no thinking mode reject that field, so the first
 * request transparently retries without it (see `thinkUnsupported`).
 *
 * Configure with env vars (see .env.local):
 *   LLM_PROVIDER     ollama | anthropic          (default: ollama)
 *   OLLAMA_BASE_URL  default http://localhost:11434
 *   OLLAMA_MODEL     default qwen3:8b
 *   OPENAI_BASE_URL  default https://api.groq.com/openai/v1
 *   OPENAI_MODEL     default openai/gpt-oss-20b
 *   OPENAI_API_KEY   required when LLM_PROVIDER=openai
 *   ANTHROPIC_API_KEY / ANTHROPIC_MODEL          (only for provider=anthropic)
 */

import Anthropic from "@anthropic-ai/sdk";

export type Role = "user" | "assistant";
export interface ChatMessage {
  role: Role;
  content: string;
}

export interface LLMRequest {
  /** System prompt. Sent as a leading system message on Ollama, as `system` on Anthropic. */
  system?: string;
  messages: ChatMessage[];
  maxTokens: number;
  /** Ask the backend to constrain output to valid JSON. Ollama enforces it; Anthropic is prompt-led. */
  json?: boolean;
  temperature?: number;
}

type Provider = "ollama" | "anthropic" | "openai";

const PROVIDER = (process.env.LLM_PROVIDER ?? "ollama").toLowerCase() as Provider;
const OLLAMA_BASE_URL = (process.env.OLLAMA_BASE_URL ?? "http://localhost:11434").replace(/\/$/, "");
const OLLAMA_MODEL = process.env.OLLAMA_MODEL ?? "qwen3:8b";
const ANTHROPIC_MODEL = process.env.ANTHROPIC_MODEL ?? "claude-sonnet-4-6";
const OPENAI_BASE_URL = (process.env.OPENAI_BASE_URL ?? "https://api.groq.com/openai/v1").replace(/\/$/, "");
const OPENAI_MODEL = process.env.OPENAI_MODEL ?? "openai/gpt-oss-20b";

export function activeProvider(): Provider {
  if (PROVIDER === "anthropic") return "anthropic";
  if (PROVIDER === "openai") return "openai";
  return "ollama";
}

/* ─── Ollama ──────────────────────────────────────────────── */

/** Set once a model has rejected `think`, so later calls skip it. */
let thinkUnsupported = false;

function ollamaBody(req: LLMRequest, stream: boolean, withThink: boolean) {
  const messages = req.system
    ? [{ role: "system", content: req.system }, ...req.messages]
    : req.messages;

  return JSON.stringify({
    model: OLLAMA_MODEL,
    messages,
    stream,
    ...(withThink ? { think: false } : {}),
    ...(req.json ? { format: "json" } : {}),
    options: {
      num_predict: req.maxTokens,
      ...(req.temperature !== undefined ? { temperature: req.temperature } : {}),
    },
  });
}

async function ollamaFetch(req: LLMRequest, stream: boolean): Promise<Response> {
  const attempt = (withThink: boolean) =>
    fetch(`${OLLAMA_BASE_URL}/api/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: ollamaBody(req, stream, withThink),
    });

  let res = await attempt(!thinkUnsupported);

  // Models without a thinking mode reject the field — retry once without it.
  if (!res.ok && !thinkUnsupported) {
    const detail = await res.text().catch(() => "");
    if (/think/i.test(detail)) {
      thinkUnsupported = true;
      res = await attempt(false);
    } else {
      throw new Error(`Ollama ${res.status}: ${detail.slice(0, 300)}`);
    }
  }

  if (!res.ok) {
    const detail = await res.text().catch(() => "");
    throw new Error(`Ollama ${res.status}: ${detail.slice(0, 300)}`);
  }
  return res;
}

/** Ollama streams NDJSON: one JSON object per line, text in .message.content. */
function ollamaTextStream(res: Response): ReadableStream<Uint8Array> {
  const encoder = new TextEncoder();
  const decoder = new TextDecoder();

  return new ReadableStream({
    async start(controller) {
      const reader = res.body?.getReader();
      if (!reader) { controller.close(); return; }

      let buffer = "";
      try {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });

          // Keep the trailing partial line in the buffer.
          const lines = buffer.split("\n");
          buffer = lines.pop() ?? "";

          for (const line of lines) {
            if (!line.trim()) continue;
            let chunk: { message?: { content?: string }; error?: string };
            try { chunk = JSON.parse(line); } catch { continue; }
            if (chunk.error) throw new Error(chunk.error);
            const text = chunk.message?.content;
            if (text) controller.enqueue(encoder.encode(text));
          }
        }
        if (buffer.trim()) {
          try {
            const tail = JSON.parse(buffer) as { message?: { content?: string } };
            if (tail.message?.content) controller.enqueue(encoder.encode(tail.message.content));
          } catch { /* partial trailing line — nothing usable */ }
        }
        controller.close();
      } catch (err) {
        controller.error(err);
      }
    },
  });
}

/* ─── Anthropic ───────────────────────────────────────────── */

function anthropic() {
  return new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });
}

/** Concatenate only the text blocks — skips `thinking` blocks by design. */
function anthropicText(content: Anthropic.ContentBlock[]): string {
  return content
    .filter((b): b is Anthropic.TextBlock => b.type === "text")
    .map(b => b.text)
    .join("");
}

/* ─── OpenAI-compatible ───────────────────────────────────── */

/**
 * Covers every host that speaks the OpenAI chat-completions dialect: Groq,
 * Together, OpenRouter, DeepInfra, Ollama Cloud, and OpenAI itself. Only the
 * base URL and model change between them.
 *
 * This is the provider to use in production. The "ollama" provider targets a
 * machine-local daemon, so it cannot work from a serverless deployment — there
 * is no localhost:11434 inside a Vercel function.
 */
/** Set once a host has rejected `reasoning_format`, so later calls skip it. */
let reasoningFormatUnsupported = false;

function openaiBody(req: LLMRequest, stream: boolean, withReasoningFormat: boolean) {
  const messages = req.system
    ? [{ role: "system", content: req.system }, ...req.messages]
    : req.messages;

  return JSON.stringify({
    model: OPENAI_MODEL,
    messages,
    stream,
    max_tokens: req.maxTokens,
    ...(req.temperature !== undefined ? { temperature: req.temperature } : {}),
    ...(req.json ? { response_format: { type: "json_object" } } : {}),
    // Groq's equivalent of Ollama's `think: false`. Every text model Groq
    // now serves is a reasoning model, so without this the chain of thought
    // is billed, eats max_tokens, and on `raw` lands in the reply itself —
    // Maya musing about the user in front of the user.
    ...(withReasoningFormat ? { reasoning_format: "hidden" } : {}),
  });
}

async function openaiFetch(req: LLMRequest, stream: boolean): Promise<Response> {
  const key = process.env.OPENAI_API_KEY;
  if (!key) throw new Error("OPENAI_API_KEY is not set");

  const attempt = (withReasoningFormat: boolean) =>
    fetch(`${OPENAI_BASE_URL}/chat/completions`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${key}`,
      },
      body: openaiBody(req, stream, withReasoningFormat),
    });

  let res = await attempt(!reasoningFormatUnsupported);

  // reasoning_format is a Groq extension. Hosts that do not know it reject
  // the request, so fall back once and remember — the same shape as the
  // `think` retry on the Ollama path.
  if (!res.ok && !reasoningFormatUnsupported) {
    const detail = await res.text().catch(() => "");
    if (/reasoning/i.test(detail)) {
      reasoningFormatUnsupported = true;
      res = await attempt(false);
    } else {
      // Surface the provider's own message; it names the real cause (bad key,
      // unknown model, rate limit) far better than the status code alone.
      throw new Error(`${OPENAI_BASE_URL} ${res.status}: ${detail.slice(0, 300)}`);
    }
  }

  if (!res.ok) {
    const detail = await res.text().catch(() => "");
    throw new Error(`${OPENAI_BASE_URL} ${res.status}: ${detail.slice(0, 300)}`);
  }
  return res;
}

/**
 * Last line of defence. With reasoning_format "raw" — which some hosts force
 * under JSON mode — the chain of thought arrives inside <think> tags in the
 * content itself. Nothing downstream should ever see it.
 */
function stripThinkTags(text: string): string {
  return text.replace(/<think>[\s\S]*?<\/think>\s*/gi, "");
}

/** Server-sent events: `data: {json}` per line, ending with `data: [DONE]`. */
function openaiTextStream(res: Response): ReadableStream<Uint8Array> {
  const encoder = new TextEncoder();
  const decoder = new TextDecoder();

  return new ReadableStream({
    async start(controller) {
      const reader = res.body?.getReader();
      if (!reader) { controller.close(); return; }

      let buffer = "";
      let pending = "";
      try {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });

          // Keep the trailing partial line for the next read.
          const lines = buffer.split("\n");
          buffer = lines.pop() ?? "";

          for (const line of lines) {
            const trimmed = line.trim();
            if (!trimmed.startsWith("data:")) continue;
            const payload = trimmed.slice(5).trim();
            if (payload === "[DONE]") continue;

            let chunk: { choices?: { delta?: { content?: string } }[] };
            try { chunk = JSON.parse(payload); } catch { continue; }
            const text = chunk.choices?.[0]?.delta?.content;
            if (!text) continue;

            // A <think> block can straddle deltas, so hold text back from the
            // opening tag until the closing one arrives rather than testing
            // each delta on its own.
            pending += text;
            if (pending.includes("<think>") && !pending.includes("</think>")) continue;
            const clean = stripThinkTags(pending);
            pending = "";
            if (clean) controller.enqueue(encoder.encode(clean));
          }
        }
        const tail = stripThinkTags(pending);
        if (tail) controller.enqueue(encoder.encode(tail));
        controller.close();
      } catch (err) {
        controller.error(err);
      }
    },
  });
}

/* ─── Public API ──────────────────────────────────────────── */

/**
 * One-shot completion. Returns the assistant's text with any reasoning blocks
 * already stripped, so callers never have to inspect content[0].
 */
export async function complete(req: LLMRequest): Promise<string> {
  if (activeProvider() === "anthropic") {
    const msg = await anthropic().messages.create({
      model: ANTHROPIC_MODEL,
      max_tokens: req.maxTokens,
      ...(req.system ? { system: req.system } : {}),
      ...(req.temperature !== undefined ? { temperature: req.temperature } : {}),
      messages: req.messages,
    });
    return anthropicText(msg.content);
  }

  if (activeProvider() === "openai") {
    const res = await openaiFetch(req, false);
    const data = (await res.json()) as {
      choices?: { message?: { content?: string } }[];
    };
    return stripThinkTags(data.choices?.[0]?.message?.content ?? "");
  }

  const res = await ollamaFetch(req, false);
  const data = (await res.json()) as { message?: { content?: string }; error?: string };
  if (data.error) throw new Error(data.error);
  return data.message?.content ?? "";
}

/**
 * Streaming completion as a plain-text byte stream, ready to hand straight back
 * in a Response. Reasoning deltas are never emitted.
 */
export async function streamText(req: LLMRequest): Promise<ReadableStream<Uint8Array>> {
  if (activeProvider() === "anthropic") {
    const stream = await anthropic().messages.stream({
      model: ANTHROPIC_MODEL,
      max_tokens: req.maxTokens,
      ...(req.system ? { system: req.system } : {}),
      ...(req.temperature !== undefined ? { temperature: req.temperature } : {}),
      messages: req.messages,
    });

    const encoder = new TextEncoder();
    return new ReadableStream({
      async start(controller) {
        try {
          for await (const chunk of stream) {
            if (chunk.type === "content_block_delta" && chunk.delta.type === "text_delta") {
              controller.enqueue(encoder.encode(chunk.delta.text));
            }
          }
          controller.close();
        } catch (err) {
          controller.error(err);
        }
      },
    });
  }

  if (activeProvider() === "openai") {
    return openaiTextStream(await openaiFetch(req, true));
  }

  return ollamaTextStream(await ollamaFetch(req, true));
}

/** Standard headers for the streaming routes. */
export const TEXT_STREAM_HEADERS = {
  "Content-Type": "text/plain; charset=utf-8",
  "Cache-Control": "no-store",
} as const;

/**
 * Pull the first JSON object out of a model reply. `format: "json"` makes this
 * near-redundant on Ollama, but hosted models still wrap output in code fences.
 */
export function parseJsonReply<T>(text: string): T | null {
  const fenced = text.replace(/```json\s*/gi, "").replace(/```/g, "").trim();
  const match = fenced.match(/\{[\s\S]*\}/);
  if (!match) return null;
  try {
    return JSON.parse(match[0]) as T;
  } catch {
    return null;
  }
}
