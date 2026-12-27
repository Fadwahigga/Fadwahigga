"""Me, in pixels: long black hair with a middle part, a yellow top, a gold
necklace and my phone in its cream case.

Faces are drawn as the left half and mirrored, then given a few uneven
highlights so the hair does not look stamped.
"""

PAL = {
    "o": "#1e1a2b",  # outline
    "h": "#2a2230",  # hair
    "H": "#4b3e55",  # hair highlight
    "s": "#b07a57",  # skin
    "S": "#8f5d40",  # skin shade
    "l": "#c4906c",  # skin light
    "e": "#f4ece0",  # eye white
    "p": "#1e1a2b",  # pupil
    "m": "#8d4a48",  # lips
    "M": "#a8625c",  # lower lip
    "y": "#f2d16b",  # top
    "Y": "#d6b04a",  # top shade
    "g": "#e2b33c",  # gold
    "c": "#f3ead3",  # phone case
    "C": "#d8ccb0",  # phone case shade
    "k": "#2b2a35",  # camera
    "r": "#f0a34a",  # case sticker
}


def mirror(left, highlights=()):
    rows = [list(r + r[::-1]) for r in left]
    for x, y in highlights:
        if rows[y][x] == "h":
            rows[y][x] = "H"
    return ["".join(r) for r in rows]


# Badge bust, 34 x 34.
BUST = mirror([
    "...........oooooo",
    ".........oohhhhhh",
    "........ohhhhhhhS",
    ".......ohhhhhhhhS",
    "......ohhhhhhhhhs",
    "......ohhhhhhhhss",
    ".....ohhhhhhhssss",
    ".....ohhhhhhsssss",
    ".....ohhhhsssssss",
    ".....ohhhhsooosss",
    ".....ohhhhsssssss",
    ".....ohhhhsooosss",
    ".....ohhhhseppsss",
    ".....ohhhhsssssss",
    ".....ohhhhssssssS",
    ".....ohhhhsssssSs",
    ".....ohhhhllsssss",
    ".....ohhhhsssmsss",
    ".....ohhhhssssmmm",
    ".....ohhhhSssssss",
    ".....ohhhhhoSssss",
    "....ohhhhhhhooSss",
    "....ohhhhhhhhhoSS",
    "....ohhhhhhhhhsss",
    "...ohhhhhhhhyysss",
    "..oyyhhhhhhhyygss",
    ".oyyyhhhhhhhyyygs",
    ".oyyyhhhhhhhyyyyg",
    ".oyyyhhhhhhhYyyyy",
    "oyyyyhhhhhhhYyyyy",
    "oyyyyhhhhhhYyyyyy",
    "oyyyyhhhhhhYyyyyy",
    "oyyyyyhhhhhYyyyyy",
    "oyyyyyhhhhyYyyyyy",
], [(9, 2), (10, 3), (11, 3), (8, 5), (7, 8), (7, 9), (8, 14), (7, 15),
    (7, 20), (8, 26), (7, 27), (26, 6), (26, 16), (25, 17)])

# Where the badge bust's eyes are, for the blink layer.
BUST_EYES = [(11, 11, 3), (20, 11, 3), (11, 12, 3), (20, 12, 3)]

# Upper body at scene scale, 22 wide.
SMALL = mirror([
    ".....oooooo",
    "...oohhhhhh",
    "..ohhhhhhhS",
    "..ohhhhhhss",
    ".ohhhhhssss",
    ".ohhhssssss",
    ".ohhhsoosss",
    ".ohhhssssss",
    ".ohhhsssssS",
    ".ohhhlsssss",
    ".ohhhsssmss",
    ".ohhhssssmm",
    ".ohhhhhoSss",
    ".ohhhhhhoss",
    "oyyhhhhyygs",
    "oyyhhhhyyyg",
    "oyyhhhhyyyy",
    "oyyhhhhYyyy",
    "oyyyhhhYyyy",
    "oyyyhhhYyyy",
], [(4, 2), (5, 2), (3, 4), (2, 7), (3, 11), (17, 3), (18, 8)])

SMALL_EYES = [(6, 6, 2), (14, 6, 2)]

PHONE = [
    "oooooo",
    "occkko",
    "ockkko",
    "occcco",
    "ocrcco",
    "occcro",
    "occcco",
    "oCCCCo",
    "oooooo",
]


def blink(c, x, y, eyes, name="blink"):
    """A layer that closes the eyes for a moment."""
    c.layer(name)
    for ex, ey, w in eyes:
        c.rect(x + ex, y + ey, w, 1, PAL["s"])
    lid = max(ey for _, ey, _ in eyes)
    for ex, ey, w in eyes:
        if ey == lid:
            c.rect(x + ex, y + ey, w, 1, PAL["o"])
    c.base()


def bust(c, x, y, name="blink"):
    c.sprite(x, y, BUST, PAL)
    blink(c, x, y, BUST_EYES, name)


def seated(c, x, y, name="blink"):
    """Head and shoulders; the caller draws whatever is in front."""
    c.sprite(x, y, SMALL, PAL)
    blink(c, x, y, SMALL_EYES, name)


def standing(c, x, y):
    """Full figure holding her phone up for a photo, 38 x 78."""
    P = PAL
    o = P["o"]
    # long dress
    for j in range(32, 75):
        flare = (j - 32) // 10
        x0, x1 = x + 3 - flare, x + 31 + flare
        c.rect(x0, y + j, x1 - x0, 1, P["y"])
        c.px(x0 - 1, y + j, o)
        c.px(x1, y + j, o)
        c.px(x + 20, y + j, P["Y"])
    c.rect(x - 2, y + 75, 38, 1, o)
    c.rect(x + 10, y + 76, 6, 2, o)
    c.rect(x + 19, y + 76, 6, 2, o)
    c.sprite(x, y, BUST, P)
    blink(c, x, y, BUST_EYES)
    # the wrap of the top, folded across
    for k in range(12):
        c.px(x + 12 + k, y + 34 + k, P["Y"])
    # left arm down by her side
    c.rect(x - 1, y + 28, 4, 22, P["y"])
    c.rect(x - 2, y + 28, 1, 22, o)
    c.rect(x + 3, y + 34, 1, 16, P["Y"])
    c.rect(x - 1, y + 50, 4, 3, P["s"])
    c.rect(x - 2, y + 50, 1, 3, o)
    c.rect(x - 1, y + 53, 4, 1, o)
    # right arm raised, holding the phone
    c.rect(x + 33, y + 9, 4, 20, P["y"])
    c.rect(x + 32, y + 9, 1, 18, o)
    c.rect(x + 37, y + 9, 1, 20, o)
    c.rect(x + 33, y + 4, 4, 5, P["s"])
    c.rect(x + 32, y + 4, 1, 5, o)
    c.rect(x + 37, y + 4, 1, 5, o)
    c.sprite(x + 32, y - 5, PHONE, P)
    # a ring and painted nails, as in the photo
    c.px(x + 33, y + 6, P["g"])
    c.px(x + 36, y + 4, P["m"])
