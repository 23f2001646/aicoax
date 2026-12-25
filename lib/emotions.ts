/**
 * Single source of truth for Maya's emotion vocabulary.
 *
 * Framework-free on purpose: this module is imported by a client component
 * (components/MayaAvatar.tsx), a client page (app/friend/page.tsx) and a
 * server route handler (app/api/friend/route.ts). Keep it free of React and
 * of any browser or Node built-in so all three can share it.
 *
 * Adding an emotion = add one entry to EMOTIONS below, drop the matching
 * <name>.mp4 into public/maya/, and bump CACHE_NAME in MayaAvatar.tsx.
 * The prompt tag list and the stream parser both derive from this array.
 */

/** Ordered vocabulary. Order drives the clip preload order and the prompt listing. */
export const EMOTIONS = [
  "neutral",
  "happy",
  "sad",
  "excited",
  "coaxing",
  "thinking",
  "blush",
  "crying",
  "laughing",
  "angry",
  "hug",
] as const;

export type Emotion = (typeof EMOTIONS)[number];

/**
 * How each tag is described to the model. Edited as prompt copy — the keys are
 * type-checked against EMOTIONS, so a new emotion will not compile until it has
 * a description here.
 */
export const EMOTION_PROMPT_DESCRIPTIONS: Record<Emotion, string> = {
  neutral:  "Normal conversation, listening",
  happy:    "Warm, positive, smiling",
  sad:      "Deeply empathetic, comforting, consoling",
  excited:  "Super hyped, thrilled, celebratory",
  coaxing:  "Motivating, determined, encouraging",
  thinking: "Curious, thoughtful, pondering",
  blush:    "Sweet, touched, a little flustered",
  crying:   "Heartbroken with them, deeply moved",
  laughing: "Genuinely laughing, something is hilarious",
  angry:    "Righteous anger on their behalf (\"ugh that person was SO wrong\")",
  hug:      "Wordless comfort — you'd pull them into a hug right now",
};

/** The bullet list injected into the system prompt, e.g. "- [happy]    : Warm, positive, smiling". */
export function emotionTagList(): string {
  const width = Math.max(...EMOTIONS.map(e => e.length));
  return EMOTIONS
    .map(e => `- [${e}]${" ".repeat(width - e.length)} : ${EMOTION_PROMPT_DESCRIPTIONS[e]}`)
    .join("\n");
}

/**
 * Matches the leading [emotion] tag Maya prefixes every reply with.
 * Built fresh per call because .exec/.match on a shared regex with /g is stateful.
 */
export function emotionTagPattern(): RegExp {
  return new RegExp(`^\\[(${EMOTIONS.join("|")})\\]\\s*`, "i");
}

/**
 * Remove every [emotion] tag from text meant for display or speech.
 *
 * The prompt asks for exactly one tag at the start, and hosted models comply,
 * but smaller local models sprinkle extra tags mid-reply. Those used to reach
 * the UI verbatim, because the parser only strips a leading tag. Use
 * emotionTagPattern() to read the emotion, and this to render the words.
 */
export function stripEmotionTags(text: string): string {
  return text.replace(new RegExp(`\\[(${EMOTIONS.join("|")})\\]\\s*`, "gi"), "").trimStart();
}

/** Narrowing helper for values arriving from the model or from persisted state. */
export function isEmotion(value: unknown): value is Emotion {
  return typeof value === "string" && (EMOTIONS as readonly string[]).includes(value.toLowerCase());
}
