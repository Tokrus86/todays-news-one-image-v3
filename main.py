#!/usr/bin/env python3
"""News in One Image - v3 - Sunday 6 December 2026.
Rebuilt from v2: 13 grid stories, all dated 6 Dec 2026, + 10 briefs
+ a numbers strip (23 stories). Bigger, bolder decks in DejaVu Sans
Bold, a full status-tag legend, and an EXCLUDED strip for stories
dated before today. Output: 1024x1024 PNG."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "output/todays-news-2026-12-06.png"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

f_mast = F(BOLD, 54); f_mast_sub = F(BOLD, 17)
f_lead = F(BOLD, 30); f_lead_deck = F(REG, 17)
f_head = F(BOLD, 18); f_deck = F(BOLD, 13); f_src = F(REG, 10)
f_tag = F(BOLD, 10); f_cat = F(BOLD, 10); f_small = F(BOLD, 11)
f_ex = F(BOLD, 12); f_ex_body = F(REG, 11); f_foot = F(REG, 10)
f_brief = F(REG, 11); f_num = F(BOLD, 18); f_numlab = F(REG, 10)

PAPER = (255, 248, 231); INK = (20, 24, 34); NAVY = (18, 32, 62)
WHITE = (255, 255, 255); CREAM = (255, 244, 214)

def wrap(d, text, font, width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def pill(d, x, y, text, font, col):
    w = int(d.textlength(text, font=font)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7, fill=col)
    d.text((x + 5, y + 2), text, font=font, fill=WHITE)
    return w

def scene(d, kind, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    cx = x0 + w // 2
    if kind == "riot":
        d.rectangle(box, fill=(60, 20, 20))
        for i in range(4):
            fx = x0 + 10 + i * (w // 4)
            d.polygon([(fx, y1), (fx + 12, y0 + h // 4), (fx + 24, y1)], fill=(255, 120, 0))
        d.ellipse([cx - 8, y0 + 2, cx + 8, y0 + h // 2], fill=(255, 255, 255))
    elif kind == "vote":
        d.rectangle(box, fill=(220, 235, 250))
        d.rectangle([cx - 18, y0 + h // 3, cx + 18, y1 - 2], fill=(0, 90, 160))
        d.rectangle([cx - 8, y0 + 2, cx + 8, y0 + h // 3], fill=(255, 255, 255))
    elif kind == "market":
        d.rectangle(box, fill=(230, 245, 230))
        for i, bh in enumerate((h // 3, h // 2, h // 4, (2 * h) // 3)):
            bx = x0 + 12 + i * (w // 5)
            d.rectangle([bx, y1 - bh, bx + 18, y1 - 2], fill=(0, 120, 80) if i % 2 == 0 else (200, 40, 40))
    elif kind == "chess":
        d.rectangle(box, fill=(240, 220, 180))
        s = max(5, min(w // 12, h // 2))
        for r in range(h // s):
            for c in range(w // s):
                if (r + c) % 2 == 0:
                    d.rectangle([x0 + c * s, y0 + r * s, x0 + (c + 1) * s, y0 + (r + 1) * s], fill=(90, 50, 30))
        d.ellipse([cx - 8, y0 + 2, cx + 8, y0 + h // 3], fill=(255, 255, 255))
    elif kind == "forum":
        d.rectangle(box, fill=(200, 160, 220))
        d.rectangle([x0 + 6, y0 + 2, x1 - 6, y0 + 6], fill=(240, 235, 220))
        for i in range(4):
            cx2 = x0 + 18 + i * ((w - 36) // 3)
            d.rectangle([cx2, y0 + 6, cx2 + 8, y1 - 4], fill=(240, 235, 220))
        d.rectangle([x0 + 6, y1 - 6, x1 - 6, y1 - 2], fill=(240, 235, 220))
    elif kind == "parks":
        d.rectangle(box, fill=(200, 230, 200))
        for i in range(3):
            tx = x0 + 14 + i * (w // 3)
            d.polygon([(tx + 12, y0 + 2), (tx, y0 + h // 2), (tx + 24, y0 + h // 2)], fill=(0, 120, 60))
            d.rectangle([tx + 10, y0 + h // 2, tx + 14, y1 - 2], fill=(120, 80, 40))
    elif kind == "court":
        d.rectangle(box, fill=(220, 220, 235))
        d.polygon([(x0 + 6, y0 + h // 3), (cx, y0 + 2), (x1 - 6, y0 + h // 3)], fill=(150, 130, 90))
        for i in range(3):
            cx2 = x0 + 20 + i * ((w - 40) // 2)
            d.rectangle([cx2, y0 + h // 3, cx2 + 8, y1 - 2], fill=(240, 235, 220))
    elif kind == "podium":
        d.rectangle(box, fill=(235, 225, 200))
        d.rectangle([cx - 20, y1 - h // 3, cx + 20, y1 - 2], fill=(100, 60, 30))
        d.ellipse([cx - 8, y0 + 2, cx + 8, y0 + h // 4], fill=(255, 220, 180))
        d.rectangle([cx - 6, y0 + h // 4, cx + 6, y1 - h // 3], fill=(30, 30, 120))
    elif kind == "war":
        d.rectangle(box, fill=(70, 70, 70))
        for i in range(3):
            sx = x0 + 10 + i * (w // 3)
            d.ellipse([sx, y0 + 2, sx + 14, y0 + h // 2], fill=(150, 150, 150))
        d.rectangle([x0 + 6, y1 - 6, x1 - 6, y1 - 2], fill=(40, 40, 40))
    elif kind == "mountain":
        d.rectangle(box, fill=(180, 210, 240))
        d.polygon([(x0, y1), (x0 + w // 3, y0 + 4), (x0 + (2 * w) // 3, y1)], fill=(90, 110, 140))
        d.polygon([(x0 + w // 3, y1), (x0 + (2 * w) // 3, y0 + 8), (x1, y1)], fill=(120, 140, 170))
        d.ellipse([x1 - 24, y0 + 2, x1 - 8, y0 + 2 + h // 3], fill=(255, 220, 100))
    else:
        d.rectangle(box, fill=(100, 100, 100))

def draw_card(d, x, y, cw, ch, c, lead=False):
    cat, col, tag, tcol, kind, headline, deck, src = c
    if lead:
        d.rectangle([x, y, x + cw, y + ch], fill=(248, 248, 244), outline=(150, 150, 150), width=2)
        d.rectangle([x, y, x + 16, y + ch], fill=col)
        d.rectangle([x + 16, y, x + cw, y + 30], fill=col)
        d.text((x + 26, y + 6), cat, font=f_tag, fill=WHITE)
        tw = d.textlength(tag, font=f_tag) + 12
        d.rectangle([x + cw - tw - 10, y + 5, x + cw - 10, y + 25], fill=tcol)
        d.text((x + cw - tw - 2, y + 7), tag, font=f_tag, fill=WHITE)
        scene(d, kind, (x + cw - 230, y + 38, x + cw - 10, y + ch - 18))
        hl = wrap(d, headline, f_lead, cw - 270)
        for i, line in enumerate(hl[:2]):
            d.text((x + 26, y + 38 + i * 34), line, font=f_lead, fill=INK)
        dl = wrap(d, deck, f_lead_deck, cw - 270)
        for i, line in enumerate(dl[:2]):
            d.text((x + 26, y + 38 + len(hl[:2]) * 34 + i * 21), line, font=f_lead_deck, fill=(40, 40, 40))
        d.text((x + 26, y + ch - 24), src, font=f_src, fill=(90, 90, 90))
        return
    d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(170, 170, 170))
    d.rectangle([x, y, x + cw, y + 18], fill=col)
    d.text((x + 8, y + 4), cat, font=f_cat, fill=WHITE)
    tw = d.textlength(tag, font=f_tag) + 12
    d.rectangle([x + cw - tw - 6, y + 3, x + cw - 6, y + 15], fill=tcol)
    d.text((x + cw - tw, y + 4), tag, font=f_tag, fill=WHITE)
    scene(d, kind, (x + 8, y + 22, x + cw - 8, y + 42))
    hl = wrap(d, headline, f_head, cw - 16)
    for i, line in enumerate(hl[:2]):
        d.text((x + 8, y + 44 + i * 21), line, font=f_head, fill=INK)
    dl = wrap(d, deck, f_deck, cw - 16)
    for i, line in enumerate(dl[:2]):
        d.text((x + 8, y + 44 + len(hl[:2]) * 21 + i * 15), line, font=f_deck, fill=(60, 60, 60))
    d.text((x + 8, y + ch - 14), src, font=f_src, fill=(120, 120, 120))

CARDS = [
 ("WORLD", (178, 34, 34), "BREAKING", (178, 34, 34), "riot", "PAPUA RIOTS: 62 DEAD, 11,111 DISPLACED", "Riots swept Wamena after a hoax claimed 18 students were killed.", "detik / Kompas | 6 Dec 2026"),
 ("POLITICS", (0, 90, 160), "VOTING TODAY", (0, 90, 160), "vote", "NORTHERN CYPRUS VOTES FOR NEW PARLIAMENT", "Voters choose a new parliament in the north of Cyprus today.", "AP | 6 Dec 2026"),
 ("MARKETS", (0, 120, 80), "STARTS 9PM ET", (0, 120, 80), "market", "WALL STREET GOES 23-HOUR FROM SUN 6 DEC", "US exchanges open almost around the clock; first session tonight.", "Forbes | 6 Dec 2026"),
 ("SPORT", (120, 60, 160), "GAME 10 TODAY", (120, 60, 160), "chess", "CHESS: GAME 10 TODAY, SINDAROV LEADS GUKESH", "Sindarov leads the world title match; Game 10 is played today.", "NDTV / Guardian | 6 Dec 2026"),
 ("WORLD", (150, 90, 0), "FORUM DAY 2", (150, 90, 0), "forum", "DOHA FORUM, DAY 2: TALKS ON GAZA, SUDAN AND AI", "Day 2 brings leaders together on Gaza, Sudan and AI governance.", "AP | 6 Dec 2026"),
 ("US", (0, 100, 100), "POLICY", (0, 100, 100), "parks", "US PARKS: HIGHER FEES FOR FOREIGN VISITORS", "From 1 Jan, non-residents pay more at 11 top parks.", "AP | 6 Dec 2026"),
 ("ASIA", (160, 80, 0), "VOTE SET", (160, 80, 0), "court", "PHILIPPINES SETS VP VOTE FOR 17 DEC", "The House will vote on the Duterte impeachment complaint on 17 Dec.", "Manila Times | 6 Dec 2026"),
 ("US", (100, 40, 140), "NAMED", (100, 40, 140), "podium", "TRUMP NAMES MIKE WALTZ AS NEXT PRESS SECRETARY", "Trump names Waltz as his next press secretary, announced 6 Dec.", "NBC News | 6 Dec 2026"),
 ("US", (120, 20, 20), "EXECUTED", (120, 20, 20), "war", "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD", "The Army executes Nidal Hasan by firing squad at Fort Hood.", "NYT | 6 Dec 2026"),
 ("ASIA", (200, 60, 0), "FIRE", (200, 60, 0), "mountain", "ROAD TUNNEL FIRE KILLS 26 IN CHINA", "A fire in a road tunnel kills 26; the cause is under investigation.", "CBS / Xinhua | 6 Dec 2026"),
 ("ASIA", (140, 40, 40), "ATTACK", (140, 40, 40), "war", "GUNMEN ATTACK MINE IN PAKISTAN, KILL 5", "Gunmen hit a copper and gold mine, killing five and taking hostages.", "NBC News | 6 Dec 2026"),
 ("US", (180, 30, 30), "SHOOTING", (180, 30, 30), "court", "ICE AGENT SHOOTS MAN IN SAN ANTONIO", "A man shot by an immigration agent is in critical condition.", "AP | 6 Dec 2026"),
 ("AFRICA", (0, 110, 60), "RESULTS AWAITED", (0, 110, 60), "vote", "GAMBIA VOTES: BARROW SEEKS THIRD TERM", "Gambians voted on 5 Dec; results are awaited today.", "AFP | 6 Dec 2026"),
]

BRIEFS = [
 "* Bitcoin falls below $41,000 for the first time in months - CNBC",
 "* Trump names a California national forest after John Wayne - PBS",
 "* Luigi Mangione writes an apology letter ahead of sentencing - NPR",
 "* Pilot rescued after F-16 goes down near the Strait of Hormuz - CBS",
 "* British spy chief warns AI could bring catastrophic risks - AP",
 "* OpenAI and Anthropic race to stop attacks on cryptography - Reuters",
 "* Immigrant chef beaten on the subway dies of his injuries - Gothamist",
 "* Violent Night 2 unwraps $12.4M at the box office - The Hollywood Reporter",
 "* Apple Wallet driver licences now live in 14 states - MacRumors",
 "* Microsoft releases DirectStorage 1.4 with GPU decompression - VideoCardz",
]

NUMBERS = [
 ("62", "killed in the Papua riots"),
 ("11,111", "displaced in Papua"),
 ("26", "killed in China tunnel fire"),
 ("$41,000", "Bitcoin falls below this level"),
]

EXCLUDED = [
 "Russian strikes on Ukraine, 2 Dec - before today",
 "Lagarde named WEF chair, 4 Dec - before today",
 "World Cup draw, 5 Dec - before today",
 "Kendari clash, SE Sulawesi - unverified",
 "Sudan attack on IDP camp - unverified",
]

LEGEND = [
 ("BREAKING", (178, 34, 34)), ("VOTING TODAY", (0, 90, 160)), ("STARTS 9PM ET", (0, 120, 80)),
 ("GAME 10 TODAY", (120, 60, 160)), ("FORUM DAY 2", (150, 90, 0)), ("POLICY", (0, 100, 100)),
 ("VOTE SET", (160, 80, 0)), ("NAMED", (100, 40, 140)), ("EXECUTED", (120, 20, 20)),
 ("FIRE", (200, 60, 0)), ("ATTACK", (140, 40, 40)), ("SHOOTING", (180, 30, 30)),
 ("RESULTS AWAITED", (0, 110, 60)),
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.text((14, 12), "TODAY" + chr(39) + "S NEWS", font=f_mast, fill=WHITE)
    d.text((14, 64), "IN ONE IMAGE  |  SUNDAY 6 DECEMBER 2026  -  23 STORIES", font=f_mast_sub, fill=(255, 210, 90))
    draw_card(d, 14, 96, 996, 168, CARDS[0], lead=True)
    cw = 325; ch = 132
    for i, c in enumerate(CARDS[1:]):
        r, ci = divmod(i, 3)
        draw_card(d, 14 + ci * (cw + 10), 272 + r * (ch + 6), cw, ch, c)
    by = 826
    d.rectangle([14, by, W - 14, by + 78], fill=WHITE, outline=(170, 170, 170))
    d.text((24, by + 5), "IN BRIEF - 10 MORE STORIES, ALL 6 DEC 2026", font=f_ex, fill=INK)
    for i, b in enumerate(BRIEFS):
        ci, ri = divmod(i, 5)
        d.text((24 + ci * 488, by + 24 + ri * 10), b, font=f_brief, fill=(40, 40, 40))
    ny = 910
    d.line([14, ny, W - 14, ny], fill=(170, 170, 170))
    for i, (num, lab) in enumerate(NUMBERS):
        x = 14 + i * 245
        d.text((x, ny + 5), num, font=f_num, fill=NAVY)
        d.text((x, ny + 25), lab, font=f_numlab, fill=(80, 80, 80))
    ey = 950
    d.rectangle([14, ey, W - 14, ey + 44], fill=CREAM, outline=(200, 160, 60))
    d.text((24, ey + 5), "EXCLUDED - NOT IN TODAY" + chr(39) + "S GRID", font=f_ex, fill=(150, 60, 20))
    ex = "  *  ".join(EXCLUDED)
    el = wrap(d, ex, f_ex_body, W - 48)
    for i, line in enumerate(el[:2]):
        d.text((24, ey + 20 + i * 11), line, font=f_ex_body, fill=(80, 60, 20))
    fy = 998
    d.text((14, fy + 2), "STATUS TAGS:", font=f_tag, fill=INK)
    x = 102
    for t, tc in LEGEND:
        x += pill(d, x, fy, t, f_foot, tc) + 4
    d.text((14, fy + 16), "All 23 stories are sourced and dated 6 Dec 2026; facts were checked against the cited outlets. 1024x1024, Python + Pillow.", font=f_foot, fill=(80, 80, 80))
    os.makedirs("output", exist_ok=True)
    img.save(OUT)
    n = os.path.getsize(OUT)
    print("WROTE " + OUT + " " + str(img.size) + " " + str(n) + " bytes (limit 1048576) OK=" + str(n <= 1048576))

if __name__ == "__main__":
    main()
