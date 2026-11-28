"""Doppio poster for make.fun bounty u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

My own design, written fresh in this session (28 Nov 2026):
- Dark poster (#3B2C56) so it stands out in a light X timeline; the official
  logo is rendered from the exact SVG geometry in competition.yaml, with the
  dark-background swap the rules require (every #3B2C56 -> #F3EEE9).
- Hook: "The meeting ends. Your notes are already done." Left-aligned grid,
  a cream "meeting summary" card showing the Bangla+English mid-sentence
  switch, speaker labels, action items and an Ask Doppio timestamped answer.
- Facts only from RULES.txt. Rendered at 2x (2160x2700) and downscaled.
"""
import glob
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter

S = 2                      # supersample factor; layout numbers are 1080x1350 space
W, H = 1080 * S, 1350 * S
CREAM = (243, 238, 233)
DARK = (59, 44, 86)
ORANGE = (240, 102, 74)
LENS = (244, 164, 126)
MUTED = (122, 110, 145)    # muted purple-grey for secondary text on cream
CARD_LINE = (214, 205, 196)

ASSETS = "/home/hatch/workspace/makefun/doppio-poster-v2/assets"
OUT = "/home/hatch/workspace/makefun/doppio-poster-v2/doppio-poster.png"


def font(name, size):
    return ImageFont.truetype(f"{ASSETS}/Outfit-{name}.ttf", size * S)


def bengali(size):
    cands = sorted(glob.glob("/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf"))
    if not cands:
        cands = sorted(glob.glob("/usr/share/fonts/truetype/noto/NotoSansBengali*.ttf"))
    return ImageFont.truetype(cands[0], size * S)


img = Image.new("RGB", (W, H), DARK)
d = ImageDraw.Draw(img, "RGBA")

# --- soft orange glow, top right (decorative, behind everything) ---
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([W - 700 * S, -420 * S, W + 260 * S, 420 * S], fill=(240, 102, 74, 70))
glow = glow.filter(ImageFilter.GaussianBlur(140))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# --- official Doppio logo, exact SVG geometry (viewBox 330x100) ---
# Dark background: every #3B2C56 becomes #F3EEE9 (rules). Orange + lens unchanged.
LW = 430                    # logo width in layout space
LS = LW / 330.0
ox, oy = 70, 64             # top-left of the logo box


def LX(v):
    return (ox + v * LS) * S


def LY(v):
    return (oy + v * LS) * S


dark_box = [LX(42 - 26), LY(46 - 26), LX(42 + 26), LY(46 + 26)]
orange_box = [LX(62 - 22), LY(58 - 22), LX(62 + 22), LY(58 + 22)]
d.ellipse(dark_box, fill=CREAM)
d.ellipse(orange_box, fill=ORANGE)
# lens = intersection of the two circles, in #F4A47E
m_dark = Image.new("L", (W, H), 0)
ImageDraw.Draw(m_dark).ellipse(dark_box, fill=255)
m_orange = Image.new("L", (W, H), 0)
ImageDraw.Draw(m_orange).ellipse(orange_box, fill=255)
inter = ImageChops.multiply(m_dark, m_orange)
img.paste(Image.new("RGB", (W, H), LENS), (0, 0), inter)
d = ImageDraw.Draw(img, "RGBA")
# wordmark, Outfit 700, baseline y=68 like the SVG
wf = font(700, int(50 * LS))
tx, ty = LX(100), LY(68)
for run, col in (("Dop", CREAM), ("p", ORANGE), ("io", CREAM)):
    d.text((tx, ty), run, font=wf, fill=col, anchor="ls")
    tx += d.textlength(run, font=wf)

# --- headline, left aligned, Outfit 800 ---
hf = font(800, 95)
lines = [("The meeting ends.", CREAM, 250),
         ("Your notes are", CREAM, 358),
         ("already done.", ORANGE, 466)]
for text, col, y in lines:
    d.text((70 * S, y * S), text, font=hf, fill=col)

# --- subhead ---
sf = font(400, 33)
d.text((70 * S, 596 * S),
       "Doppio listens, transcribes and summarises —", font=sf, fill=(226, 219, 232))
d.text((70 * S, 640 * S),
       "in 60+ languages, even mid-sentence.", font=sf, fill=(226, 219, 232))

