"""Builds the profile art: python3 assets/studio/build.py (from the repo root).

Writes assets/office.svg, assets/tools.svg and assets/seat.svg.
The portrait comes from assets/studio/me.jpg.
"""

import os

from PIL import Image, ImageEnhance

from pix import Canvas, svg, text_width

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")

INK = "#22203a"
INK2 = "#3a3756"
CREAM = "#fffaf0"
PAPER = "#fbf3e2"
WALL = "#f3e6cc"
WALL2 = "#ead8b6"
RED = "#d4502c"
RED2 = "#a83a1f"
BLUE = "#3561b8"
GREY = "#8f8a9c"
GREY2 = "#c9c3cf"
YEL = "#f2d16b"
YEL2 = "#d9b44a"
GRN = "#3d8a4f"
GRN2 = "#2b6a3b"
WOOD = "#b97b42"
WOOD2 = "#8a5528"
FLOOR = "#5f8f86"
FLOOR2 = "#527f77"
SKY = ["#c7cbe6", "#d9cfe0", "#efd3c6", "#f6d9a8", "#f5c48c"]
DUNE = "#e8b27a"
CITY = "#a99ab8"
CITY2 = "#8e80a3"
GLOW = "#fff1c9"

BULBS = ["#e8503a", "#3fa66a", "#f2c14e", "#4a7fd0", "#e87fb0"]


def caption(c, y, msg, icon=True):
    """Dark bar along the bottom with a short line of text and a cursor."""
    c.base()
    c.rect(0, y, c.w, c.h - y, INK)
    c.rect(1, y, c.w - 2, 1, INK2)
    x = 8
    if icon:  # tiny laptop
        c.rect(x + 1, y + 5, 9, 6, GREY2)
        c.rect(x + 2, y + 6, 7, 4, BLUE)
        c.rect(x, y + 11, 11, 2, GREY2)
        x += 16
    end = c.text(x, y + 5, msg, PAPER)
    c.layer("cur")
    c.rect(end + 2, y + 5, 4, 7, PAPER)
    c.base()


