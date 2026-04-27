"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { useApp } from "@/components/AppProviders";
import { uKey } from "@/lib/auth";

interface MoodEntry { date: string; mood: number; note?: string; }
interface Report {
  summary: string;
  trend: "improving" | "stable" | "declining" | "mixed";
  trendNote: string;
  topEmotions: string[];
  strengths: string[];
  challenges: string[];
  suggestions: string[];
  affirmation: string;
}

const MOOD_EMOJIS = ["😞","😔","😐","🙂","😊","😄"];
const TREND_STYLES = {
  improving: { color: "text-green-400", icon: "📈", label: "Improving" },
  stable:    { color: "text-blue-400",  icon: "➡️", label: "Stable" },
  declining: { color: "text-red-400",   icon: "📉", label: "Needs attention" },
  mixed:     { color: "text-yellow-400",icon: "〰️", label: "Mixed" },
};

export default function ReportPage() {
  const { user } = useApp();
  const router = useRouter();
  const [moods, setMoods]       = useState<MoodEntry[]>([]);
  const [report, setReport]     = useState<Report | null>(null);
  const [loading, setLoading]   = useState(false);
  const [checkin, setCheckin]   = useState<number | null>(null);
  const [note, setNote]         = useState("");
  const [todayDone, setTodayDone] = useState(false);

  useEffect(() => {
    if (!user) return;
    const raw = localStorage.getItem(uKey(user.id, "moods"));
    const data: MoodEntry[] = raw ? JSON.parse(raw) : [];
    setMoods(data);
    const today = new Date().toISOString().slice(0, 10);
    setTodayDone(data.some(m => m.date === today));
  }, [user]);

  function saveMood() {
    if (!user || checkin === null) return;
    const today = new Date().toISOString().slice(0, 10);
    const entry: MoodEntry = { date: today, mood: checkin, note };
    const updated = [...moods.filter(m => m.date !== today), entry]
      .sort((a, b) => a.date.localeCompare(b.date));
    localStorage.setItem(uKey(user!.id, "moods"), JSON.stringify(updated));
    setMoods(updated);
    setTodayDone(true);
    setCheckin(null);
    setNote("");
  }

  async function generateReport() {
    setLoading(true);
    const last14 = moods.slice(-14);
    const sessionCount = user ? parseInt(localStorage.getItem(uKey(user.id, "sessionCount")) ?? "0") : 0;
    try {
      const res = await fetch("/api/report", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ moods: last14, sessions: { thisWeek: sessionCount } }),
      });
      const data = await res.json();
      setReport(data);
    } finally {
      setLoading(false);
    }
  }

  const last7 = moods.slice(-7);
  const avgMood = last7.length ? (last7.reduce((s, m) => s + m.mood, 0) / last7.length).toFixed(1) : null;

  return (
    <div className="min-h-screen bg-slate-950 px-4 py-8">
      <div className="max-w-lg mx-auto space-y-6">

        {/* Header */}
        <div className="flex items-center gap-3">
          <button onClick={() => router.back()} className="text-slate-400 hover:text-white text-xl transition-colors">←</button>
          <h1 className="text-xl font-semibold text-white flex-1">Mental Health Report</h1>
        </div>

        {/* Daily Check-in */}
        <div className="bg-slate-900 rounded-2xl p-5 border border-slate-800">
          <p className="text-white font-medium mb-1">Daily Check-in</p>
          {todayDone ? (
            <p className="text-teal-400 text-sm">✓ Done for today — see you tomorrow!</p>
          ) : (
            <div className="space-y-3">
              <p className="text-slate-400 text-sm">How are you feeling today?</p>
              <div className="flex gap-2 justify-between">
                {MOOD_EMOJIS.map((emoji, i) => (
                  <button
                    key={i}
                    onClick={() => setCheckin(i)}
                    className={`flex-1 aspect-square rounded-xl text-2xl flex items-center justify-center border-2 transition-all ${
                      checkin === i ? "border-teal-500 scale-110" : "border-slate-700 bg-slate-800"
                    }`}
                  >
                    {emoji}
                  </button>
                ))}
              </div>
              {checkin !== null && (
                <>
                  <input
                    type="text"
                    placeholder="Optional note..."
                    value={note}
                    onChange={e => setNote(e.target.value)}
                    className="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-2 text-white placeholder-slate-500 text-sm focus:outline-none focus:border-teal-500"
                  />
                  <button
                    onClick={saveMood}
                    className="w-full bg-teal-600 hover:bg-teal-500 text-white rounded-xl py-2 text-sm font-medium transition-colors"
                  >
                    Save
                  </button>
                </>
              )}
            </div>
          )}
        </div>

        {/* Mood history strip */}
        {moods.length > 0 && (
          <div className="bg-slate-900 rounded-2xl p-5 border border-slate-800">
            <div className="flex items-center justify-between mb-3">
              <p className="text-white font-medium">Last 7 days</p>
              {avgMood && <p className="text-slate-400 text-sm">Avg mood: {avgMood}/5</p>}
            </div>
            <div className="flex gap-1 items-end h-16">
              {Array.from({ length: 7 }).map((_, i) => {
                const date = new Date();
                date.setDate(date.getDate() - (6 - i));
                const d = date.toISOString().slice(0, 10);
                const entry = moods.find(m => m.date === d);
                const h = entry ? Math.max(8, (entry.mood / 5) * 56) : 4;
                return (
                  <div key={d} className="flex-1 flex flex-col items-center gap-1" title={entry?.note ?? d}>
                    <div
                      className={`w-full rounded-t transition-all ${entry ? "bg-teal-500" : "bg-slate-700"}`}
                      style={{ height: h }}
                    />
                    <span className="text-slate-600 text-xs">{date.toLocaleDateString("en", { weekday: "narrow" })}</span>
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Generate report */}
        <button
          onClick={generateReport}
          disabled={loading || moods.length === 0}
          className="w-full bg-purple-700 hover:bg-purple-600 disabled:opacity-50 text-white rounded-2xl py-4 font-medium transition-colors"
        >
          {loading ? (
            <span className="flex items-center justify-center gap-2">
              <div className="w-4 h-4 rounded-full border-2 border-white border-t-transparent animate-spin" />
              Generating AI Report...
            </span>
          ) : moods.length === 0 ? "Add check-ins to generate a report" : "✨ Generate AI Wellbeing Report"}
        </button>

        {/* Report card */}
        {report && (
          <div className="bg-slate-900 rounded-2xl p-5 border border-slate-800 space-y-5">
            <div>
              <div className={`flex items-center gap-2 mb-2 ${TREND_STYLES[report.trend].color}`}>
                <span>{TREND_STYLES[report.trend].icon}</span>
                <span className="font-medium">{TREND_STYLES[report.trend].label}</span>
              </div>
              <p className="text-white text-sm leading-relaxed">{report.summary}</p>
              <p className="text-slate-400 text-xs mt-2">{report.trendNote}</p>
            </div>

            {report.topEmotions?.length > 0 && (
              <div>
                <p className="text-slate-400 text-xs uppercase tracking-wider mb-2">Top emotions this week</p>
                <div className="flex flex-wrap gap-2">
                  {report.topEmotions.map(e => (
                    <span key={e} className="bg-slate-800 text-slate-300 text-xs px-3 py-1 rounded-full">{e}</span>
                  ))}
                </div>
              </div>
            )}

            {report.strengths?.length > 0 && (
              <div>
                <p className="text-slate-400 text-xs uppercase tracking-wider mb-2">Your strengths</p>
                {report.strengths.map((s, i) => (
                  <p key={i} className="text-green-400 text-sm">✓ {s}</p>
                ))}
              </div>
            )}

            {report.challenges?.length > 0 && (
              <div>
                <p className="text-slate-400 text-xs uppercase tracking-wider mb-2">Areas to focus</p>
                {report.challenges.map((c, i) => (
                  <p key={i} className="text-yellow-400 text-sm">◦ {c}</p>
                ))}
              </div>
            )}

            {report.suggestions?.length > 0 && (
              <div>
                <p className="text-slate-400 text-xs uppercase tracking-wider mb-2">Suggestions for you</p>
                <div className="space-y-2">
                  {report.suggestions.map((s, i) => (
                    <div key={i} className="bg-slate-800 rounded-xl p-3 text-slate-300 text-sm">{s}</div>
                  ))}
                </div>
              </div>
            )}

            <div className="bg-teal-900/30 border border-teal-800/40 rounded-xl p-4">
              <p className="text-teal-300 text-sm italic">"{report.affirmation}"</p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