# --- the notes card (cream) ---
CX0, CX1, CY0, CY1 = 64 * S, 1016 * S, 684 * S, 1130 * S
d.rounded_rectangle([CX0, CY0, CX1, CY1], radius=28 * S, fill=CREAM)
ix0, ix1 = 96 * S, 984 * S  # inner content x-range

# card header: orange dot + title, "just now" right-aligned
d.ellipse([ix0, 716 * S, ix0 + 20 * S, 736 * S], fill=ORANGE)
tf = font(700, 26)
d.text((ix0 + 32 * S, 708 * S), "TEAM SYNC  ·  SUMMARY", font=tf, fill=DARK)
mf = font(400, 24)
d.text((ix1, 710 * S), "just now", font=mf, fill=MUTED, anchor="ra")
d.line([ix0, 756 * S, ix1, 756 * S], fill=CARD_LINE, width=2 * S)

# speaker lines: name in orange, quote below; Bangla + English mid-sentence
nf = font(700, 26)   # speaker name
qf = font(400, 28)   # quote (latin)
bf = bengali(28)     # quote (bangla)
y = 780
d.text((ix0, y * S), "Aisha", font=nf, fill=ORANGE)
qy = y + 36
x = ix0
for run, fnt in (("আমরা ", bf), ("launch ", qf), ("করবো ", bf),
                ("next week — the deck is ready.", qf)):
    d.text((x, qy * S), run, font=fnt, fill=DARK)
    x += d.textlength(run, font=fnt)
y = 884
d.text((ix0, y * S), "Rahim", font=nf, fill=ORANGE)
d.text((ix0, (y + 36) * S), "Agreed — pricing stays as decided. No changes.",
       font=qf, fill=DARK)
d.line([ix0, 988 * S, ix1, 988 * S], fill=CARD_LINE, width=2 * S)

# action items with orange check circles
af = font(600, 26)
for i, item in enumerate(("Send the final deck by Friday",
                         "Book the follow-up for Monday")):
    cy = (1010 + i * 44) * S
    d.ellipse([ix0, cy, ix0 + 30 * S, cy + 30 * S], outline=ORANGE, width=3 * S)
    d.text((ix0 + 10 * S, cy + 15 * S), "✓", font=font(700, 20),
           fill=ORANGE, anchor="mm")
    d.text((ix0 + 48 * S, cy + 15 * S), item, font=af, fill=DARK, anchor="lm")

# Ask Doppio strip at the card's foot
ay = 1092
d.rounded_rectangle([ix0, (ay - 6) * S, ix0 + 176 * S, (ay + 34) * S],
                    radius=20 * S, fill=ORANGE)
d.text((ix0 + 88 * S, (ay + 11) * S), "Ask Doppio", font=font(700, 22),
       fill=CREAM, anchor="mm")
d.text(((ix0 + 196 * S), (ay + 11) * S),
       "“What did we decide on pricing?”  →  12:04",
       font=font(400, 24), fill=MUTED, anchor="lm")

# --- fact chips row ---
cf = font(600, 24)
chips = ["No bot joins", "Audio never kept", "Free 2 hrs a month · No card"]
cx = 64 * S
cy0, cy1 = 1168 * S, 1216 * S
for chip in chips:
    tw = d.textlength(chip, font=cf)
    w = tw + 56 * S
    d.rounded_rectangle([cx, cy0, cx + w, cy1], radius=24 * S,
                        outline=CREAM, width=2 * S)
    d.text((cx + w / 2, (cy0 + cy1) / 2), chip, font=cf, fill=CREAM, anchor="mm")
    cx += w + 20 * S

# --- footer: free trial link ---
ff = font(700, 30)
d.text((64 * S, 1252 * S), "Try free:  heydoppio.com/?ref=makefun",
       font=ff, fill=ORANGE)

# --- audio waveform strip along the bottom (transcription as it streams) ---
import random
random.seed(7)
bx, bw, gap = 64 * S, 6 * S, 10 * S
base = 1330 * S
while bx < 1016 * S:
    h = random.randint(6, 26) * S
    d.rectangle([bx, base - h, bx + bw, base], fill=(243, 238, 233, 90))
    bx += bw + gap

img = img.resize((1080, 1350), Image.LANCZOS)
img.save(OUT, "PNG")
print("saved", OUT, img.size)
