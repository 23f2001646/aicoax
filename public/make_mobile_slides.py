"""
AiCoax — Mobile Adaptability Slides (2 slides, WHITE THEME)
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

HERE = os.path.dirname(__file__)
SS   = os.path.join(HERE, "screenshots")

MOB_HOME   = os.path.join(SS, "mobhome.jpeg")
MOB_CHAT   = os.path.join(SS, "mobchat.jpeg")
MOB_SCROLL = os.path.join(SS, "mobhomescroll.jpeg")

# ── White-theme palette (same as main deck) ──────────────────
BG           = RGBColor(0xFF, 0xFF, 0xFF)
BG2          = RGBColor(0xF5, 0xF0, 0xFA)
CARD         = RGBColor(0xF0, 0xEB, 0xF7)
HERO_BG      = RGBColor(0x1A, 0x05, 0x2E)
INK          = RGBColor(0x12, 0x03, 0x22)
HEADING      = RGBColor(0x0D, 0x01, 0x1E)
SUB          = RGBColor(0x3A, 0x18, 0x5C)
MUTED        = RGBColor(0x6B, 0x4A, 0x90)
PINK         = RGBColor(0xBE, 0x18, 0x5D)
PINK_LIGHT   = RGBColor(0xF9, 0xC8, 0xE2)
TEAL         = RGBColor(0x0D, 0x94, 0x84)
TEAL_LIGHT   = RGBColor(0xC8, 0xF0, 0xEB)
PURPLE       = RGBColor(0x6D, 0x28, 0xD9)
PURPLE_LIGHT = RGBColor(0xED, 0xE9, 0xFE)
GOLD         = RGBColor(0xB4, 0x5A, 0x09)
GOLD_LIGHT   = RGBColor(0xFE, 0xF0, 0xC8)
GREEN        = RGBColor(0x06, 0x6C, 0x4F)
GREEN_LIGHT  = RGBColor(0xD1, 0xFA, 0xE5)
BORDER       = RGBColor(0xD1, 0xC4, 0xE9)
BORDER2      = RGBColor(0xA8, 0x8E, 0xD4)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
BLACK        = RGBColor(0x00, 0x00, 0x00)
TITANIUM     = RGBColor(0x2A, 0x2A, 0x2E)
TITAN_SHEEN  = RGBColor(0x3C, 0x3C, 0x42)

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
    txt(s, text, x, y, Inches(10), Inches(0.38), size=11, bold=True, color=color)

# ── iPhone 17 Pro Max frame ───────────────────────────────────
def iphone17(s, img_path, cx, cy, phone_w, phone_h, label=None):
    bezel     = phone_w * 0.055
    top_bezel = phone_h * 0.048
    bot_bezel = phone_h * 0.042
    corner    = 0.14

    x = cx - phone_w / 2
    y = cy - phone_h / 2

    screen_x = x + bezel
    screen_y = y + top_bezel
    screen_w = phone_w - bezel * 2
    screen_h = phone_h - top_bezel - bot_bezel

    # Shadow
    sh = s.shapes.add_shape(5, x+phone_w*0.04, y+phone_w*0.04, phone_w, phone_h)
    sh.adjustments[0] = corner
    sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(0xCC,0xBB,0xDD)
    sh.line.fill.background()

    # Body
    body = s.shapes.add_shape(5, x, y, phone_w, phone_h)
    body.adjustments[0] = corner
    body.fill.solid(); body.fill.fore_color.rgb = TITANIUM
    body.line.color.rgb = TITAN_SHEEN; body.line.width = Pt(1.0)

    # Screen bg
    scr = s.shapes.add_shape(5, screen_x, screen_y, screen_w, screen_h)
    scr.adjustments[0] = 0.03
    scr.fill.solid(); scr.fill.fore_color.rgb = RGBColor(0x08,0x00,0x14)
    scr.line.fill.background()

    # Screenshot
    if os.path.exists(img_path):
        try:
            s.shapes.add_picture(img_path,
                                 screen_x+Inches(0.01), screen_y+Inches(0.01),
                                 screen_w-Inches(0.02), screen_h-Inches(0.02))
        except Exception as e:
            print(f"  phone pic error: {e}")

    # Dynamic Island
    di_w = phone_w * 0.26; di_h = phone_h * 0.024
    di = s.shapes.add_shape(5, cx-di_w/2, y+top_bezel*0.22, di_w, di_h)
    di.adjustments[0] = 0.5
    di.fill.solid(); di.fill.fore_color.rgb = BLACK
    di.line.fill.background()

    # Power button (right)
    bw2 = phone_w * 0.018; bh = phone_h * 0.072
    b1 = s.shapes.add_shape(5, x+phone_w-bw2*0.3, y+phone_h*0.28, bw2, bh)
    b1.adjustments[0] = 0.3
    b1.fill.solid(); b1.fill.fore_color.rgb = TITAN_SHEEN
    b1.line.fill.background()

    # Volume buttons (left)
    for off in [0.20, 0.30]:
        vb = s.shapes.add_shape(5, x-bw2*0.7, y+phone_h*off, bw2, bh*0.72)
        vb.adjustments[0] = 0.3
        vb.fill.solid(); vb.fill.fore_color.rgb = TITAN_SHEEN
        vb.line.fill.background()

    # Home bar
    bar_w = phone_w * 0.35
    bar = s.shapes.add_shape(5, cx-bar_w/2, y+phone_h-bot_bezel*0.48, bar_w, Inches(0.028))
    bar.adjustments[0] = 0.5
    bar.fill.solid(); bar.fill.fore_color.rgb = RGBColor(0xCC,0xCC,0xCC)
    bar.line.fill.background()

    # Label
    if label:
        txt(s, label, cx-Inches(1.5), y+phone_h+Inches(0.1), Inches(3.0), Inches(0.4),
            size=11, color=MUTED, align=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════
# SLIDE A · THREE PHONES
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG)
rect(s, 0, 0, Inches(13.33), Inches(1.72), HERO_BG)

section_tag(s, "PLATFORM ADAPTABILITY", Inches(0.52), Inches(0.28),
            RGBColor(0xF9,0xA8,0xD4))
accent_bar(s, Inches(0.52), Inches(0.68), Inches(0.6), RGBColor(0xF9,0xA8,0xD4))
txt(s, "Beautiful on every screen.",
    Inches(0.48), Inches(0.76), Inches(13), Inches(1.0),
    size=42, bold=True, color=WHITE, font="Calibri")

txt(s, "AiCoax is a Progressive Web App — one codebase, pixel-perfect on iOS, Android, and desktop. "
       "No app store required.",
    Inches(0.52), Inches(1.9), Inches(13.0), Inches(0.62),
    size=13, bold=False, color=INK)

# Three iPhones
PHONE_W = Inches(2.42)
PHONE_H = Inches(4.95)

iphone17(s, MOB_SCROLL, cx=Inches(3.08),  cy=Inches(4.62),
         phone_w=PHONE_W*0.88, phone_h=PHONE_H*0.88, label="Home · Scrolled")
iphone17(s, MOB_HOME,   cx=Inches(6.67),  cy=Inches(4.45),
         phone_w=PHONE_W,      phone_h=PHONE_H,       label="Home Screen")
iphone17(s, MOB_CHAT,   cx=Inches(10.25), cy=Inches(4.62),
         phone_w=PHONE_W*0.88, phone_h=PHONE_H*0.88, label="Maya Chat")

# Platform chips
platforms = [("📱", "iOS",  PINK, PINK_LIGHT), ("🤖", "Android", TEAL, TEAL_LIGHT),
             ("🌐", "Web PWA", PURPLE, PURPLE_LIGHT), ("💻", "Desktop", GOLD, GOLD_LIGHT)]
px = Inches(0.52)
for ic, pl, acc, bg in platforms:
    pw = Inches(1.32)
    pill(s, px, Inches(7.06), pw, Inches(0.38),
         bg, ic + " " + pl, tcolor=acc, border=acc, tsize=11, bold=True)
    px += pw + Inches(0.14)

# ═══════════════════════════════════════════════════════════════
# SLIDE B · SINGLE HERO PHONE + PLATFORM DETAILS
# ═══════════════════════════════════════════════════════════════
s = new_slide()
solid_bg(s, BG2)

# Left panel
rect(s, 0, 0, Inches(6.5), H, BG)
section_tag(s, "ONE APP · EVERY DEVICE", Inches(0.52), Inches(0.28), TEAL)
accent_bar(s, Inches(0.52), Inches(0.68), Inches(0.6), TEAL)
txt(s, "Works everywhere\nyou need it.",
    Inches(0.48), Inches(0.82), Inches(5.5), Inches(1.85),
    size=42, bold=True, color=HEADING, font="Calibri")
txt(s, "No download friction. Install from the browser in one tap. "
       "Full offline support, push notifications, home screen icon — feels 100% native.",
    Inches(0.52), Inches(2.78), Inches(5.4), Inches(1.1),
    size=13, color=INK)

platform_rows = [
    ("📱", "iOS (Safari)",        "Add to Home Screen · Face ID · Haptics",    PINK,   PINK_LIGHT),
    ("🤖", "Android",             "Install banner · Material feel · Vibration", TEAL,   TEAL_LIGHT),
    ("🌐", "Web (Chrome/Edge)",   "Full feature parity · No install needed",    PURPLE, PURPLE_LIGHT),
    ("💻", "Desktop",             "Keyboard shortcuts · Wide-screen layout",    GOLD,   GOLD_LIGHT),
    ("🔔", "Push Notifications",  "Daily check-in at your preferred time",      GREEN,  GREEN_LIGHT),
]
for i, (ic, name, desc, acc, bg) in enumerate(platform_rows):
    y = Inches(4.08) + i * Inches(0.62)
    rr(s, Inches(0.52), y, Inches(5.58), Inches(0.54), bg, acc, bw=1.0)
    ac = s.shapes.add_shape(1, Inches(0.52), y+Inches(0.1), Inches(0.05), Inches(0.34))
    ac.fill.solid(); ac.fill.fore_color.rgb = acc; ac.line.fill.background()
    txt(s, ic + "  " + name,
        Inches(0.72), y+Inches(0.05), Inches(1.9), Inches(0.44),
        size=12, bold=True, color=acc)
    txt(s, desc,
        Inches(2.65), y+Inches(0.09), Inches(3.28), Inches(0.38),
        size=11, color=INK)

# Right — hero iPhone
iphone17(s, MOB_HOME,
         cx=Inches(10.0), cy=Inches(3.88),
         phone_w=Inches(3.1), phone_h=Inches(6.34),
         label="iPhone 17 Pro Max · Natural Titanium")

# PWA badge
pill(s, Inches(11.72), Inches(0.26), Inches(1.4), Inches(0.46),
     TEAL_LIGHT, "PWA ✓", tcolor=TEAL, border=TEAL, tsize=12)

# ── Save ─────────────────────────────────────────────────────
out = os.path.join(HERE, "mobile_slides.pptx")
prs.save(out)
print(f"\n✅  Saved → {out}")
print(f"   Slides: {len(prs.slides)}  (Slide A + Slide B)")
print(f"   Size:   {os.path.getsize(out) // 1024} KB")
print()
print("👉  Open mobile_slides.pptx, copy both slides,")
print("    and paste them into AiCoax_Pitch_Deck.pptx")
