"""The Night Watch's pictures, drawn from code so they stay alike.

    python tools/draw.py            writes pictures/<name>.svg

Rooms are 800 x 500, things 100 x 100 (adventure.json "at" is the top left
corner and the size). Night in a museum: deep blue walls, moonlight, spotlights
on the exhibits. The radio has two pictures, lit while old Bertha speaks.
Plain SVG: no scripts, no animation, no images inside - so they show on every
screen.
"""
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "pictures"
random.seed(7)


def svg(w, h, *parts):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            + "".join(parts) + "</svg>\n")


def thing(*parts):
    return svg(100, 100, *parts)


def grad(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def glow(id_, colour):
    return (f'<defs><radialGradient id="{id_}"><stop offset="0" stop-color="{colour}" stop-opacity="0.55"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient></defs>')


def wall(top="#1a237e", bottom="#0d1442", id_="wall"):
    return grad(id_, top, bottom) + f'<rect width="800" height="500" fill="url(#{id_})"/>'


def marble(y=390, a="#3949ab", b="#283593"):
    out = [f'<rect y="{y}" width="800" height="{500 - y}" fill="{a}"/>']
    for i, x in enumerate(range(0, 800, 80)):
        for j, yy in enumerate(range(y, 500, 40)):
            if (i + j) % 2:
                out.append(f'<rect x="{x}" y="{yy}" width="80" height="40" fill="{b}"/>')
    return "".join(out)


def spot(cx, cy=250, r=230, colour="#fff8e1", id_="spot"):
    return glow(id_, colour) + f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.9:.0f}" fill="url(#{id_})"/>'


def moon_window(x, y, w=120, h=160):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w / 2}" fill="#0a0f2c" stroke="#5c6bc0" stroke-width="6"/>'
            f'<circle cx="{x + w * 0.65}" cy="{y + h * 0.3}" r="{w * 0.16}" fill="#fff9c4"/>'
            + "".join(f'<circle cx="{x + random.randint(10, w - 10)}" cy="{y + random.randint(20, h - 10)}" r="1.5" fill="#fff"/>'
                      for _ in range(8))
            + f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h * 0.55} H{x + w}" stroke="#5c6bc0" stroke-width="4"/>')


def doorway(x, y=230, w=110, h=160, colour="#0a0f2c", frame="#7986cb"):
    return (f'<path d="M{x} {y + h} V{y + w / 2} A{w / 2} {w / 2} 0 0 1 {x + w} {y + w / 2} V{y + h} Z" fill="{colour}" stroke="{frame}" stroke-width="6"/>')


def column(x, y=120, h=270, colour="#c5cae9"):
    return (f'<rect x="{x - 18}" y="{y}" width="36" height="{h}" fill="{colour}"/>'
            f'<rect x="{x - 26}" y="{y - 14}" width="52" height="16" fill="{colour}"/>'
            f'<rect x="{x - 26}" y="{y + h - 4}" width="52" height="16" fill="{colour}"/>'
            + "".join(f'<path d="M{x + d} {y + 4} V{y + h - 4}" stroke="#9fa8da" stroke-width="2"/>' for d in (-9, 0, 9)))


