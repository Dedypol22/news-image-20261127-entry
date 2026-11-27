#!/usr/bin/env python3
"""
render.py — Draw the competition entry for news-image-20261127.
A 1024x1024 newspaper front page summing up Friday 27 November 2026 world news:
36 dated stories across 9 regions, a numbered world map, a UTC timeline,
a DATE CHECK box, and 9 drawn scenes. Deterministic (no randomness, no clock).
Run: python3 render.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = "#faf8f0"
INK = "#1a1a1a"
RED = "#c00000"
BLUE = "#003366"
GREY = "#666666"
LIGHT_GREY = "#e8e4d8"
LINE = "#cccccc"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_REG = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 1)
F_BOLD = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf"), 1)
F_MONO = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSansMono.ttf"), 1)


def font(name, size):
    base = {"reg": F_REG, "bold": F_BOLD, "mono": F_MONO}[name]
    return base.font_variant(size=size)


def measure(draw, text, fnt):
    b = draw.textbbox((0, 0), text, font=fnt)
    return b[2] - b[0], b[3] - b[1]


def wrap(draw, text, fnt, max_w):
    lines, cur = [], []
    for w in text.split():
        t = " ".join(cur + [w])
        if measure(draw, t, fnt)[0] <= max_w:
            cur.append(w)
        else:
            if cur:
                lines.append(" ".join(cur))
            cur = [w]
    if cur:
        lines.append(" ".join(cur))
    return lines


def textbox(draw, x, y, w, lines, fnt, color=INK, align="left", spacing=1.2, max_lines=None):
    lh = int(fnt.size * spacing)
    cy, n = y, 0
    for line in lines:
        if max_lines is not None and n >= max_lines:
            break
        tw, _ = measure(draw, line, fnt)
        tx = x + (w - tw) // 2 if align == "center" else (x + w - tw if align == "right" else x)
        draw.text((tx, cy), line, font=fnt, fill=color)
        cy += lh
        n += 1
    return n


def card(draw, x, y, w, h, bg=LIGHT_GREY, border=LINE):
    draw.rectangle([x, y, x + w, y + h], fill=bg, outline=border, width=1)


def hline(draw, x, y, w, color=LINE, width=1):
    draw.line([x, y, x + w, y], fill=color, width=width)


# ─── Scenes (every coordinate relative to the scene box x,y,w,h) ────────────

def scene_storm(draw, x, y, w, h):
    """Thanksgiving storm: dark cloud, rain, lightning, flooded house."""
    cx, cy = x + w // 2, y + h // 2
    # Cloud
    draw.ellipse([cx - w // 3, cy - h // 2 + 4, cx - w // 12, cy - h // 6], fill="#555555")
    draw.ellipse([cx - w // 6, cy - h // 2 + 2, cx + w // 6, cy - h // 8], fill="#444444")
    draw.ellipse([cx + w // 12, cy - h // 2 + 6, cx + w // 3, cy - h // 6], fill="#555555")
    # Lightning bolt
    bx = cx + w // 4
    draw.polygon([(bx, cy - h // 6), (bx - 8, cy + h // 6), (bx + 2, cy + h // 6),
                  (bx - 4, cy + h // 2 - 6), (bx + 10, cy + h // 10),
                  (bx + 2, cy + h // 10)], fill="#ffcc00", outline=INK)
    # Rain lines
    for i in range(7):
        rx = x + 12 + i * (w - 24) // 6
        draw.line([rx, cy - h // 8, rx - 5, cy + h // 5], fill=BLUE, width=2)
    # Flooded house (bottom left)
    hx0, hy0 = x + 8, cy + h // 5
    draw.polygon([(hx0, hy0), (hx0 + 26, hy0 - 16), (hx0 + 52, hy0)], fill=RED)
    draw.rectangle([hx0 + 4, hy0, hx0 + 48, hy0 + h // 4], fill="#8a6d3b")
    # Water line
    draw.line([x + 4, y + h - 10, x + w - 4, y + h - 10], fill=BLUE, width=3)
    draw.line([x + 4, y + h - 5, x + w - 4, y + h - 5], fill=BLUE, width=2)


def scene_podium(draw, x, y, w, h):
    """Zelensky at a podium with a small blue-yellow flag at the side."""
    cx, cy = x + w // 2, y + h // 2
    # Small flag on a pole at the left
    draw.line([x + 14, y + 2, x + 14, y + h - 6], fill=INK, width=2)
    fx, fy = x + 16, y + 4
    draw.rectangle([fx, fy, fx + 34, fy + 9], fill="#0057b7")
    draw.rectangle([fx, fy + 9, fx + 34, fy + 18], fill="#ffd700")
    # Podium first, then speaker above it so nothing is hidden
    draw.rectangle([cx - w // 3, cy + h // 4, cx + w // 3, cy + h // 2 - 4], fill="#5a4632")
    # Speaker head + shoulders (large, centred right of the flag)
    sx = cx + w // 12
    draw.polygon([(sx - 32, cy + h // 2 - 4), (sx - 18, cy + 8), (sx + 18, cy + 8),
                  (sx + 32, cy + h // 2 - 4)], fill="#2e4a2e")
    draw.ellipse([sx - 19, cy - 26, sx + 19, cy + 12], fill="#d9a066", outline=INK, width=1)
    # Microphones
    draw.line([sx - 12, cy + h // 4, sx - 22, cy + h // 12], fill=INK, width=2)
    draw.line([sx + 12, cy + h // 4, sx + 22, cy + h // 12], fill=INK, width=2)
    draw.ellipse([sx - 26, cy + h // 12 - 5, sx - 18, cy + h // 12 + 3], fill=INK)
    draw.ellipse([sx + 18, cy + h // 12 - 5, sx + 26, cy + h // 12 + 3], fill=INK)


def scene_ebola(draw, x, y, w, h):
    """Ebola: spiky virus circles + a medical cross."""
    cx, cy = x + w // 2, y + h // 2
    import math
    for vx, vy, r in [(cx - w // 4, cy - h // 8, 16), (cx + w // 5, cy + h // 6, 13),
                      (cx + w // 12, cy - h // 4, 10)]:
        for a in range(0, 360, 30):
            x1 = vx + int((r + 2) * math.cos(math.radians(a)))
            y1 = vy + int((r + 2) * math.sin(math.radians(a)))
            x2 = vx + int((r + 8) * math.cos(math.radians(a)))
            y2 = vy + int((r + 8) * math.sin(math.radians(a)))
            draw.line([x1, y1, x2, y2], fill=RED, width=2)
        draw.ellipse([vx - r, vy - r, vx + r, vy + r], fill=RED, outline=INK, width=1)
    # Medical cross (bottom right)
    kx, ky = x + w - 34, y + h - 34
    draw.rectangle([kx + 10, ky, kx + 20, ky + 30], fill="#ffffff", outline=RED, width=2)
    draw.rectangle([kx, ky + 10, kx + 30, ky + 20], fill="#ffffff", outline=RED, width=2)
    draw.rectangle([kx + 13, ky + 4, kx + 17, ky + 26], fill=RED)
    draw.rectangle([kx + 4, ky + 13, kx + 26, ky + 17], fill=RED)


def scene_g20(draw, x, y, w, h):
    """G20 globe with flags."""
    cx, cy = x + w // 2, y + h // 2
    r = min(w, h) // 2 - 6
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#cfe0f0", outline=BLUE, width=2)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=1)
    draw.line([cx - r, cy, cx + r, cy], fill=BLUE, width=1)
    draw.line([cx - r + 6, cy - r // 2, cx + r - 6, cy - r // 2], fill=BLUE, width=1)
    draw.line([cx - r + 6, cy + r // 2, cx + r - 6, cy + r // 2], fill=BLUE, width=1)
    # Two small flags on the globe
    draw.rectangle([cx - r - 4, cy - r - 16, cx - r + 14, cy - r - 4], fill=RED)
    draw.rectangle([cx + r - 14, cy + r + 4, cx + r + 4, cy + r + 16], fill="#0057b7")


def scene_tanker(draw, x, y, w, h):
    """Capsized tanker off Ibiza: tilted hull + waves."""
    cx, cy = x + w // 2, y + h // 2
    # Tilted hull
    draw.polygon([(cx - w // 3, cy - 6), (cx + w // 3, cy - 22),
                  (cx + w // 3 + 8, cy + 2), (cx - w // 3 + 8, cy + 18)], fill="#333333")
    # Funnel
    draw.polygon([(cx + w // 6, cy - 18), (cx + w // 6 + 14, cy - 22),
                  (cx + w // 6 + 14, cy - 8), (cx + w // 6, cy - 4)], fill=RED)
    # Waves
    for i in range(3):
        wy = cy + h // 4 + i * 8
        draw.arc([x + 6, wy - 8, x + w // 2, wy + 8], 0, 180, fill=BLUE, width=2)
        draw.arc([x + w // 2, wy - 8, x + w - 6, wy + 8], 0, 180, fill=BLUE, width=2)
    # Oil slick
    draw.ellipse([cx - w // 4, cy + h // 3, cx + w // 4, cy + h // 3 + 8], fill="#222222")


def scene_mine(draw, x, y, w, h):
    """Oil tanker + naval mine."""
    cx, cy = x + w // 2, y + h // 2
    # Tanker hull
    draw.polygon([(cx - w // 3, cy - 10), (cx + w // 3, cy - 10),
                  (cx + w // 3 - 10, cy + 12), (cx - w // 3 + 10, cy + 12)], fill="#444444")
    draw.rectangle([cx - w // 6, cy - 30, cx + w // 6, cy - 10], fill="#666666")
    # Mine (spiked ball, bottom right)
    mx, my = cx + w // 4, cy + h // 4
    import math
    for a in range(0, 360, 45):
        x1 = mx + int(10 * math.cos(math.radians(a)))
        y1 = my + int(10 * math.sin(math.radians(a)))
        x2 = mx + int(18 * math.cos(math.radians(a)))
        y2 = my + int(18 * math.sin(math.radians(a)))
        draw.line([x1, y1, x2, y2], fill=INK, width=2)
    draw.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=INK)
    # Warning triangle
    tx, ty = x + 6, y + 6
    draw.polygon([(tx, ty + 18), (tx + 10, ty), (tx + 20, ty + 18)], outline=RED, width=2)
    draw.text((tx + 7, ty + 6), "!", font=font("bold", 12), fill=RED)


def scene_nuke(draw, x, y, w, h):
    """Tactical-nuke trefoil warning symbol."""
    cx, cy = x + w // 2, y + h // 2
    r = min(w, h) // 2 - 6
    import math
    for angle in [90, 210, 330]:
        ax = cx + int(r * 0.65 * math.cos(math.radians(angle)))
        ay = cy + int(r * 0.65 * math.sin(math.radians(angle)))
        draw.ellipse([ax - r // 2, ay - r // 2, ax + r // 2, ay + r // 2], fill=RED)
    draw.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3], fill=INK)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=3)


def scene_satellites(draw, x, y, w, h):
    """A million satellites: orbital rings + satellite dots."""
    cx, cy = x + w // 2, y + h // 2
    # Earth arc (bottom)
    draw.ellipse([cx - w // 2, cy + h // 4, cx + w // 2, cy + h], fill=BLUE, outline=INK, width=1)
    draw.ellipse([cx - w // 3, cy + h // 3, cx + w // 3, cy + h // 2 + 10], fill="#3a7d3a")
    # Orbit rings
    for r in (min(w, h) // 4, min(w, h) // 3):
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], outline=GREY, width=1)
    # Satellites
    import math
    for a in (20, 70, 130, 200, 250, 320):
        r = min(w, h) // 3
        sx = cx + int(r * math.cos(math.radians(a)))
        sy = cy + int((r // 2) * math.sin(math.radians(a))) - 4
        draw.rectangle([sx - 6, sy - 3, sx + 6, sy + 3], fill=INK)
        draw.line([sx - 12, sy, sx - 6, sy], fill=BLUE, width=2)
        draw.line([sx + 6, sy, sx + 12, sy], fill=BLUE, width=2)


def scene_syringe(draw, x, y, w, h):
    """HIV prevention jab: syringe + shield."""
    cx, cy = x + w // 2, y + h // 2
    # Shield
    draw.polygon([(cx - w // 4, cy - h // 3), (cx + w // 4, cy - h // 3),
                  (cx + w // 4, cy), (cx, cy + h // 3),
                  (cx - w // 4, cy)], fill="#cfe0f0", outline=BLUE, width=2)
    draw.line([cx - 12, cy, cx - 2, cy + 10], fill=BLUE, width=3)
    draw.line([cx - 2, cy + 10, cx + 14, cy - 12], fill=BLUE, width=3)
    # Syringe (diagonal, bottom right)
    sx, sy = cx + w // 5, cy + h // 5
    draw.line([sx - 24, sy + 12, sx + 18, sy - 18], fill=INK, width=4)
    draw.polygon([(sx + 18, sy - 18), (sx + 30, sy - 26), (sx + 24, sy - 12)], fill=INK)
    draw.rectangle([sx - 30, sy + 6, sx - 18, sy + 18], fill=RED)


def draw_world_map(draw, x, y, w, h):
    """Simplified world map (ellipses) with 9 numbered region pins."""
    cx, cy = x + w // 2, y + h // 2
    mw, mh = w - 16, h - 12
    # Continents
    draw.ellipse([cx - mw * 0.48, cy - mh * 0.42, cx - mw * 0.18, cy + mh * 0.38],
                 outline=INK, width=1)                                   # N America
    draw.ellipse([cx - mw * 0.30, cy + mh * 0.05, cx - mw * 0.12, cy + mh * 0.45],
                 outline=INK, width=1)                                   # S America
    draw.ellipse([cx - mw * 0.06, cy - mh * 0.38, cx + mw * 0.12, cy - mh * 0.02],
                 outline=INK, width=1)                                   # Europe
    draw.ellipse([cx - mw * 0.04, cy - mh * 0.02, cx + mw * 0.14, cy + mh * 0.42],
                 outline=INK, width=1)                                   # Africa
    draw.ellipse([cx + mw * 0.10, cy - mh * 0.40, cx + mw * 0.48, cy + mh * 0.28],
                 outline=INK, width=1)                                   # Asia
    draw.ellipse([cx + mw * 0.30, cy + mh * 0.22, cx + mw * 0.47, cy + mh * 0.46],
                 outline=INK, width=1)                                   # Oceania
    pins = [
        (cx - mw * 0.33, cy - mh * 0.12, "1"),  # N America
        (cx - mw * 0.21, cy + mh * 0.25, "2"),  # S America
        (cx + mw * 0.00, cy - mh * 0.26, "3"),  # Europe
        (cx + mw * 0.11, cy + mh * 0.02, "4"),  # Middle East
        (cx + mw * 0.05, cy + mh * 0.26, "5"),  # Africa
        (cx + mw * 0.24, cy - mh * 0.14, "6"),  # South Asia
        (cx + mw * 0.38, cy - mh * 0.16, "7"),  # East Asia
        (cx + mw * 0.38, cy + mh * 0.34, "8"),  # Oceania
        (cx - mw * 0.46, cy + mh * 0.30, "9"),  # Global (ocean, bottom-left)
    ]
    f = font("bold", 12)
    for px, py, num in pins:
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=INK, width=1)
        tw, _ = measure(draw, num, f)
        draw.text((px - tw // 2, py - 7), num, font=f, fill="#ffffff")


TITLE = ("Friday 27 November 2026: 36 stories, 9 regions \u2014 Thanksgiving storm, "
         "Zelensky's warning, Ebola passes 12,000")


def render():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ─── Masthead ────────────────────────────────────────────────────────
    draw.text((W // 2 - 175, 8), "THE WORLD TODAY", font=font("bold", 36), fill=INK)
    d = "Friday 27 November 2026"
    dw, _ = measure(draw, d, font("bold", 20))
    draw.text(((W - dw) // 2, 48), d, font=font("bold", 20), fill=RED)
    tlines = wrap(draw, TITLE, font("bold", 16), 900)
    textbox(draw, 62, 74, 900, tlines, font("bold", 16), color=INK,
            align="center", max_lines=2)
    hline(draw, 20, 110, W - 40, INK, 2)

    # ─── Hero: 3 leads ───────────────────────────────────────────────────
    hx, hy, hw, hh = 20, 118, 984, 190
    card(draw, hx, hy, hw, hh)
    draw.text((hx + 20, hy + 10), "FRIDAY'S THREE BIG STORIES",
              font=font("bold", 22), fill=INK)
    hline(draw, hx + 20, hy + 38, hw - 40, RED, 3)
    col_w, col_gap = 300, 22
    heroes = [
        ("1. THANKSGIVING STORM BATTERS THE US",
         "Flooding, flight delays, 900,000+ without power",
         "WHY IT MATTERS: holiday travel chaos for millions; grid strain tests US resilience.",
         scene_storm),
        ("2. ZELENSKY: US 'TOO FOCUSED ON MIDDLE EAST'",
         "Questions 'strange' Trump\u2013Putin friendship \u2014 BBC",
         "WHY IT MATTERS: Kyiv fears the peace push stalls as the EU summit also defers Ukraine.",
         scene_podium),
        ("3. EBOLA PASSES 12,000 CASES IN DR CONGO",
         "Nearly 6,000 dead; fighting in Ituri forces aid out",
         "WHY IT MATTERS: the outbreak outpaces the response as conflict blocks access.",
         scene_ebola),
    ]
    for i, (hl, sub, why, scene) in enumerate(heroes):
        cx0 = hx + 20 + i * (col_w + col_gap)
        hl_lines = wrap(draw, hl, font("bold", 13), col_w)
        textbox(draw, cx0, hy + 46, col_w, hl_lines, font("bold", 13),
                color=INK, max_lines=2)
        draw.text((cx0, hy + 76), sub, font=font("reg", 11), fill=RED)
        scene(draw, cx0, hy + 96, col_w, 58)
        why_lines = wrap(draw, why, font("reg", 10), col_w)
        textbox(draw, cx0, hy + 158, col_w, why_lines, font("reg", 10),
                color=GREY, max_lines=2)

    # ─── Feature rows: 6 cards, 3 stories each (4\u201321) ────────────────
    fy, fw, fh, gap = 318, 318, 160, 14
    features = [
        ("4. TRUMP: PUTIN CAN COME TO G20 IN FLORIDA",
         "5. Nvidia: Trump says market liked Huang's return; briefly 'concerned' by dip. "
         "6. Pregnant US inmate escapes in prison van after a clinic visit.",
         scene_g20, "NORTH AMERICA", BLUE),
        ("7. EU SUMMIT ENDS IN DISARRAY; UKRAINE CALL PUT OFF",
         "8. Diesel tanker capsizes off Ibiza, 1 killed, 7,000 tonnes aboard. "
         "9. Depardieu to stand trial over alleged 2018 rape.",
         scene_tanker, "EUROPE", BLUE),
        ("10. TWO ITALIANS KILLED IN IRAN DRONE STRIKE ON KUWAIT",
         "11. IRGC: two tankers hit naval mines off Oman; claim unverified. "
         "12. IAEA works on ceasefire to fix Zaporizhzhia power link.",
         scene_mine, "MIDDLE EAST", RED),
        ("13. KIM: DEPLOY TACTICAL NUKES MORE WIDELY",
         "14. Hong Kong tower fire: 168 dead. "
         "15. Myanmar refuses parts of ICJ genocide ruling.",
         scene_nuke, "ASIA", RED),
        ("16. MUSK'S MILLION-SATELLITE PLAN APPROVED",
         "17. Norse Atlantic suspends all flights; collapse looms. "
         "18. Japan Tobacco +2% on Imperial takeover talk; Altria mulls bid.",
         scene_satellites, "GLOBAL / TECH", BLUE),
        ("19. CHEAPER HIV JAB REACHES AFRICA \u2014 HOPE FOR MILLIONS",
         "20. Egypt arrests motorist over Cairo tanker crash that killed 31. "
         "21. Australia sandpapergate probe to cover 2017\u201318 Ashes.",
         scene_syringe, "AFRICA & OCEANIA", RED),
    ]
    for i, (hl, body, scene, region, accent) in enumerate(features):
        x = 20 + (i % 3) * (fw + gap)
        y = fy + (i // 3) * (fh + 10)
        card(draw, x, y, fw, fh)
        draw.text((x + 10, y + 6), region, font=font("bold", 10), fill=accent)
        hl_lines = wrap(draw, hl, font("bold", 12), fw - 20)
        textbox(draw, x + 10, y + 20, fw - 20, hl_lines, font("bold", 12),
                color=INK, max_lines=2)
        hline(draw, x + 10, y + 48, fw - 20, accent, 2)
        scene(draw, x + 10, y + 52, fw - 20, 56)
        body_lines = wrap(draw, body, font("reg", 11), fw - 20)
        textbox(draw, x + 10, y + 114, fw - 20, body_lines, font("reg", 11),
                color=INK, max_lines=4)

    # ─── Map strip ───────────────────────────────────────────────────────
    my, mh = 668, 104
    card(draw, 20, my, 984, mh)
    draw.text((40, my + 6), "WORLD MAP \u2014 9 REGIONS, 36 STORIES",
              font=font("bold", 15), fill=INK)
    draw_world_map(draw, 40, my + 26, 400, 72)
    legend = [
        "1 N. AMERICA \u2014 storm, Trump, Nvidia",
        "2 LATIN AMERICA \u2014 Argentina money ban",
        "3 EUROPE \u2014 EU summit, Ibiza, Depardieu",
        "4 MIDDLE EAST \u2014 Kuwait, tankers, Zaporizhzhia",
        "5 AFRICA \u2014 Ebola 12,000, HIV jab, Egypt",
        "6 SOUTH ASIA \u2014 Pakistan astronaut, Duterte",
        "7 EAST ASIA \u2014 Kim nukes, HK fire, China gold",
        "8 OCEANIA \u2014 sandpapergate, Ashes probe",
        "9 GLOBAL \u2014 Musk satellites, Norse, markets",
    ]
    f_leg = font("reg", 10)
    for i, leg in enumerate(legend):
        col, row = i % 2, i // 2
        draw.text((460 + col * 272, my + 28 + row * 14), leg, font=f_leg, fill=GREY)

    # ─── UTC timeline ────────────────────────────────────────────────────
    ty, th = 782, 102
    card(draw, 20, ty, 984, th)
    draw.text((40, ty + 6), "UTC TIMELINE \u2014 FRIDAY 27 NOVEMBER 2026",
              font=font("bold", 15), fill=INK)
    timeline = [
        ("Overnight", "Thanksgiving storm floods US; 900,000+ lose power"),
        ("Overnight", "Hong Kong tower fire toll reaches 168"),
        ("Morning", "Zelensky BBC interview airs"),
        ("Morning", "Kim orders wider tactical nuke deployment"),
        ("Morning", "EU summit ends without Ukraine decision"),
        ("Midday", "Diesel tanker capsizes off Ibiza"),
        ("Midday", "Two Italians killed in Kuwait drone strike"),
        ("Afternoon", "IRGC says tankers hit mines off Oman"),
        ("Afternoon", "IAEA pushes Zaporizhzhia ceasefire"),
        ("Afternoon", "Ebola passes 12,000 confirmed cases"),
        ("Evening", "Musk's million-satellite plan approved"),
        ("Evening", "Saudi Arabia condemns Iranian aggression"),
    ]
    f_tl = font("mono", 10)
    for i, (t, ev) in enumerate(timeline):
        col, row = i % 2, i // 2
        draw.text((40 + col * 472, ty + 28 + row * 12),
                  "%-10s %s" % (t, ev), font=f_tl, fill=INK)

    # ─── Briefs (22\u201336) + DATE CHECK ──────────────────────────────────
    by, bh = 894, 96
    card(draw, 20, by, 640, bh)
    draw.text((30, by + 5), "BRIEFS \u2014 27 NOV (22\u201336):", font=font("bold", 11), fill=INK)
    briefs = [
        "22. California warns of flooding as king tides peak",
        "23. US proposes 20% tariffs on 14 economies",
        "24. German boat dealer 'supplied Channel gangs'",
        "25. UK car output +4.8% in October",
        "26. France's mainstream faces presidential debacle",
        "27. New UK-EU treaty has 10-year exit clause",
        "28. Spanish elections: what's at stake",
        "29. UK to pay fee to deliver EU deals [26 NOV]",
        "30. Saudi Arabia condemns Iranian aggression",
        "31. Gaza: Hamas official, wife among 8 killed",
        "32. Iraq closes 2 crossings with Syria, Iran",
        "33. Houthis about 60 km from Aden",
        "34. Bangkok refinery blast injures 9 [26 NOV]",
        "35. Pakistani astronaut reaches Tiangong",
        "36. 'Supergiant' gold haul found in China",
    ]
    f_bf = font("reg", 10)
    for i, b in enumerate(briefs):
        col, row = i % 2, i // 2
        draw.text((30 + col * 315, by + 21 + row * 10), b, font=f_bf, fill=INK)

    card(draw, 672, by, 332, bh)
    draw.text((682, by + 5), "DATE CHECK \u2014 NOT 27 NOV:", font=font("bold", 11), fill=RED)
    dc = ("23. Tariff plan first reported Wed 25 Nov \u2022 29. UK fee reported Thu 26 Nov \u2022 "
          "34. Bangkok blast Thu 26 Nov \u2022 35. Astronaut reported Thu 26 Nov \u2022 "
          "Copernicus: 2\u00b0C above pre-industrial 6 days running, Thu 26 Nov \u2022 "
          "Egypt tanker crash itself Wed 25 Nov (arrests Fri 27 Nov)")
    dc_lines = wrap(draw, dc, font("reg", 10), 312)
    textbox(draw, 682, by + 21, 312, dc_lines, font("reg", 10), color=GREY,
            max_lines=7)

    # ─── Footer ──────────────────────────────────────────────────────────
    f_foot = font("reg", 11)
    foot = ("All stories dated Friday 27 November 2026 unless flagged \u00b7 "
            "Sources: Reuters, BBC, AP")
    fw_, _ = measure(draw, foot, f_foot)
    draw.text(((W - fw_) // 2, 998), foot, font=f_foot, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    # Palette-quantize (128 colours, no dither): the flat newsprint palette
    # compresses ~3x with no visible loss, keeping the embedded base64 small.
    img_q = img.convert("P", palette=Image.ADAPTIVE, colors=128,
                        dither=Image.Dither.NONE)
    img_q.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print("entry.png: %d bytes (%.1f KB)" % (size, size / 1024.0))
    return out


if __name__ == "__main__":
    render()