def lights(c, x0, x1, y):
    """A string of lights; alternate bulbs blink in two layers."""
    c.base()
    for x in range(x0, x1):
        sag = 2 if (x // 22) % 2 else 1
        c.px(x, y + (sag if x % 22 in range(6, 16) else sag - 1), INK2)
    for n, x in enumerate(range(x0 + 6, x1 - 2, 11)):
        c.layer("la" if n % 2 else "lb")
        col = BULBS[n % len(BULBS)]
        yy = y + 2
        c.rect(x, yy, 3, 1, INK2)
        c.rect(x, yy + 1, 3, 3, col)
        c.px(x, yy + 1, GLOW)
    c.base()


def portrait(size):
    img = Image.open(os.path.join(HERE, "me.jpg")).convert("RGB")
    img = img.resize(size, Image.LANCZOS)
    img = ImageEnhance.Contrast(img).enhance(1.12)
    img = ImageEnhance.Color(img).enhance(1.1)
    return img.quantize(24, method=Image.Quantize.MEDIANCUT).convert("RGB")


def skyline(c, x0, y0, w, h):
    """Sunset over Riyadh, with the Kingdom Centre and Al Faisaliah."""
    band = h // len(SKY)
    for i, col in enumerate(SKY):
        c.rect(x0, y0 + i * band, w, band if i < len(SKY) - 1 else h - i * band, col)
    sx, sy = x0 + w // 2 + 6, y0 + h - 22
    for j in range(-6, 7):
        half = int((36 - j * j) ** 0.5)
        c.rect(sx - half, sy + j, half * 2 + 1, 1, GLOW)
    base = y0 + h - 8
    # low buildings
    for bx, bw, bh in [(0, 9, 8), (8, 7, 12), (15, 10, 7), (44, 8, 10), (52, 11, 6),
                       (w - 22, 8, 11), (w - 14, 14, 7)]:
        if bx < w:
            c.rect(x0 + bx, base - bh, min(bw, w - bx), bh, CITY)
    # Kingdom Centre: tapering tower with an opening near the top
    kx = x0 + 24
    for j in range(30):
        half = 5 - j // 7
        c.rect(kx - half, base - j, half * 2 + 1, 1, CITY2)
    for j in range(30, 38):
        c.px(kx - 2, base - j, CITY2)
        c.px(kx + 2, base - j, CITY2)
    c.rect(kx - 1, base - 37, 3, 1, CITY2)
    # Al Faisaliah: pointed tower with a ball
    fx = x0 + w - 30
    for j in range(24):
        half = max(0, 4 - j // 6)
        c.rect(fx - half, base - j, half * 2 + 1, 1, CITY2)
    c.rect(fx - 1, base - 21, 3, 3, GLOW)
    c.rect(x0, base, w, h - (base - y0), DUNE)


def office():
    c = Canvas(282, 176)
    c.rect(0, 0, 282, 156, WALL)
    for y in range(6, 100, 12):
        for x in range((y // 12 % 2) * 14, 282, 28):
            c.rect(x + 2, y, 12, 1, WALL2)
    # floor
    c.rect(0, 100, 282, 56, FLOOR)
    c.rect(0, 100, 282, 2, WALL2)
    for y in range(110, 156, 10):
        c.rect(0, y, 282, 1, FLOOR2)
    for x in range(10, 282, 24):
        c.rect(x, 102, 1, 54, FLOOR2)
    lights(c, 0, 282, 1)

    # window with the skyline
    wx, wy, ww, wh = 158, 14, 84, 56
    c.rect(wx - 3, wy - 3, ww + 6, wh + 6, CREAM)
    c.frame(wx - 3, wy - 3, ww + 6, wh + 6, INK)
    skyline(c, wx, wy, ww, wh)
    c.rect(wx + ww // 2, wy, 2, wh, CREAM)
    c.rect(wx - 5, wy + wh + 3, ww + 10, 3, CREAM)
    c.rect(wx - 5, wy + wh + 6, ww + 10, 1, INK)
    # plant on the sill
    px = wx + 8
    c.sprite(px, wy + wh - 10, [
        "..g...g..",
        ".ggg.ggg.",
        "gGgggGggg",
        ".gGggGgg.",
        "..gGgGg..",
        "...ggg...",
        ".rrrrrrr.",
        ".RRRRRRR.",
        "..rrrrr..",
        "..rrrrr..",
        "..RRRRR..",
        "..rrrrr..",
        "...rrr...",
    ], {"g": GRN, "G": GRN2, "r": RED, "R": RED2})

    # wall clock
    cx, cy = 260, 36
    for j in range(-8, 9):
        half = int((64 - j * j) ** 0.5)
        c.rect(cx - half, cy + j, half * 2 + 1, 1, INK)
    for j in range(-7, 8):
        half = int((49 - j * j) ** 0.5)
        c.rect(cx - half, cy + j, half * 2 + 1, 1, CREAM)
    c.rect(cx, cy - 5, 1, 5, INK)
    c.rect(cx, cy, 4, 1, RED)

    # desk
    dy = 112
    c.rect(152, dy, 126, 5, WOOD)
    c.rect(152, dy + 4, 126, 1, WOOD2)
    c.rect(158, dy + 5, 4, 39, WOOD2)
    c.rect(268, dy + 5, 4, 39, WOOD2)
    c.rect(160, dy + 14, 110, 2, WOOD2)

    # laptop with code being typed
    lx, ly = 178, 80
    c.rect(lx, ly, 50, 32, GREY2)
    c.frame(lx, ly, 50, 32, INK)
    c.rect(lx + 2, ly + 2, 46, 28, INK)
    c.rect(lx - 6, ly + 31, 62, 2, GREY)
    c.rect(lx - 6, ly + 32, 62, 1, INK2)
    code = [
        [(4, YEL), (8, GREY2)],
        [(2, None), (6, "#8fd3a8"), (10, GREY2)],
        [(2, None), (4, "#e98a6f"), (12, GREY2)],
        [(2, None), (9, "#8fb4ee"), (6, GREY2)],
        [(4, YEL)],
        [(5, "#8fd3a8"), (14, GREY2)],
    ]
    for n, line in enumerate(code):
        c.layer(f"k{n}")
        x = lx + 5
        for w, col in line:
            if col:
                c.rect(x, ly + 5 + n * 4, w, 2, col)
            x += w + 2
    c.layer("cur")
    c.rect(lx + 5, ly + 5 + len(code) * 4, 3, 2, PAPER)
    c.base()

    # phone on a stand showing an app
    fx, fy = 238, 88
    c.rect(fx, fy, 16, 24, INK)
    c.rect(fx + 1, fy + 2, 14, 20, CREAM)
    c.rect(fx + 1, fy + 2, 14, 4, BLUE)
    c.rect(fx + 3, fy + 8, 10, 2, GREY2)
    c.rect(fx + 3, fy + 11, 7, 2, GREY2)
    c.rect(fx + 3, fy + 16, 10, 4, YEL)
    c.layer("ping")
    c.rect(fx + 11, fy - 3, 7, 7, RED)
    c.rect(fx + 14, fy - 2, 1, 5, CREAM)
    c.base()

    # mug with steam
    mx, my = 162, 102
    c.rect(mx, my, 9, 10, CREAM)
    c.frame(mx, my, 9, 10, INK)
    c.rect(mx + 1, my + 1, 7, 2, WOOD2)
    c.rect(mx + 9, my + 3, 2, 1, INK)
    c.rect(mx + 10, my + 3, 1, 4, INK)
    c.rect(mx + 9, my + 6, 2, 1, INK)
    c.layer("s0")
    for x, y in [(2, -3), (3, -4), (2, -5), (3, -6), (6, -4), (5, -5), (6, -6)]:
        c.px(mx + x, my + y, GREY)
    c.layer("s1")
    for x, y in [(3, -3), (2, -4), (3, -5), (2, -6), (5, -3), (6, -5), (5, -7)]:
        c.px(mx + x, my + y, GREY)
    c.base()

    # lanyard
    c.rect(66, 0, 3, 14, BLUE)
    c.rect(80, 0, 3, 14, BLUE)
    c.rect(66, 11, 17, 3, BLUE)
    c.rect(70, 12, 9, 6, GREY)
    c.rect(71, 13, 7, 4, GREY2)

    # the badge
    bx, by, bw, bh = 4, 14, 142, 140
    c.rect(bx + 2, by + 2, bw, bh, "#d8c7a4")
    c.rrect(bx, by, bw, bh, PAPER, INK)
    c.rect(bx + 60, by + 4, 22, 2, INK2)
    c.rect(bx + 1, by + 9, bw - 2, 18, RED)
    c.text(bx + 8, by + 11, "TECH LEAD", CREAM, 2)

    img = portrait((46, 58))
    c.rect(bx + 6, by + 32, 50, 62, INK)
    c.image(bx + 8, by + 34, img)

    c.text(bx + 62, by + 36, "Fadwa", INK, 2)
    c.text(bx + 62, by + 56, "Ali", INK, 2)
    c.text(bx + 62, by + 78, "Riyadh, KSA", GREY)

    c.text(bx + 6, by + 98, "Forward Deployed", RED)
    c.text(bx + 6, by + 107, "Engineer", RED)
    for x in range(bx + 6, bx + bw - 6, 3):
        c.rect(x, by + 117, 2, 1, GREY2)
    c.text(bx + 6, by + 120, "Here to fix", GREY)
    c.text(bx + 6, by + 128, "the real problem", BLUE)
    caption(c, 156, "Which problem costs your team the most time?")

    css = (
        ".la{animation:b 1.6s step-end infinite}"
        ".lb{animation:b 1.6s step-end infinite reverse}"
        "@keyframes b{0%{opacity:1}50%{opacity:.25}}"
        ".cur{animation:cu 1s step-end infinite}"
        "@keyframes cu{0%{opacity:1}50%{opacity:0}}"
        ".s0{animation:cu 1.2s step-end infinite}"
        ".s1{animation:cu 1.2s step-end infinite reverse}"
        ".ping{animation:pg 6s step-end infinite}"
        "@keyframes pg{0%{opacity:0}60%{opacity:1}95%{opacity:0}}"
    )
    n = 6
    for i in range(n):
        start = round(i * 80 / n, 2)
        css += (f".k{i}{{animation:k{i} 9s step-end infinite}}"
                f"@keyframes k{i}{{0%{{opacity:0}}{start}%{{opacity:1}}92%{{opacity:0}}}}")
    return c, css


LAV = "#b9b0dc"
FELT = "#8fb8a2"
FELT2 = "#7ea891"

TOOLS = [
    ((RED, CREAM), ["TypeScript", "JavaScript", "Dart", "PHP", "Python", "SQL"]),
    ((BLUE, CREAM), ["Vue", "Nuxt", "React", "Next.js", "Flutter", "Tailwind"]),
    ((CREAM, INK), ["Node.js", "Fastify", "Laravel", "Prisma", "Keycloak"]),
    ((YEL, INK), ["MySQL", "PostgreSQL", "Firebase", "OpenSearch"]),
    ((GRN, CREAM), ["AWS Lambda", "API Gateway", "S3", "Serverless", "Docker"]),
    ((LAV, INK), ["Cypress", "i18n / RTL", "Stripe", "CI/CD", "Jira"]),
]


def tools():
    c = Canvas(282, 150)
    # board
    c.rect(4, 2, 274, 122, WOOD)
    c.frame(4, 2, 274, 122, INK)
    c.rect(9, 7, 264, 112, FELT)
    c.frame(8, 6, 266, 114, WOOD2)
    for y in range(11, 118, 6):
        for x in range(13, 272, 6):
            c.px(x, y, FELT2)
    c.rect(30, 124, 6, 8, WOOD2)
    c.rect(246, 124, 6, 8, WOOD2)
    for row, ((bg, fg), names) in enumerate(TOOLS):
        widths = [text_width(n) + 9 for n in names]
        gap = 5
        x = 141 - (sum(widths) + gap * (len(names) - 1)) // 2
        y = 12 + row * 18
        for n, w in zip(names, widths):
            c.base()
            c.rect(x + w // 2 - 1, y - 2, 3, 2, GREY2)
            c.rect(x + 1, y + 1, w, 13, FELT2)
            c.rrect(x, y, w, 13, bg, INK)
            c.rect(x + 1, y + 11, w - 2, 1, INK2 if bg != INK else GREY)
            c.text(x + 5, y + 3, n, fg)
            c.layer(f"t{row}")
            c.rrect(x - 1, y - 1, w + 2, 15, None)
            c.frame(x - 1, y - 1, w + 2, 15, YEL)
            c.px(x - 1, y - 1, None)
            c.px(x + w, y - 1, None)
            c.px(x - 1, y + 13, None)
            c.px(x + w, y + 13, None)
            x += w + gap
    c.base()
    caption(c, 134, "Pick the tool after you know the problem")
    css = ".cur{animation:cu 1s step-end infinite}@keyframes cu{0%{opacity:1}50%{opacity:0}}"
    n = len(TOOLS)
    for i in range(n):
        a, b = round(i * 100 / n, 2), round((i + 1) * 100 / n, 2)
        css += (f".t{i}{{opacity:0;animation:t{i} 12s step-end infinite}}"
                f"@keyframes t{i}{{0%{{opacity:0}}{a}%{{opacity:1}}{b}%{{opacity:0}}}}")
    return c, css


def cup(c, x, y, layer):
    c.base()
    c.rect(x, y, 7, 8, CREAM)
    c.frame(x, y, 7, 8, INK)
    c.rect(x + 1, y + 1, 5, 2, WOOD2)
    c.rect(x + 7, y + 2, 2, 1, INK)
    c.rect(x + 8, y + 2, 1, 4, INK)
    c.rect(x + 7, y + 5, 2, 1, INK)
    for k, pts in enumerate([[(2, -2), (3, -3), (2, -4), (3, -5)],
                             [(3, -2), (2, -3), (3, -4), (2, -5)]]):
        c.layer(f"{layer}{k}")
        for dx, dy in pts:
            c.px(x + dx, y + dy, GREY)
    c.base()


def palm_pot(c, x, y):
    c.sprite(x, y, [
        "g.....g.....g",
        ".g...ggg...g.",
        "..g.gGgGg.g..",
        "ggggGgggGgggg",
        "..gGg.g.gGg..",
        ".gGg..g..gGg.",
        "gGg...g...gGg",
        "g.....g.....g",
        "......w......",
        "......w......",
        "..rrrrrrrrr..",
        "..RRRRRRRRR..",
        "...rrrrrrr...",
        "...rrrrrrr...",
        "...rrrrrrr...",
        "....rrrrr....",
    ], {"g": GRN, "G": GRN2, "r": RED, "R": RED2, "w": WOOD2}, 2)


def chair(c, x, y, flip):
    back = x + 14 if flip else x
    c.rect(back, y, 3, 30, WOOD2)
    c.rect(x, y + 16, 17, 3, RED)
    c.rect(x, y + 19, 17, 2, WOOD2)
    c.rect(x + 1, y + 21, 2, 9, WOOD2)
    c.rect(x + 14, y + 21, 2, 9, WOOD2)


def seat():
    c = Canvas(282, 96)
    c.rect(0, 0, 282, 80, PAPER)
    # arched window
    wx, wy, ww, wh = 96, 6, 90, 66
    skyline(c, wx, wy, ww, wh)
    r = ww // 2
    for j in range(r):
        half = int((r * r - (r - j) ** 2) ** 0.5)
        c.rect(wx, wy + j, r - half, 1, PAPER)
        c.rect(wx + r + half, wy + j, ww - r - half, 1, PAPER)
        c.px(wx + r - half - 1, wy + j, CREAM)
        c.px(wx + r + half, wy + j, CREAM)
    c.rect(wx - 1, wy + r, 2, wh - r, CREAM)
    c.rect(wx + ww - 1, wy + r, 2, wh - r, CREAM)
    # floor
    c.rect(0, 72, 282, 8, WALL2)
    c.rect(0, 72, 282, 1, WOOD2)
    # table
    tx = 116
    c.rect(tx, 52, 50, 3, WOOD)
    c.rect(tx, 55, 50, 1, WOOD2)
    c.rect(tx + 6, 56, 3, 16, WOOD2)
    c.rect(tx + 41, 56, 3, 16, WOOD2)
    c.rect(tx + 8, 64, 34, 2, WOOD2)
    # laptop on the table
    c.rect(tx + 16, 38, 18, 13, GREY2)
    c.frame(tx + 16, 38, 18, 13, INK)
    c.rect(tx + 18, 40, 14, 9, INK)
    c.rect(tx + 19, 41, 6, 1, YEL)
    c.rect(tx + 21, 43, 8, 1, "#8fd3a8")
    c.rect(tx + 21, 45, 5, 1, "#8fb4ee")
    c.rect(tx + 13, 51, 24, 1, GREY)
    cup(c, tx + 3, 44, "a")
    cup(c, tx + 39, 44, "b")
    chair(c, 92, 42, False)
    chair(c, 172, 42, True)
    # a note on the free chair
    c.rect(176, 52, 9, 6, CREAM)
    c.frame(176, 52, 9, 6, INK)
    c.rect(178, 54, 5, 1, RED)
    palm_pot(c, 22, 40)
    palm_pot(c, 234, 40)
    caption(c, 80, "Bring the problem. The coffee's on me")
    css = (
        ".cur{animation:cu 1s step-end infinite}@keyframes cu{0%{opacity:1}50%{opacity:0}}"
        ".a0,.b1{animation:cu 1.2s step-end infinite}"
        ".a1,.b0{animation:cu 1.2s step-end infinite reverse}"
    )
    return c, css


def write(name, c, title, css):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg(c, title, css))


if __name__ == "__main__":
    c, css = office()
    write("office.svg", c, "A pixel-art staff pass: Fadwa Ali, Tech Lead, Forward Deployed Engineer, Riyadh, here to fix the real problem. Behind it, a desk by a window over the Riyadh skyline at sunset, with a laptop typing code, a phone app and a cup of coffee.", css)
    c, css = tools()
    write("tools.svg", c, "A pin board of tools: TypeScript, JavaScript, Dart, PHP, Python, SQL, Vue, Nuxt, React, Next.js, Flutter, Tailwind, Node.js, Fastify, Laravel, Prisma, Keycloak, MySQL, PostgreSQL, Firebase, OpenSearch, AWS Lambda, API Gateway, S3, Serverless, Docker, Cypress, i18n and RTL, Stripe, CI/CD and Jira. The caption says: pick the tool after you know the problem.", css)
    c, css = seat()
    write("seat.svg", c, "A table by an arched window at sunset with a laptop, two cups of coffee and an empty chair. The caption says: bring the problem, the coffee is on me.", css)
