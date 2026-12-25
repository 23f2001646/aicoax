"""
AiCoax — Pitch Deck v3  (WHITE THEME — bold readable text)
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

W, H = Inches(13.33), Inches(7.5)
prs = Presentation()
prs.slide_width  = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]

HERE  = os.path.dirname(__file__)
SS    = os.path.join(HERE, "screenshots")
AV    = os.path.join(HERE, "avatars")

MAYA_IMG     = os.path.join(SS, "maya.png")
HOME_IMG     = os.path.join(SS, "home.png")
CHAT_IMG     = os.path.join(SS, "chat.png")
SETTINGS_IMG = os.path.join(SS, "setting.png")
BREATHE_IMG  = os.path.join(SS, "breathe.png")

# ── White-theme palette ──────────────────────────────────────
BG          = RGBColor(0xFF, 0xFF, 0xFF)   # pure white
BG2         = RGBColor(0xF5, 0xF0, 0xFA)   # lavender-white
CARD        = RGBColor(0xF0, 0xEB, 0xF7)   # soft card
CARD2       = RGBColor(0xE8, 0xE0, 0xF5)   # slightly deeper card
HERO_BG     = RGBColor(0x1A, 0x05, 0x2E)   # deep plum (hero/section bgs only)
HERO_BG2    = RGBColor(0x2E, 0x07, 0x50)

INK         = RGBColor(0x12, 0x03, 0x22)   # near-black for body text
HEADING     = RGBColor(0x0D, 0x01, 0x1E)   # darkest for headings
SUB         = RGBColor(0x3A, 0x18, 0x5C)   # dark purple for sub-headings
MUTED       = RGBColor(0x6B, 0x4A, 0x90)   # muted purple

PINK        = RGBColor(0xBE, 0x18, 0x5D)   # vivid pink — readable on white
PINK_LIGHT  = RGBColor(0xF9, 0xC8, 0xE2)   # light pink for fills
TEAL        = RGBColor(0x0D, 0x94, 0x84)   # darker teal — readable on white
TEAL_LIGHT  = RGBColor(0xC8, 0xF0, 0xEB)   # teal fill
PURPLE      = RGBColor(0x6D, 0x28, 0xD9)   # vivid purple
PURPLE_LIGHT= RGBColor(0xED, 0xE9, 0xFE)   # lavender fill
GOLD        = RGBColor(0xB4, 0x5A, 0x09)   # amber — readable on white
GOLD_LIGHT  = RGBColor(0xFE, 0xF0, 0xC8)
RED         = RGBColor(0xC0, 0x1A, 0x1A)
RED_LIGHT   = RGBColor(0xFE, 0xE2, 0xE2)
GREEN       = RGBColor(0x06, 0x6C, 0x4F)
GREEN_LIGHT = RGBColor(0xD1, 0xFA, 0xE5)

BORDER      = RGBColor(0xD1, 0xC4, 0xE9)   # soft purple border
BORDER2     = RGBColor(0xA8, 0x8E, 0xD4)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
BLACK       = RGBColor(0x00, 0x00, 0x00)

# ── Helpers ──────────────────────────────────────────────────
def new_slide():
    return prs.slides.add_slide(BLANK)

def solid_bg(s, color):
    f = s.background.fill; f.solid(); f.fore_color.rgb = color

def rect(s, x, y, w, h, fill, border=None, bw=1.0):
    sh = s.shapes.add_shape(1, x, y, w, h)
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if border: sh.line.color.rgb = border; sh.line.width = Pt(bw)
    else: sh.line.fill.background()
    return sh

def rr(s, x, y, w, h, fill, border=None, bw=1.0, adj=0.04):
    sh = s.shapes.add_shape(5, x, y, w, h)
    sh.adjustments[0] = adj
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if border: sh.line.color.rgb = border; sh.line.width = Pt(bw)
    else: sh.line.fill.background()
    return sh

def oval(s, x, y, w, h, fill):
    sh = s.shapes.add_shape(9, x, y, w, h)
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.fill.background(); return sh

def txt(s, text, x, y, w, h, size=14, bold=False, italic=False,
        color=HEADING, align=PP_ALIGN.LEFT, font="Calibri"):
    if not text: return
    tb = s.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold
    r.font.italic = italic; r.font.color.rgb = color
    r.font.name = font; return tb

def pill(s, x, y, w, h, fill, text, tcolor=WHITE, border=None, tsize=12, bold=True):
    sh = s.shapes.add_shape(5, x, y, w, h)
    sh.adjustments[0] = 0.5
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if border: sh.line.color.rgb = border; sh.line.width = Pt(1.0)
    else: sh.line.fill.background()
    tf = sh.text_frame; tf.text = text
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.runs[0]; r.font.size = Pt(tsize); r.font.color.rgb = tcolor
    r.font.bold = bold; r.font.name = "Calibri"

def accent_bar(s, x, y, w=Inches(0.6), color=PINK):
    sh = s.shapes.add_shape(1, x, y, w, Inches(0.055))
    sh.fill.solid(); sh.fill.fore_color.rgb = color
    sh.line.fill.background()

def section_tag(s, text, x, y, color=PINK):
    txt(s, text, x, y, Inches(10), Inches(0.38), size=11,
        bold=True, color=color, font="Calibri")

def screenshot_frame(s, img_path, x, y, w, h, label=None):
    # shadow
    sh = s.shapes.add_shape(5, x+Inches(0.07), y+Inches(0.07), w, h)
    sh.adjustments[0] = 0.04
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(0xCC,0xBB,0xDD)
    sh.line.fill.background()
    # frame
    rr(s, x, y, w, h, WHITE, BORDER2, bw=1.5)
    if os.path.exists(img_path):
        try: s.shapes.add_picture(img_path, x+Inches(0.04), y+Inches(0.04),
                                  w-Inches(0.08), h-Inches(0.08))
        except: pass
    if label:
        txt(s, label, x, y+h+Inches(0.06), w, Inches(0.35),
            size=10, color=MUTED, align=PP_ALIGN.CENTER)

def stat_card(s, x, y, w, h, num, lbl, accent=PINK, bg=CARD):
    rr(s, x, y, w, h, bg, accent, bw=1.5)
    st = s.shapes.add_shape(1, x, y+Inches(0.18), Inches(0.06), h-Inches(0.36))
    st.fill.solid(); st.fill.fore_color.rgb = accent; st.line.fill.background()
    txt(s, num, x+Inches(0.25), y+Inches(0.1), Inches(2), Inches(0.75),
        size=36, bold=True, color=accent, font="Calibri")
    txt(s, lbl, x+Inches(0.25), y+Inches(0.82), w-Inches(0.4), h-Inches(0.95),
        size=12, color=INK, font="Calibri")

# ═══════════════════════════════════════════════════════════════
# SLIDE 1 · HERO
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)

# Left deep plum panel
rect(s, 0, 0, Inches(7.0), H, HERO_BG)
# Soft gradient feel — lighter strip on right edge of panel
rect(s, Inches(6.4), 0, Inches(0.6), H, RGBColor(0x28,0x08,0x48))

# Maya image on right
pic_fn = lambda p, x, y, w=None, h=None: (
    s.shapes.add_picture(p, x, y, width=w, height=h)
    if (w and not h) else (
    s.shapes.add_picture(p, x, y, height=h)
    if h else s.shapes.add_picture(p, x, y))
) if os.path.exists(p) else None

if os.path.exists(MAYA_IMG):
    try: s.shapes.add_picture(MAYA_IMG, Inches(5.9), 0, height=H)
    except: pass

txt(s, "AiCoax", Inches(0.6), Inches(0.4), Inches(4), Inches(0.65),
    size=20, bold=True, color=WHITE, font="Calibri")

txt(s, "AI  ·  MENTAL WELLNESS  ·  COMPANION",
    Inches(0.62), Inches(1.35), Inches(7), Inches(0.42),
    size=11, color=RGBColor(0xF9,0xA8,0xD4), font="Calibri")
accent_bar(s, Inches(0.62), Inches(1.82), Inches(0.65), RGBColor(0xF9,0xA8,0xD4))

txt(s, "From chatbot\nto companion —\nMeet Maya.",
    Inches(0.56), Inches(1.9), Inches(6.8), Inches(3.2),
    size=54, bold=True, color=WHITE, font="Calibri")

txt(s, "AI that doesn't just respond — it understands,\nremembers, and genuinely cares about you.",
    Inches(0.62), Inches(5.25), Inches(6.4), Inches(0.95),
    size=15, color=RGBColor(0xE8,0xD8,0xF4), font="Calibri")

pill(s, Inches(0.62), Inches(6.32), Inches(2.35), Inches(0.6),
     PINK, "✦  Talk to Maya", tsize=14)
pill(s, Inches(3.12), Inches(6.32), Inches(1.95), Inches(0.6),
     RGBColor(0x2A,0x08,0x48), "Free · Always Here",
     border=RGBColor(0x88,0x44,0xBB), tsize=13, bold=False)

txt(s, "↑  Maya, your feelings companion",
    Inches(9.3), Inches(6.55), Inches(4), Inches(0.5),
    size=10, color=MUTED, font="Calibri")

# ═══════════════════════════════════════════════════════════════
# SLIDE 2 · THE PROBLEM
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "THE PROBLEM", Inches(0.62), Inches(0.28), RGBColor(0xF9,0xA8,0xD4))
accent_bar(s, Inches(0.62), Inches(0.68), Inches(0.6), RGBColor(0xF9,0xA8,0xD4))
txt(s, "There aren't enough therapists.",
    Inches(0.58), Inches(0.76), Inches(13), Inches(1.0),
    size=40, bold=True, color=WHITE, font="Calibri")

# Problem quote box
rr(s, Inches(0.52), Inches(1.9), Inches(7.8), Inches(2.08), PINK_LIGHT, PINK, bw=1.5)
st = s.shapes.add_shape(1, Inches(0.52), Inches(2.08), Inches(0.07), Inches(1.72))
st.fill.solid(); st.fill.fore_color.rgb = PINK; st.line.fill.background()
txt(s, "Stigma prevents people from seeking help. Quality care is gatekept by "
       "insurance, geography, and language. Many people suffer without understanding "
       "what's happening to them — and never get the support they deserve.",
    Inches(0.78), Inches(1.98), Inches(7.3), Inches(1.9),
    size=14, color=INK, italic=True, font="Calibri")

# Stats
for i, (num, lbl, acc, bg) in enumerate([
    ("1 in 5",  "Indians have a mental health\ncondition — 80% never seek help",  PINK,    PINK_LIGHT),
    ("₹2,500+", "Average therapy session cost\n— unaffordable for most",           PURPLE,  PURPLE_LIGHT),
    ("6 weeks", "Average wait for a therapist\n— far too long",                    TEAL,    TEAL_LIGHT),
]):
    stat_card(s, Inches(8.65), Inches(1.9) + i * Inches(1.85),
              Inches(4.5), Inches(1.68), num, lbl, acc, bg)

# Example pills
txt(s, "What AiCoax helps with:", Inches(0.55), Inches(4.18),
    Inches(8), Inches(0.4), size=12, bold=True, color=SUB)
examples = ["Evidence-based support", "Mental health literacy",
            "Burnout prevention", "Peer support", "Know when to get help"]
ex_x = Inches(0.55)
for ex in examples:
    pw = Inches(0.175) * len(ex) * 0.52 + Inches(0.45)
    pill(s, ex_x, Inches(4.65), pw, Inches(0.48),
         PURPLE_LIGHT, ex, tcolor=PURPLE, border=PURPLE, tsize=11, bold=True)
    ex_x += pw + Inches(0.12)

# Key ethical question
rr(s, Inches(0.52), Inches(5.38), Inches(12.4), Inches(1.72), GOLD_LIGHT, GOLD, bw=1.5)
txt(s, "Key ethical question:",
    Inches(0.72), Inches(5.5), Inches(4), Inches(0.42),
    size=12, bold=True, color=GOLD)
txt(s, "What can AI therapy do — and what can it absolutely not replace?",
    Inches(0.72), Inches(5.94), Inches(11.8), Inches(0.95),
    size=15, bold=True, color=INK, font="Calibri")

# ═══════════════════════════════════════════════════════════════
# SLIDE 3 · MAYA EVOLUTION
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "THE MAYA DIFFERENCE", Inches(0.62), Inches(0.28), RGBColor(0xF9,0xA8,0xD4))
accent_bar(s, Inches(0.62), Inches(0.68), Inches(0.6), RGBColor(0xF9,0xA8,0xD4))
txt(s, "Not a chatbot. A feelings companion.",
    Inches(0.56), Inches(0.76), Inches(13), Inches(1.0),
    size=38, bold=True, color=WHITE, font="Calibri")

stages = [
    ("Stage 1", "Chatbot",
     "Keyword-triggered replies.\nRigid flows. No memory.\nYou adapt to it.",
     MUTED, CARD, BORDER),
    ("Stage 2", "AI Assistant",
     "Understands natural language.\nAnswers questions.\nStill transactional.",
     PURPLE, PURPLE_LIGHT, PURPLE),
    ("Stage 3 — Maya", "Feelings Companion",
     "Reads your emotional state.\nRemembers your story.\nShows up with empathy.",
     PINK, PINK_LIGHT, PINK),
]
for i, (stage, name, desc, acc, bg, bd) in enumerate(stages):
    x = Inches(0.48) + i * Inches(4.28)
    rr(s, x, Inches(1.9), Inches(4.08), Inches(2.85), bg, bd, bw=1.5)
    gl = s.shapes.add_shape(1, x, Inches(1.9), Inches(4.08), Inches(0.06))
    gl.fill.solid(); gl.fill.fore_color.rgb = acc; gl.line.fill.background()
    txt(s, stage, x+Inches(0.22), Inches(2.04), Inches(3.6), Inches(0.38),
        size=11, bold=True, color=acc)
    txt(s, name, x+Inches(0.22), Inches(2.42), Inches(3.6), Inches(0.6),
        size=20, bold=True, color=HEADING)
    txt(s, desc, x+Inches(0.22), Inches(3.06), Inches(3.62), Inches(1.5),
        size=13, color=INK)
    if i < 2:
        txt(s, "→", x+Inches(4.08)+Inches(0.04), Inches(3.0),
            Inches(0.22), Inches(0.55),
            size=24, bold=True, color=PINK, align=PP_ALIGN.CENTER)

txt(s, "What makes Maya different:", Inches(0.52), Inches(5.02),
    Inches(6), Inches(0.4), size=13, bold=True, color=SUB)
caps = [
    ("💜", "Detects distress in tone, not just words"),
    ("🧠", "Remembers your story across sessions"),
    ("🎙️", "Voice mode — speak naturally"),
    ("🌍", "16+ languages including Hindi"),
    ("🤗", "Tone: Gentle · Direct · Fun · Motivational"),
]
for i, (ic, lb) in enumerate(caps):
    cx = Inches(0.48) + i * Inches(2.56)
    rr(s, cx, Inches(5.52), Inches(2.46), Inches(0.9), CARD, BORDER, bw=1.0)
    txt(s, ic + "  " + lb, cx+Inches(0.14), Inches(5.59), Inches(2.3), Inches(0.75),
        size=11, color=INK)

# ═══════════════════════════════════════════════════════════════
# SLIDE 4 · MAYA CHAT
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG2)

screenshot_frame(s, CHAT_IMG, Inches(0.38), Inches(0.28), Inches(7.5), Inches(6.95), "Maya Chat")

rect(s, Inches(8.1), 0, Inches(5.23), H, BG)
section_tag(s, "INSIDE THE CONVERSATION", Inches(8.28), Inches(0.3), PINK)
accent_bar(s, Inches(8.28), Inches(0.72), Inches(0.6), PINK)
txt(s, "She actually\nunderstands you.",
    Inches(8.25), Inches(0.82), Inches(4.8), Inches(1.85),
    size=36, bold=True, color=HEADING, font="Calibri")
txt(s, "Maya reads between the lines — detecting emotion, "
       "not just keywords. Every reply is warm, contextual, "
       "and remembers what you've shared before.",
    Inches(8.25), Inches(2.8), Inches(4.8), Inches(1.05),
    size=13, color=INK)

feats = [
    ("💜", "Detects distress, anxiety & burnout signals", PINK_LIGHT, PINK),
    ("🎙️", "Voice call mode — hands-free conversation",  PURPLE_LIGHT, PURPLE),
    ("⚡", "Powered by Claude Sonnet — frontier AI",      TEAL_LIGHT,   TEAL),
    ("🧠", "Persistent memory across all sessions",       CARD,         SUB),
    ("🌍", "Hindi, Tamil, Bengali + 13 more languages",  GOLD_LIGHT,   GOLD),
]
for i, (ic, lb, bg, acc) in enumerate(feats):
    rr(s, Inches(8.25), Inches(4.02) + i * Inches(0.6),
       Inches(4.75), Inches(0.52), bg, acc, bw=1.0)
    txt(s, ic + "  " + lb, Inches(8.45), Inches(4.07) + i * Inches(0.6),
        Inches(4.5), Inches(0.42), size=12, color=INK)

# ═══════════════════════════════════════════════════════════════
# SLIDE 5 · HOME + BREATHE
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(5.6), H, BG2)

section_tag(s, "THE EXPERIENCE", Inches(0.62), Inches(0.3), PINK)
accent_bar(s, Inches(0.62), Inches(0.72), Inches(0.6), PINK)
txt(s, "A home that\nfeels like warmth.",
    Inches(0.58), Inches(0.82), Inches(5.0), Inches(1.75),
    size=36, bold=True, color=HEADING, font="Calibri")
txt(s, "Calm by design. Maya greets you by name, the breathing "
       "tool grounds you in seconds.",
    Inches(0.58), Inches(2.65), Inches(5.0), Inches(0.95),
    size=13, color=INK)

for i, (ic, chip, acc, bg) in enumerate([
    ("🌸", "Personalised greeting",  PINK,   PINK_LIGHT),
    ("🫁", "Guided breathing",       TEAL,   TEAL_LIGHT),
    ("📊", "Daily mood check-in",    PURPLE, PURPLE_LIGHT),
    ("🎨", "6 beautiful themes",     GOLD,   GOLD_LIGHT),
]):
    rr(s, Inches(0.58), Inches(3.78) + i * Inches(0.62),
       Inches(4.68), Inches(0.54), bg, acc, bw=1.0)
    txt(s, ic + "  " + chip, Inches(0.78), Inches(3.84) + i * Inches(0.62),
        Inches(4.3), Inches(0.42), size=13, bold=True, color=INK)

screenshot_frame(s, HOME_IMG,    Inches(5.55),  Inches(0.22), Inches(3.75), Inches(7.06), "Home Screen")
screenshot_frame(s, BREATHE_IMG, Inches(9.42),  Inches(0.22), Inches(3.75), Inches(7.06), "Breathe")

# ═══════════════════════════════════════════════════════════════
# SLIDE 6 · TESTIMONIALS
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "WHAT PEOPLE SAY", Inches(0.62), Inches(0.28), RGBColor(0xF9,0xA8,0xD4))
accent_bar(s, Inches(0.62), Inches(0.68), Inches(0.6), RGBColor(0xF9,0xA8,0xD4))
txt(s, "Real voices. Real change.",
    Inches(0.56), Inches(0.76), Inches(13), Inches(1.0),
    size=42, bold=True, color=WHITE, font="Calibri")

testimonials = [
    ("Riya, 22 · Engineering student",
     "I used to spiral into anxiety at 2am with nobody to talk to. "
     "Maya doesn't judge, doesn't get tired. She helped me recognise "
     "I was burning out before it broke me. I got help in time.",
     "💜", PINK, PINK_LIGHT),
    ("Arjun, 28 · Software Engineer",
     "I didn't believe in 'talking to an AI'. But after a few sessions, "
     "Maya was tracking mood patterns I hadn't noticed myself. She suggested "
     "I speak to a therapist. I did. It helped.",
     "🧠", PURPLE, PURPLE_LIGHT),
    ("Priya, 35 · Working mother",
     "Therapy in India is expensive and the stigma is real. Maya speaks "
     "my language — literally. The voice mode means I can talk while "
     "cooking without feeling watched or judged.",
     "🌸", TEAL, TEAL_LIGHT),
]
for i, (name, quote, emoji, acc, bg) in enumerate(testimonials):
    x = Inches(0.42) + i * Inches(4.3)
    y = Inches(1.95)
    rr(s, x, y, Inches(4.12), Inches(4.42), bg, acc, bw=1.5)
    gl = s.shapes.add_shape(1, x, y, Inches(4.12), Inches(0.06))
    gl.fill.solid(); gl.fill.fore_color.rgb = acc; gl.line.fill.background()
    txt(s, "❝", x+Inches(0.2), y+Inches(0.12), Inches(0.6), Inches(0.6),
        size=30, color=acc)
    txt(s, quote, x+Inches(0.2), y+Inches(0.72), Inches(3.72), Inches(2.45),
        size=12, color=INK, italic=True)
    sh = s.shapes.add_shape(1, x+Inches(0.2), y+Inches(3.28), Inches(1.0), Inches(0.04))
    sh.fill.solid(); sh.fill.fore_color.rgb = acc; sh.line.fill.background()
    txt(s, emoji + "  " + name, x+Inches(0.2), y+Inches(3.44), Inches(3.72), Inches(0.52),
        size=12, bold=True, color=acc)

txt(s, "★★★★★  Rated 4.9 / 5 by beta users",
    Inches(0.52), Inches(6.58), Inches(8), Inches(0.45),
    size=13, bold=True, color=GOLD)

# ═══════════════════════════════════════════════════════════════
# SLIDE 7 · WHAT AI CAN DO
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "AI IN MENTAL HEALTH — WHAT IT CAN DO", Inches(0.62), Inches(0.28),
            RGBColor(0x6E,0xE7,0xB7))
accent_bar(s, Inches(0.62), Inches(0.68), Inches(0.6), RGBColor(0x6E,0xE7,0xB7))
txt(s, "Evidence-based AI support that actually works.",
    Inches(0.56), Inches(0.76), Inches(13), Inches(1.0),
    size=36, bold=True, color=WHITE, font="Calibri")

use_cases = [
    ("📚", "Mental Health Literacy",
     "Maya teaches you to name what you feel. Recognise anxiety, burnout, "
     "grief — understand what's happening before you spiral.",
     PINK, PINK_LIGHT),
    ("🛡️", "Burnout Prevention",
     "Track work stress patterns weekly. Maya flags early warning signs "
     "and walks you through evidence-based recovery strategies.",
     PURPLE, PURPLE_LIGHT),
    ("🧘", "Evidence-Based Coping",
     "CBT-informed techniques: breathing, thought reframing, gratitude "
     "journaling — clinically validated, beautifully delivered.",
     TEAL, TEAL_LIGHT),
    ("👥", "Peer Support Facilitation",
     "Anonymous group rooms for Anxiety, Burnout, Students, Work Stress. "
     "Maya moderates — safe without a human moderator 24/7.",
     PINK, PINK_LIGHT),
    ("🔗", "Recognising When To Get Real Help",
     "Maya detects when someone needs a professional and connects them "
     "to iCall, YourDOST, MindPeers — directly from the app.",
     GOLD, GOLD_LIGHT),
    ("📊", "Mood & Trigger Tracking",
     "Day-of-week patterns, mood-habit correlations, exportable reports "
     "you can share with your therapist on day one.",
     PURPLE, PURPLE_LIGHT),
]
cw, ch = Inches(4.08), Inches(1.82)
gx, gy = Inches(0.48), Inches(1.88)
gp = Inches(0.14)
for i, (ic, nm, dc, acc, bg) in enumerate(use_cases):
    col, row = i % 3, i // 3
    x = gx + col * (cw + gp)
    y = gy + row * (ch + gp)
    rr(s, x, y, cw, ch, bg, acc, bw=1.5)
    gl = s.shapes.add_shape(1, x, y, cw, Inches(0.06))
    gl.fill.solid(); gl.fill.fore_color.rgb = acc; gl.line.fill.background()
    txt(s, ic + "  " + nm, x+Inches(0.18), y+Inches(0.14), cw-Inches(0.25), Inches(0.48),
        size=14, bold=True, color=HEADING)
    txt(s, dc, x+Inches(0.18), y+Inches(0.65), cw-Inches(0.28), ch-Inches(0.75),
        size=11.5, color=INK)

# ═══════════════════════════════════════════════════════════════
# SLIDE 8 · FEATURES
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG2)

screenshot_frame(s, SETTINGS_IMG, Inches(6.85), Inches(0.22), Inches(6.25), Inches(7.06), "Settings")

rect(s, 0, 0, Inches(6.72), H, BG)
section_tag(s, "PERSONALISATION & ECOSYSTEM", Inches(0.62), Inches(0.3), PINK)
accent_bar(s, Inches(0.62), Inches(0.72), Inches(0.6), PINK)
txt(s, "A complete\nwellbeing toolkit.",
    Inches(0.58), Inches(0.82), Inches(5.8), Inches(1.75),
    size=36, bold=True, color=HEADING, font="Calibri")
txt(s, "Every tool you need to understand, manage, and improve "
       "your mental wellbeing — one beautifully designed app.",
    Inches(0.58), Inches(2.65), Inches(5.8), Inches(0.9),
    size=13, color=INK)

items = [
    ("🎨", "6 themes + custom backgrounds",              PINK,   PINK_LIGHT),
    ("🌸", "Maya's tone — Gentle / Direct / Fun",        PURPLE, PURPLE_LIGHT),
    ("🔥", "Burnout Compass + recovery roadmap",          TEAL,   TEAL_LIGHT),
    ("✅", "Habit tracker — streak + mood correlation",  GREEN,  GREEN_LIGHT),
    ("🙏", "Gratitude journal + weekly AI reflection",   GOLD,   GOLD_LIGHT),
    ("📋", "Wellbeing report — shareable with therapist",PURPLE, PURPLE_LIGHT),
    ("🔔", "Daily check-in at your chosen time",         PINK,   PINK_LIGHT),
]
for i, (ic, lb, acc, bg) in enumerate(items):
    rr(s, Inches(0.58), Inches(3.7) + i * Inches(0.5),
       Inches(5.88), Inches(0.44), bg, acc, bw=1.0)
    txt(s, ic + "  " + lb, Inches(0.78), Inches(3.75) + i * Inches(0.5),
        Inches(5.55), Inches(0.36), size=12, bold=True, color=INK)

# ═══════════════════════════════════════════════════════════════
# SLIDE 9 · LIMITATIONS & ETHICS
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "THE ETHICAL QUESTION", Inches(0.62), Inches(0.28),
            RGBColor(0xFB,0xD3,0x8D))
accent_bar(s, Inches(0.62), Inches(0.68), Inches(0.6), RGBColor(0xFB,0xD3,0x8D))
txt(s, "What can AI therapy do — and what can it absolutely not replace?",
    Inches(0.56), Inches(0.76), Inches(13), Inches(1.0),
    size=34, bold=True, color=WHITE, font="Calibri")

col_y = Inches(1.88)

# CAN DO
rr(s, Inches(0.48), col_y, Inches(5.9), Inches(5.3), GREEN_LIGHT, GREEN, bw=1.5)
gl1 = s.shapes.add_shape(1, Inches(0.48), col_y, Inches(5.9), Inches(0.07))
gl1.fill.solid(); gl1.fill.fore_color.rgb = GREEN; gl1.line.fill.background()
txt(s, "✓  AI CAN DO",
    Inches(0.68), col_y+Inches(0.12), Inches(5.4), Inches(0.5),
    size=16, bold=True, color=GREEN)
can_do = [
    "24/7 availability — there at 3am when no one else is",
    "Safe, non-judgemental space — reduces stigma",
    "Mental health literacy — name what you're feeling",
    "Evidence-based coping (CBT, breathing, gratitude)",
    "Early warning — flag burnout & distress patterns",
    "Triage — guide users toward professional help",
    "Reduce waitlist burden on real therapists",
]
for i, pt in enumerate(can_do):
    dot = s.shapes.add_shape(9, Inches(0.72), col_y+Inches(0.75)+i*Inches(0.62),
                             Inches(0.12), Inches(0.12))
    dot.fill.solid(); dot.fill.fore_color.rgb = GREEN; dot.line.fill.background()
    txt(s, pt, Inches(0.98), col_y+Inches(0.67)+i*Inches(0.62),
        Inches(5.15), Inches(0.52), size=12, color=INK)

# CANNOT REPLACE
rr(s, Inches(6.98), col_y, Inches(6.0), Inches(5.3), RED_LIGHT, RED, bw=1.5)
gl2 = s.shapes.add_shape(1, Inches(6.98), col_y, Inches(6.0), Inches(0.07))
gl2.fill.solid(); gl2.fill.fore_color.rgb = RED; gl2.line.fill.background()
txt(s, "✗  AI CANNOT REPLACE",
    Inches(7.18), col_y+Inches(0.12), Inches(5.6), Inches(0.5),
    size=16, bold=True, color=RED)
cannot = [
    "Diagnosis of mental health conditions",
    "Prescribing medication or clinical treatment",
    "Crisis intervention — active suicidal ideation",
    "Trauma therapy (EMDR, PTSD processing)",
    "The human bond of a trained therapist",
    "Grief counselling needing sustained human presence",
    "Legal or forensic mental health assessments",
]
for i, pt in enumerate(cannot):
    dot = s.shapes.add_shape(9, Inches(7.22), col_y+Inches(0.75)+i*Inches(0.62),
                             Inches(0.12), Inches(0.12))
    dot.fill.solid(); dot.fill.fore_color.rgb = RED; dot.line.fill.background()
    txt(s, pt, Inches(7.48), col_y+Inches(0.67)+i*Inches(0.62),
        Inches(5.3), Inches(0.52), size=12, color=INK)

# Bottom banner
rr(s, Inches(0.48), Inches(7.12), Inches(12.5), Inches(0.28), GOLD_LIGHT, GOLD, bw=1.0)
txt(s, "AiCoax is a bridge to professional care — not a replacement for it.  "
       "We build responsibly, with safety guardrails, crisis hotlines, and therapist referral built in.",
    Inches(0.62), Inches(7.14), Inches(12.1), Inches(0.26),
    size=11, bold=True, color=GOLD, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════
# SLIDE 10 · CLOSING CTA
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, HERO_BG)
oval(s, Inches(2.5), Inches(0),  Inches(8), Inches(8), RGBColor(0x28,0x06,0x48))
oval(s, Inches(-1),  Inches(4.5),Inches(3.5),Inches(3.5), RGBColor(0x18,0x03,0x30))

if os.path.exists(MAYA_IMG):
    try: s.shapes.add_picture(MAYA_IMG, Inches(6.2), 0, height=H)
    except: pass
rect(s, 0, 0, Inches(7.2), H, RGBColor(0x10,0x02,0x22))

txt(s, "🌸  💜  🌸", Inches(0.6), Inches(0.7), Inches(7), Inches(0.65),
    size=24, font="Segoe UI Emoji", color=WHITE)
txt(s, "You deserve",
    Inches(0.55), Inches(1.45), Inches(8), Inches(0.95),
    size=54, bold=True, color=WHITE, font="Calibri")
txt(s, "someone in your corner.",
    Inches(0.55), Inches(2.32), Inches(8.5), Inches(1.05),
    size=44, bold=True, italic=True, color=RGBColor(0xF9,0xA8,0xD4), font="Calibri")
txt(s, "AiCoax is more than an app.\n"
       "It's a companion who shows up every single day —\n"
       "no judgment, no waitlist, no cost. Just Maya and you.",
    Inches(0.58), Inches(3.55), Inches(6.5), Inches(1.4),
    size=15, color=RGBColor(0xE8,0xD8,0xF4))
pill(s, Inches(0.58), Inches(5.18), Inches(2.55), Inches(0.62), PINK, "✦  Talk to Maya Now", tsize=15)
pill(s, Inches(3.35), Inches(5.18), Inches(1.8), Inches(0.62),
     RGBColor(0x2A,0x08,0x48), "Learn More",
     border=RGBColor(0x88,0x44,0xBB), tsize=14, bold=False)
txt(s, "aicoax.app", Inches(0.58), Inches(6.25), Inches(4), Inches(0.4),
    size=13, bold=True, color=RGBColor(0xF9,0xA8,0xD4))
txt(s, "  Free · Powered by Anthropic Claude · Built with care",
    Inches(1.55), Inches(6.28), Inches(6), Inches(0.38),
    size=11, color=MUTED)
txt(s, "Maya — Your Feelings Companion  ↑",
    Inches(9.5), Inches(6.6), Inches(3.5), Inches(0.45),
    size=10, color=MUTED)

# ── Save ─────────────────────────────────────────────────────
out = os.path.join(HERE, "AiCoax_Pitch_Deck.pptx")
prs.save(out)
print(f"\n✅  Saved → {out}")
print(f"   Slides: {len(prs.slides)}")
print(f"   Size:   {os.path.getsize(out) // 1024} KB")