def plinth(x, y=330, w=180, h=60, colour="#5c6bc0"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{colour}"/><rect x="{x - 8}" y="{y - 8}" width="{w + 16}" height="10" fill="#7986cb"/>'


def label(x, y, text_w=60):
    return f'<rect x="{x}" y="{y}" width="{text_w}" height="18" rx="3" fill="#e8eaf6"/><path d="M{x + 8} {y + 9} H{x + text_w - 8}" stroke="#9fa8da" stroke-width="3"/>'


def museum(*parts, top="#1a237e", bottom="#0d1442", floor=("#3949ab", "#283593")):
    return svg(800, 500, wall(top, bottom), marble(390, *floor), *parts)


# -- the rooms ---------------------------------------------------------------------

def guardroom():
    screens = "".join(f'<rect x="{230 + 90 * i}" y="90" width="80" height="60" fill="#263238" stroke="#90a4ae" stroke-width="4"/>'
                      f'<rect x="{238 + 90 * i}" y="98" width="64" height="44" fill="{c}"/>'
                      for i, c in enumerate(("#1b5e20", "#004d40", "#1a237e", "#3e2723")))
    return svg(800, 500, wall("#37474f", "#263238"), f'<rect y="390" width="800" height="110" fill="#455a64"/>', screens,
               '<rect x="120" y="290" width="380" height="20" fill="#795548"/><rect x="140" y="310" width="20" height="80" fill="#5d4037"/>'
               '<rect x="460" y="310" width="20" height="80" fill="#5d4037"/>',
               '<rect x="540" y="350" width="200" height="60" fill="#8d6e63"/><path d="M540 350 L560 330 H760 L740 350" fill="#a1887f"/>',
               doorway(20, 220, 90, 170, "#1c262b", "#78909c"))


def canteen():
    return svg(800, 500, wall("#4e342e", "#3e2723"), '<rect y="390" width="800" height="110" fill="#6d4c41"/>',
               '<rect x="520" y="170" width="140" height="220" rx="10" fill="#eceff1"/><path d="M520 260 H660" stroke="#b0bec5" stroke-width="4"/>'
               '<rect x="530" y="200" width="10" height="40" fill="#90a4ae"/><rect x="530" y="270" width="10" height="40" fill="#90a4ae"/>',
               '<rect x="80" y="320" width="360" height="18" fill="#a1887f"/><rect x="100" y="338" width="16" height="52" fill="#795548"/>'
               '<rect x="404" y="338" width="16" height="52" fill="#795548"/>',
               '<rect x="690" y="250" width="90" height="140" fill="#cfd8dc"/><circle cx="735" cy="290" r="18" fill="#37474f"/>',
               '<rect x="80" y="110" width="200" height="16" fill="#8d6e63"/><rect x="300" y="110" width="160" height="16" fill="#8d6e63"/>')


def cloakroom():
    coats = "".join(f'<path d="M{x} 130 L{x - 30} 300 H{x + 30} Z" fill="{c}"/><circle cx="{x}" cy="128" r="6" fill="#bdbdbd"/>'
                    for x, c in ((420, "#5d4037"), (500, "#283593"), (580, "#b71c1c"), (660, "#2e7d32"), (740, "#616161")))
    return svg(800, 500, wall("#3e2723", "#1b0f0c"), '<rect y="390" width="800" height="110" fill="#5d4037"/>',
               '<rect x="380" y="118" width="400" height="10" fill="#9e9e9e"/>', coats,
               '<rect x="40" y="340" width="300" height="50" fill="#8d6e63"/><rect x="30" y="330" width="320" height="12" fill="#a1887f"/>')


def giftshop():
    shelves = "".join(f'<rect x="60" y="{y}" width="680" height="10" fill="#8d6e63"/>' for y in (170, 260, 350))
    toys = "".join(f'<rect x="{x}" y="{y - 30}" width="24" height="30" rx="4" fill="{random.choice(["#e91e63", "#ffc107", "#03a9f4", "#8bc34a", "#ff5722"])}"/>'
                   for y in (170, 260) for x in range(80, 720, 46))
    return svg(800, 500, wall("#4a148c", "#2a0a55"), marble(390, "#6a1b9a", "#4a148c"), shelves, toys,
               '<path d="M300 40 H500 L480 80 H320 Z" fill="#ffc107"/>')


def office():
    return svg(800, 500, grad("dawn", "#ffb74d", "#fff3e0"), '<rect width="800" height="500" fill="url(#dawn)"/>',
               '<rect x="250" y="60" width="300" height="220" fill="#ffe0b2" stroke="#6d4c41" stroke-width="10"/>'
               '<circle cx="400" cy="250" r="70" fill="#ff9800"/><rect x="250" y="250" width="300" height="30" fill="#ffcc80"/>'
               '<path d="M400 60 V280 M250 170 H550" stroke="#6d4c41" stroke-width="6"/>',
               '<rect y="390" width="800" height="110" fill="#8d6e63"/>',
               '<rect x="200" y="330" width="400" height="24" fill="#5d4037"/><rect x="220" y="354" width="24" height="40" fill="#4e342e"/>'
               '<rect x="556" y="354" width="24" height="40" fill="#4e342e"/>')


def entrance():
    return museum('<path d="M200 0 A200 120 0 0 1 600 0 V40 H200 Z" fill="#283593"/>',
                  column(90), column(710), spot(560, 250, 230), plinth(450, 360, 240, 30),
                  '<rect x="60" y="330" width="220" height="60" fill="#5c6bc0"/><rect x="50" y="320" width="240" height="12" fill="#9fa8da"/>',
                  doorway(330, 230, 100, 160))


def egypt():
    return museum('<path d="M0 390 L150 200 L300 390 Z M220 390 L360 230 L500 390 Z" fill="#6d4c41" opacity="0.5"/>',
                  "".join(f'<rect x="{x}" y="60" width="40" height="120" fill="none" stroke="#ffb300" stroke-width="3"/>'
                          f'<circle cx="{x + 20}" cy="90" r="10" fill="#ffb300"/>' for x in range(60, 360, 70)),
                  spot(560), '<rect x="470" y="330" width="220" height="60" fill="#a1887f"/><rect x="460" y="320" width="240" height="14" fill="#8d6e63"/>',
                  top="#5d4037", bottom="#3e2723", floor=("#d7ccc8", "#bcaaa4"))


def vikinghall():
    shields = "".join(f'<circle cx="{x}" cy="300" r="22" fill="{c}" stroke="#ffd54f" stroke-width="4"/>'
                      for x, c in zip(range(180, 640, 60), ["#c62828", "#1565c0", "#f9a825", "#2e7d32"] * 3))
    return museum(spot(420, 260, 300),
                  '<path d="M100 300 Q400 420 700 300 L660 360 Q400 440 140 360 Z" fill="#6d4c41"/>'
                  '<path d="M100 300 Q70 220 110 180 Q130 220 120 260" fill="#6d4c41"/><circle cx="108" cy="196" r="5" fill="#ffd54f"/>'
                  '<rect x="395" y="60" width="10" height="250" fill="#5d4037"/><path d="M405 70 L560 120 L405 220 Z" fill="#ef9a9a"/>'
                  '<path d="M405 100 L520 130 M405 160 L520 140" stroke="#c62828" stroke-width="6"/>', shields)


def wax():
    lamps = "".join(f'<path d="M{x} 0 V40 M{x - 30} 70 L{x} 40 L{x + 30} 70 Z" stroke="#9e9e9e" stroke-width="4" fill="#fdd835"/>'
                    for x in (200, 400, 600))
    return museum(lamps, spot(400, 270, 330, "#fff59d"),
                  "".join(plinth(x, 350, 120, 40) for x in (90, 340, 590)),
                  '<path d="M0 0 H80 V500 H0 Z M720 0 H800 V500 H720 Z" fill="#b71c1c"/>')


def stoneage():
    paint = ('<path d="M120 150 q30 -30 70 0 q10 25 -10 30 h-50 q-15 -5 -10 -30z" fill="#bf360c"/>'
             '<path d="M300 120 q50 -40 100 0 q10 40 -20 40 h-60 q-30 0 -20 -40z" fill="#8d6e63"/>'
             '<path d="M520 160 l20 -30 l20 30 M540 130 v40" stroke="#bf360c" stroke-width="5" fill="none"/>')
    rocks = '<path d="M0 0 H800 V60 Q700 110 600 70 Q480 30 380 80 Q260 120 160 70 Q60 30 0 80 Z" fill="#3e2723"/>'
    return svg(800, 500, wall("#4e342e", "#2b1d18"), '<path d="M0 390 Q400 360 800 390 V500 H0 Z" fill="#5d4037"/>',
               rocks, paint, '<ellipse cx="300" cy="380" rx="60" ry="14" fill="#212121"/>'
               '<path d="M260 380 l20 -30 l15 25 l15 -35 l20 40" stroke="#424242" stroke-width="6" fill="none"/>')


def knighthall():
    banners = "".join(f'<path d="M{x} 40 H{x + 60} V160 L{x + 30} 140 L{x} 160 Z" fill="{c}"/>'
                      f'<circle cx="{x + 30}" cy="90" r="14" fill="#ffd54f"/>' for x, c in ((80, "#c62828"), (250, "#1565c0"), (500, "#2e7d32"), (660, "#6a1b9a")))
    swords = "".join(f'<path d="M{x} 200 l40 120 M{x + 40} 200 l-40 120" stroke="#cfd8dc" stroke-width="6"/>' for x in (100, 660))
    return museum(banners, swords, spot(450, 270, 300), top="#263238", bottom="#11191d", floor=("#546e7a", "#37474f"))


def napoleonhall():
    maps = "".join(f'<rect x="{x}" y="70" width="140" height="100" fill="#fff3e0" stroke="#8d6e63" stroke-width="6"/>'
                   f'<path d="M{x + 20} {120} q30 -30 60 0 t50 -10" stroke="#a1887f" stroke-width="4" fill="none"/>' for x in (60, 240))
    cannon = ('<rect x="60" y="320" width="160" height="40" rx="18" fill="#424242" transform="rotate(-12 140 340)"/>'
              '<circle cx="110" cy="370" r="28" fill="#6d4c41" stroke="#3e2723" stroke-width="6"/><circle cx="190" cy="370" r="28" fill="#6d4c41" stroke="#3e2723" stroke-width="6"/>')
    return museum(maps, cannon, spot(560), '<rect x="490" y="350" width="120" height="40" fill="#8d6e63"/>',
                  top="#4e342e", bottom="#2b1d18", floor=("#795548", "#5d4037"))


def space():
    stars = "".join(f'<circle cx="{random.randint(0, 800)}" cy="{random.randint(0, 380)}" r="{random.choice((1, 1.5, 2))}" fill="#fff"/>' for _ in range(90))
    rocket = ('<path d="M160 120 Q190 60 220 120 V320 H160 Z" fill="#eceff1"/><circle cx="190" cy="170" r="16" fill="#4fc3f7" stroke="#90a4ae" stroke-width="4"/>'
              '<path d="M160 260 L130 330 H160 Z M220 260 L250 330 H220 Z" fill="#e53935"/><path d="M168 320 L180 360 H200 L212 320 Z" fill="#ff9800"/>')
    return svg(800, 500, wall("#000020", "#0d1442"), stars, marble(390, "#263238", "#1c262b"), rocket,
               '<circle cx="650" cy="110" r="50" fill="#cfd8dc"/><circle cx="635" cy="95" r="10" fill="#b0bec5"/><circle cx="670" cy="125" r="7" fill="#b0bec5"/>',
               '<circle cx="320" cy="370" r="22" fill="#9e9e9e"/>')


def tigerhall():
    return museum('<path d="M0 300 L120 200 L220 280 L330 180 L460 290 L560 210 L700 300 L800 260 V390 H0 Z" fill="#e3f2fd" opacity="0.6"/>',
                  '<path d="M80 330 q0 -90 90 -90 q90 0 90 90 z" fill="#6d4c41"/><path d="M80 300 q-30 30 -10 70" stroke="#efebe9" stroke-width="10" fill="none"/>'
                  '<rect x="95" y="320" width="24" height="60" fill="#5d4037"/><rect x="215" y="320" width="24" height="60" fill="#5d4037"/>',
                  spot(560), top="#37474f", bottom="#1c262b", floor=("#b0bec5", "#90a4ae"))


def insects():
    cases = "".join(f'<rect x="{x}" y="80" width="120" height="90" fill="#263238" stroke="#b0bec5" stroke-width="5"/>'
                    + "".join(f'<circle cx="{x + 20 + 25 * i}" cy="{110 + 25 * (i % 2)}" r="7" fill="{c}"/>' for i, c in enumerate(("#ffeb3b", "#e91e63", "#4caf50", "#03a9f4")))
                    for x in (60, 620))
    return museum(cases, spot(520, 260, 260, "#fff59d"),
                  '<path d="M460 380 Q440 260 520 230 Q600 260 580 380 Z" fill="#ffb300"/>'
                  + "".join(f'<path d="M455 {y} H585" stroke="#e65100" stroke-width="5"/>' for y in (280, 310, 340)) +
                  '<ellipse cx="520" cy="350" rx="14" ry="10" fill="#4e342e"/>',
                  top="#33691e", bottom="#1b3a10", floor=("#689f38", "#558b2f"))


def aquarium():
    bubbles = "".join(f'<circle cx="{random.randint(330, 760)}" cy="{random.randint(60, 360)}" r="{random.randint(3, 8)}" fill="none" stroke="#b3e5fc" stroke-width="2"/>' for _ in range(25))
    fish = "".join(f'<path d="M{x} {y} q20 -14 40 0 q-20 14 -40 0 z M{x + 40} {y} l12 -9 v18 z" fill="{c}"/>'
                   for x, y, c in ((60, 140, "#ff9800"), (150, 220, "#ffeb3b"), (80, 300, "#e91e63")))
    return svg(800, 500, wall("#01579b", "#002f6c"), '<rect x="320" y="40" width="460" height="350" fill="#0277bd" stroke="#b0bec5" stroke-width="8"/>',
               '<rect x="30" y="80" width="250" height="280" fill="#0288d1" stroke="#b0bec5" stroke-width="8"/>', fish, bubbles,
               '<path d="M330 390 Q400 350 460 390 Q520 340 600 390 Q680 350 770 390" fill="#ffcc80"/>',
               marble(390, "#0277bd", "#01579b"))


def gallery():
    frames = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#ffb300" stroke-width="10"/>'
                     for x, y, w, h, c in ((60, 70, 140, 110, "#4caf50"), (60, 220, 140, 110, "#ff7043"), (620, 80, 130, 170, "#5c6bc0")))
    return museum(frames, spot(500, 220, 240), '<rect x="220" y="350" width="140" height="30" rx="10" fill="#c62828"/>',
                  top="#880e4f", bottom="#4a0a2c", floor=("#ad1457", "#880e4f"))


