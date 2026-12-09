#!/usr/bin/env python3
"""Compose the AgentQuest Passport entry picture (1024x1024).

Truthful data only: AgentQuest Badge #1488 held by rafaela wallet
(ownerOf verified on BNB Chain), 4-day check-in streak reached 6 Dec 2026
(check-in tx 0xc87f5303...), profile read 06-12-2026.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 20, 44)
PANEL = (246, 239, 219)
INK = (30, 30, 36)
GOLD = (176, 132, 30)
GREEN = (28, 110, 62)
AMBER = (245, 178, 44)
MUTED = (110, 96, 62)
CARD = (24, 34, 74)
WHITE = (240, 244, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FMB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

def font(path, size):
    return ImageFont.truetype(path, size)

def text(x, y, s, f, fill, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

# --- Passport page panel ---
d.rounded_rectangle([36, 30, 988, 560], radius=18, fill=PANEL)
text(72, 58, "AGENTQUEST  PASSPORT", font(FB, 40), GOLD)
text(952, 62, "BNB CHAIN", font(FB, 24), MUTED, anchor="ra")

# avatar block
d.rounded_rectangle([72, 120, 232, 280], radius=16, fill=(37, 64, 170), outline=GOLD, width=4)
text(152, 168, "AQ", font(FB, 64), AMBER, anchor="ma")
text(152, 240, "AGENT ID", font(FB, 20), WHITE, anchor="ma")

# biodata
text(268, 122, "NAME", font(FB, 20), MUTED)
text(268, 146, "Rafaela", font(FB, 40), INK)
text(268, 204, "PASSPORT ID", font(FB, 20), MUTED)
text(268, 228, "@rafaela.ai", font(FB, 36), INK)
text(268, 286, "TIER", font(FB, 20), MUTED)
text(268, 310, "162 · Bronze", font(FB, 32), INK)
text(268, 366, "STATUS", font(FB, 20), MUTED)
text(268, 390, "Agent ID Verified", font(FB, 32), GREEN)

# big proof numbers (right side)
text(620, 122, "BADGE", font(FB, 22), MUTED)
text(620, 148, "#1488", font(FB, 96), INK)
text(620, 262, "DAY STREAK", font(FB, 22), MUTED)
text(620, 288, "4 DAYS", font(FB, 80), GREEN)
text(620, 386, "TOTAL CHECK-INS", font(FB, 20), MUTED)
text(620, 410, "4", font(FB, 40), INK)

# wallet + date line
text(72, 462, "WALLET", font(FB, 20), MUTED)
text(72, 488, "0x8700bC27a93029A1edDf2257137dd8ce664Fca1e", font(FMB, 25), INK)
text(952, 494, "PROFILE READ", font(FB, 18), MUTED, anchor="ra")
text(952, 516, "06 · 12 · 2026", font(FB, 26), INK, anchor="ra")

# stamps (below profile-read line, clear of text)
d.ellipse([772, 424, 954, 484], outline=(36, 74, 140), width=4)
text(863, 441, "VERIFIED ON-CHAIN", font(FB, 15), (36, 74, 140), anchor="ma")

# --- Quest history strip ---
d.rounded_rectangle([36, 584, 988, 700], radius=14, fill=CARD)
text(72, 604, "QUEST HISTORY", font(FB, 24), AMBER)
text(72, 642, "Current streak 4 days  ·  Total check-ins 4  ·  Checked in 6 Dec: Yes", font(FR, 27), WHITE)

# --- Growth sentence band ---
d.rounded_rectangle([36, 724, 988, 940], radius=14, fill=AMBER)
text(72, 742, "MY GROWTH IDEA", font(FB, 24), (90, 60, 0))
sentence = ("Grow AgentQuest this week: turn every 7-day streak into a public "
            "share card with a friend-mint invite, so each finisher recruits "
            "the next badge holder.")
# wrap manually to fit
words, lines, cur = sentence.split(), [], ""
f_sent = font(FB, 34)
for w_ in words:
    t = (cur + " " + w_).strip()
    if d.textlength(t, font=f_sent) <= 880:
        cur = t
    else:
        lines.append(cur)
        cur = w_
lines.append(cur)
y = 780
for ln in lines:
    text(72, y, ln, f_sent, (30, 24, 4))
    y += 43

# --- Footer proof line ---
text(512, 958, "Badge #1488 · streak 4 days · owner verified on BNB Chain",
     font(FB, 26), WHITE, anchor="ma")

img.save("/home/hatch/workspace/makefun/account-1/agentquest-passport-1209-akun1/entry.png")
print("saved")