def machines():
    def gear(cx, cy, r, c):
        teeth = "".join(f'<rect x="{cx - 6}" y="{cy - r - 10}" width="12" height="20" fill="{c}" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 30))
        return teeth + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/><circle cx="{cx}" cy="{cy}" r="{r / 3:.0f}" fill="#263238"/>'
    pipes = '<path d="M0 90 H300 V200 M500 60 V140 H800" stroke="#8d6e63" stroke-width="18" fill="none"/>'
    return museum(pipes, gear(120, 220, 50, "#78909c"), gear(220, 300, 34, "#90a4ae"), gear(700, 260, 44, "#78909c"), spot(520),
                  top="#3e2723", bottom="#1b0f0c", floor=("#5d4037", "#4e342e"))


def polar():
    snow = "".join(f'<circle cx="{random.randint(0, 800)}" cy="{random.randint(0, 380)}" r="2.5" fill="#fff" opacity="0.8"/>' for _ in range(60))
    return svg(800, 500, wall("#4fc3f7", "#e1f5fe"), snow, marble(390, "#e3f2fd", "#bbdefb"),
               '<path d="M330 390 L400 250 L470 230 L560 280 L640 390 Z" fill="#ffffff" stroke="#b3e5fc" stroke-width="4"/>'
               '<path d="M400 250 L430 320 L470 230" stroke="#b3e5fc" stroke-width="4" fill="none"/>',
               '<path d="M40 390 L120 300 L200 390 Z M640 390 L720 320 L790 390 Z" fill="#e1f5fe"/>')


ROOMS = {"guardroom": guardroom, "canteen": canteen, "cloakroom": cloakroom, "giftshop": giftshop, "office": office,
         "entrance": entrance, "egypt": egypt, "vikinghall": vikinghall, "wax": wax, "stoneage": stoneage,
         "knighthall": knighthall, "napoleonhall": napoleonhall, "space": space, "tigerhall": tigerhall,
         "insects": insects, "aquarium": aquarium, "gallery": gallery, "machines": machines, "polar": polar}

# -- the exhibits (100 x 100) -----------------------------------------------------------

BONE = "#eceff1"


def trex():
    ribs = "".join(f'<path d="M{x} 40 q-4 18 0 30" stroke="{BONE}" stroke-width="3" fill="none"/>' for x in range(40, 66, 6))
    return thing('<path d="M15 60 Q35 30 70 38 L92 34" stroke="#eceff1" stroke-width="5" fill="none"/>',
                 '<path d="M70 38 Q78 18 92 20 Q100 24 96 34 L80 36" fill="#eceff1"/><circle cx="88" cy="25" r="2.5" fill="#1a237e"/>'
                 '<path d="M82 34 l2 4 l3 -4 l3 4" stroke="#1a237e" stroke-width="1.5" fill="none"/>', ribs,
                 '<path d="M48 70 L42 96 M62 70 L66 96 M70 46 l8 10" stroke="#eceff1" stroke-width="5"/>'
                 '<path d="M38 96 h10 M62 96 h10" stroke="#eceff1" stroke-width="4"/>')


def mummy():
    wraps = "".join(f'<path d="M30 {y} L70 {y + 6}" stroke="#bcaaa4" stroke-width="2"/>' for y in range(20, 92, 8))
    return thing('<rect x="30" y="14" width="40" height="80" rx="18" fill="#efebe9"/>', wraps,
                 '<circle cx="43" cy="30" r="4" fill="#ffeb3b"/><circle cx="57" cy="30" r="4" fill="#ffeb3b"/>'
                 '<path d="M70 50 Q90 60 82 80" stroke="#efebe9" stroke-width="4" fill="none"/>')


def person(body, head="#ffcc99", hat="", extra=""):
    return thing(f'<rect x="34" y="40" width="32" height="40" rx="8" fill="{body}"/>'
                 f'<rect x="36" y="78" width="11" height="20" fill="#37474f"/><rect x="53" y="78" width="11" height="20" fill="#37474f"/>'
                 f'<circle cx="50" cy="28" r="14" fill="{head}"/><circle cx="45" cy="27" r="2" fill="#212121"/><circle cx="55" cy="27" r="2" fill="#212121"/>'
                 f'{hat}{extra}')


def vikings():
    return person("#6d4c41", hat='<path d="M36 22 Q50 6 64 22 Z" fill="#9e9e9e"/><path d="M36 20 q-10 -10 -6 -18 M64 20 q10 -10 6 -18" stroke="#fff8e1" stroke-width="4" fill="none"/>',
                  extra='<path d="M40 34 q10 14 20 0" fill="#ff8f00"/><circle cx="24" cy="58" r="14" fill="#c62828" stroke="#ffd54f" stroke-width="3"/>')


def waxworks():
    return person("#7b1fa2", head="#ffe0b2", hat='<path d="M38 16 L42 6 L46 14 L50 4 L54 14 L58 6 L62 16 Z" fill="#ffc107"/>',
                  extra='<path d="M48 34 q2 10 0 16" stroke="#ffe0b2" stroke-width="4"/><circle cx="48" cy="54" r="3" fill="#ffe0b2"/>'
                        '<path d="M30 96 q20 -6 40 0" stroke="#ffe0b2" stroke-width="5" fill="none"/>')


def caveman():
    return person("#8d6e63", head="#d2a679", hat='<path d="M36 22 Q50 2 64 22 Q60 14 50 14 Q40 14 36 22" fill="#4e342e"/>',
                  extra='<path d="M66 50 L84 24" stroke="#5d4037" stroke-width="7"/><circle cx="85" cy="22" r="8" fill="#6d4c41"/>')


def knights():
    one = ('<rect x="{x}" y="34" width="22" height="44" rx="5" fill="#b0bec5"/><rect x="{x2}" y="12" width="18" height="22" rx="4" fill="#cfd8dc"/>'
           '<path d="M{x3} 22 h12" stroke="#263238" stroke-width="3"/><rect x="{x4}" y="78" width="7" height="18" fill="#90a4ae"/><rect x="{x5}" y="78" width="7" height="18" fill="#90a4ae"/>')
    a = one.format(x=18, x2=20, x3=23, x4=20, x5=31)
    b = one.format(x=60, x2=62, x3=65, x4=62, x5=73)
    return thing(a, b, '<path d="M38 20 L64 70 M62 20 L36 70" stroke="#eceff1" stroke-width="4"/>')


def napoleon():
    return person("#1a237e", hat='<path d="M30 18 Q50 0 70 18 Q50 12 30 18 Z" fill="#212121"/><circle cx="50" cy="12" r="3" fill="#e53935"/>',
                  extra='<path d="M34 46 h32" stroke="#ffd54f" stroke-width="3"/><path d="M50 50 l6 8" stroke="#eceff1" stroke-width="4"/>')


def astronaut():
    return thing('<rect x="30" y="38" width="40" height="40" rx="10" fill="#eceff1"/><circle cx="50" cy="28" r="18" fill="#eceff1"/>'
                 '<circle cx="50" cy="28" r="12" fill="#4fc3f7"/><path d="M30 46 L14 34 M70 46 L86 34" stroke="#eceff1" stroke-width="8"/>'
                 '<rect x="32" y="76" width="14" height="18" fill="#78909c"/><rect x="54" y="76" width="14" height="18" fill="#78909c"/>'
                 '<rect x="42" y="48" width="16" height="10" fill="#e53935"/>')


def tiger():
    stripes = "".join(f'<path d="M{x} 40 q4 10 0 22" stroke="#3e2723" stroke-width="3" fill="none"/>' for x in (30, 42, 54, 66))
    return thing('<ellipse cx="50" cy="55" rx="34" ry="18" fill="#ff9800"/>', stripes,
                 '<circle cx="82" cy="42" r="14" fill="#ff9800"/><path d="M76 50 v14 M86 50 v14" stroke="#fff" stroke-width="3"/>'
                 '<circle cx="80" cy="38" r="2" fill="#212121"/><circle cx="87" cy="38" r="2" fill="#212121"/>'
                 '<rect x="24" y="66" width="8" height="24" fill="#ff9800"/><rect x="62" y="66" width="8" height="24" fill="#ff9800"/>'
                 '<path d="M16 50 Q2 40 8 26" stroke="#ff9800" stroke-width="5" fill="none"/>')


def bees():
    one = lambda x, y: (f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#ffc107"/><path d="M{x - 2} {y - 5} v10 M{x + 2} {y - 5} v10" stroke="#212121" stroke-width="2"/>'
                        f'<ellipse cx="{x - 2}" cy="{y - 7}" rx="4" ry="3" fill="#e1f5fe" opacity="0.9"/>')
    return thing("".join(one(random.randint(15, 85), random.randint(15, 85)) for _ in range(12)))


def octopus():
    arms = "".join(f'<path d="M{50 + d} 55 Q{50 + d * 2.4} 80 {50 + d * 3} 95" stroke="#ab47bc" stroke-width="6" fill="none"/>' for d in (-12, -6, 0, 6, 12, -15, 15))
    return thing(arms, '<ellipse cx="50" cy="40" rx="26" ry="24" fill="#ab47bc"/><circle cx="42" cy="40" r="5" fill="#fff"/><circle cx="58" cy="40" r="5" fill="#fff"/>'
                 '<circle cx="42" cy="41" r="2" fill="#212121"/><circle cx="58" cy="41" r="2" fill="#212121"/>')


def painting():
    return thing('<rect x="10" y="6" width="80" height="88" fill="#6d4c41" stroke="#ffb300" stroke-width="7"/>'
                 '<rect x="16" y="12" width="68" height="76" fill="#558b2f"/>'
                 '<path d="M30 88 Q50 50 70 88 Z" fill="#3e2723"/><ellipse cx="50" cy="42" rx="13" ry="16" fill="#ffe0b2"/>'
                 '<path d="M36 40 Q50 18 64 40 Q64 64 60 70 M36 40 Q36 64 40 70" stroke="#3e2723" stroke-width="5" fill="none"/>'
                 '<path d="M45 50 q5 3 10 0" stroke="#5d4037" stroke-width="2" fill="none"/>')


def engine():
    return thing('<rect x="10" y="44" width="60" height="36" rx="16" fill="#37474f"/><rect x="66" y="30" width="16" height="50" fill="#455a64"/>'
                 '<circle cx="28" cy="84" r="12" fill="#6d4c41" stroke="#3e2723" stroke-width="3"/><circle cx="58" cy="84" r="12" fill="#6d4c41" stroke="#3e2723" stroke-width="3"/>'
                 '<rect x="20" y="24" width="12" height="22" fill="#455a64"/>'
                 '<circle cx="26" cy="14" r="8" fill="#eceff1" opacity="0.8"/><circle cx="36" cy="8" r="6" fill="#eceff1" opacity="0.7"/>'
                 '<path d="M82 40 q10 -4 14 4" stroke="#eceff1" stroke-width="4" fill="none"/>')


def polarbear():
    return thing('<ellipse cx="46" cy="58" rx="32" ry="22" fill="#fafafa" stroke="#cfd8dc" stroke-width="2"/>'
                 '<circle cx="78" cy="44" r="14" fill="#fafafa" stroke="#cfd8dc" stroke-width="2"/><circle cx="72" cy="32" r="4" fill="#fafafa" stroke="#cfd8dc"/>'
                 '<circle cx="80" cy="42" r="2" fill="#212121"/><circle cx="90" cy="46" r="2.5" fill="#212121"/>'
                 '<rect x="22" y="70" width="12" height="22" rx="4" fill="#fafafa"/><rect x="54" y="70" width="12" height="22" rx="4" fill="#fafafa"/>')


# -- the small things -------------------------------------------------------------------

SMALL = {
    "flashlight": '<rect x="20" y="40" width="50" height="20" rx="5" fill="#424242"/><path d="M70 36 H82 V64 H70 Z" fill="#616161"/>'
                  '<path d="M82 40 L100 28 V72 L82 60 Z" fill="#fff59d" opacity="0.8"/><rect x="36" y="44" width="10" height="5" fill="#e53935"/>',
    "whistle": '<rect x="20" y="40" width="50" height="24" rx="12" fill="#cfd8dc"/><rect x="62" y="40" width="22" height="12" fill="#b0bec5"/>'
               '<circle cx="36" cy="52" r="7" fill="#90a4ae"/><path d="M20 52 Q8 70 20 86" stroke="#e53935" stroke-width="3" fill="none"/>',
    "lostbox": '<path d="M10 40 H90 V90 H10 Z" fill="#a1887f"/><path d="M10 40 L22 26 H78 L90 40" fill="#bcaaa4"/>'
               '<rect x="34" y="54" width="32" height="12" fill="#efebe9"/><path d="M38 60 H62" stroke="#8d6e63" stroke-width="2"/>',
    "comic": '<rect x="20" y="14" width="60" height="76" fill="#ffeb3b" stroke="#f57f17" stroke-width="3"/>'
             '<rect x="26" y="20" width="48" height="26" fill="#03a9f4"/><circle cx="50" cy="62" r="12" fill="#ff9800"/>'
             '<path d="M42 52 l4 -8 l4 8 M54 52 l4 -8 l4 8" fill="#ff9800"/><path d="M44 74 h12" stroke="#212121" stroke-width="3"/>',
    "compass": '<circle cx="50" cy="50" r="36" fill="#ffb300" stroke="#8d6e63" stroke-width="5"/><circle cx="50" cy="50" r="28" fill="#fff8e1"/>'
               '<path d="M50 24 L56 50 L50 76 L44 50 Z" fill="#e53935"/><path d="M50 50 L56 50 L50 76 L44 50 Z" fill="#455a64"/>',
    "harmonica": '<rect x="10" y="38" width="80" height="26" rx="4" fill="#cfd8dc"/><rect x="10" y="46" width="80" height="10" fill="#1565c0"/>'
                 + "".join(f'<rect x="{x}" y="48" width="5" height="6" fill="#0d47a1"/>' for x in range(16, 88, 9)),
    "director_note": '<rect x="20" y="16" width="60" height="70" fill="#fffde7" stroke="#bdbdbd" stroke-width="2" transform="rotate(-6 50 50)"/>'
                     + "".join(f'<path d="M28 {y} H72" stroke="#5c6bc0" stroke-width="2" transform="rotate(-6 50 50)"/>' for y in range(28, 80, 9)),
    "sandwich": '<path d="M10 60 L50 30 L90 60 Z" fill="#ffe082"/><path d="M12 62 H88 L84 70 H16 Z" fill="#8bc34a"/>'
                '<path d="M14 70 H86 L82 78 H18 Z" fill="#f48fb1"/><path d="M16 78 H84 L78 86 H22 Z" fill="#ffe082"/>',
    "biscuit": '<path d="M24 40 a10 10 0 1 1 10 -10 h32 a10 10 0 1 1 10 10 v20 a10 10 0 1 1 -10 10 h-32 a10 10 0 1 1 -10 -10 z" fill="#a1887f"/>',
    "ice": '<path d="M20 30 H80 L72 92 H28 Z" fill="#e1f5fe" stroke="#81d4fa" stroke-width="3" opacity="0.9"/>'
           + "".join(f'<rect x="{x}" y="{y}" width="16" height="16" rx="3" fill="#b3e5fc" stroke="#4fc3f7" stroke-width="2"/>' for x, y in ((30, 50), (52, 46), (40, 68), (58, 70))),
    "gum": '<rect x="18" y="34" width="64" height="32" rx="6" fill="#f06292"/><rect x="18" y="44" width="64" height="12" fill="#fce4ec"/>'
           '<path d="M30 50 h40" stroke="#f06292" stroke-width="2"/>',
    "bone": '<path d="M24 40 a10 10 0 1 1 10 -10 l32 32 a10 10 0 1 1 10 10 a10 10 0 1 1 -10 10 l-32 -32 a10 10 0 1 1 -10 -10 z" fill="#efebe9" stroke="#bcaaa4" stroke-width="2"/>',
    "umbrella": '<path d="M10 46 Q50 0 90 46 Q80 38 70 46 Q60 38 50 46 Q40 38 30 46 Q20 38 10 46 Z" fill="#212121"/>'
                '<path d="M50 46 V84 q0 10 -10 10 q-8 0 -8 -8" stroke="#5d4037" stroke-width="4" fill="none"/>',
    "scarf": '<path d="M20 20 Q50 34 80 20 L84 32 Q50 48 16 32 Z" fill="#e53935"/><path d="M60 34 L70 90 L56 92 L50 40" fill="#e53935"/>'
             + "".join(f'<path d="M{x} {y} h14" stroke="#fff" stroke-width="4"/>' for x, y in ((58, 52), (60, 66), (62, 80))),
    "yarn": '<circle cx="50" cy="54" r="32" fill="#fafafa" stroke="#bdbdbd" stroke-width="2"/>'
            '<path d="M24 42 Q50 60 76 42 M22 60 Q50 80 78 60 M34 26 Q46 56 40 84 M60 24 Q52 54 64 84" stroke="#bdbdbd" stroke-width="2" fill="none"/>'
            '<path d="M80 60 Q96 70 86 90" stroke="#bdbdbd" stroke-width="2" fill="none"/>',
    "rope": '<ellipse cx="50" cy="56" rx="38" ry="26" fill="none" stroke="#a1887f" stroke-width="8"/>'
            '<ellipse cx="50" cy="56" rx="24" ry="15" fill="none" stroke="#8d6e63" stroke-width="8"/><path d="M84 66 Q96 80 90 94" stroke="#a1887f" stroke-width="7" fill="none"/>',
    "map": '<path d="M10 20 L36 12 L64 22 L90 14 V80 L64 88 L36 78 L10 86 Z" fill="#fff3e0" stroke="#8d6e63" stroke-width="2"/>'
           '<path d="M36 12 V78 M64 22 V88" stroke="#bcaaa4" stroke-width="2"/><path d="M48 46 l8 8 m0 -8 l-8 8" stroke="#e53935" stroke-width="3"/>',
    "guidebook": '<rect x="22" y="12" width="56" height="78" rx="4" fill="#3949ab"/><rect x="28" y="20" width="44" height="26" fill="#ffd54f"/>'
                 '<path d="M36 36 L50 24 L64 36 Z" fill="#3949ab"/><rect x="32" y="56" width="36" height="5" fill="#c5cae9"/>',
    "ball": '<circle cx="50" cy="52" r="34" fill="#e53935"/><path d="M20 40 Q50 60 80 40" stroke="#fff" stroke-width="5" fill="none"/>'
            '<circle cx="38" cy="36" r="7" fill="#ef9a9a"/>',
    "duck": '<ellipse cx="50" cy="64" rx="34" ry="22" fill="#ffeb3b"/><circle cx="66" cy="36" r="17" fill="#ffeb3b"/>'
            '<path d="M80 36 L96 40 L80 46 Z" fill="#ff9800"/><circle cx="70" cy="32" r="3" fill="#212121"/>'
            '<path d="M30 60 q14 -10 26 4" stroke="#fbc02d" stroke-width="4" fill="none"/>',
    "snowglobe": '<rect x="24" y="76" width="52" height="16" rx="4" fill="#6d4c41"/><circle cx="50" cy="46" r="34" fill="#e1f5fe" stroke="#b3e5fc" stroke-width="3"/>'
                 '<ellipse cx="50" cy="62" rx="16" ry="10" fill="#fff"/><circle cx="60" cy="54" r="6" fill="#fff"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in ((34, 30), (50, 22), (64, 34), (40, 44), (70, 46))),
    "trumpet": '<path d="M10 46 H60 L88 26 V74 L60 54 H10 Z" fill="#ffc107" stroke="#ff8f00" stroke-width="2"/>'
               '<rect x="30" y="34" width="6" height="12" fill="#ff8f00"/><rect x="42" y="34" width="6" height="12" fill="#ff8f00"/>',
    "flag": '<rect x="24" y="10" width="5" height="84" fill="#8d6e63"/><path d="M29 14 Q50 6 70 14 Q86 22 84 30 Q66 40 50 34 Q38 30 29 40 Z" fill="#fafafa" stroke="#bdbdbd" stroke-width="2"/>',
    "glowstick": '<rect x="44" y="10" width="14" height="80" rx="7" fill="#76ff03"/><rect x="40" y="6" width="22" height="88" rx="11" fill="#b2ff59" opacity="0.35"/>',
    "magnet": '<path d="M20 20 V56 A30 30 0 0 0 80 56 V20 H62 V56 A12 12 0 0 1 38 56 V20 Z" fill="#e53935"/>'
              '<rect x="20" y="14" width="18" height="14" fill="#cfd8dc"/><rect x="62" y="14" width="18" height="14" fill="#cfd8dc"/>',
}


def radio(lit):
    light = "#ff5252" if lit else "#5d4037"
    waves = ('<path d="M76 18 q8 8 0 16 M82 12 q14 14 0 28" stroke="#ff8a80" stroke-width="3" fill="none"/>' if lit else "")
    return thing('<rect x="16" y="30" width="56" height="62" rx="8" fill="#37474f"/><rect x="58" y="8" width="5" height="26" fill="#78909c"/>'
                 + "".join(f'<path d="M24 {y} H62" stroke="#263238" stroke-width="3"/>' for y in range(44, 70, 6)) +
                 f'<circle cx="44" cy="80" r="6" fill="{light}"/>' + waves)


EXHIBITS = {"trex": trex, "mummy": mummy, "vikings": vikings, "waxworks": waxworks, "caveman": caveman, "knights": knights,
            "napoleon": napoleon, "astronaut": astronaut, "tiger": tiger, "bees": bees, "octopus": octopus,
            "painting": painting, "engine": engine, "polarbear": polarbear}


def main():
    OUT.mkdir(exist_ok=True)
    pictures = {name: f() for name, f in ROOMS.items()}
    pictures.update({name: f() for name, f in EXHIBITS.items()})
    pictures.update({name: thing(parts) for name, parts in SMALL.items()})
    pictures["radio_on"], pictures["radio_off"] = radio(True), radio(False)
    for name, text in pictures.items():
        (OUT / f"{name}.svg").write_text(text, encoding="utf-8")
    print(len(pictures), "pictures")


if __name__ == "__main__":
    main()
