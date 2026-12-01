"""Rebuild the README images in docs/images/.

    python3 docs/images/src/build.py            # everything
    python3 docs/images/src/build.py svg        # only write the two SVG sources

What it does
- how-it-works.svg   -> ../how-it-works.png    (1600x520, drawn here)
- social-preview.svg -> ../social-preview.png  (1280x640, drawn here; the three cards
                                                embed the sample PNGs from skills/.../assets/samples)
- ../hero-architecture.png = samples/03_architecture.png scaled to 1600x900 (sips)
- ../gallery/*.png         = every sample PNG scaled to 960x540 (sips)

Needs: Google Chrome (headless screenshot) and macOS `sips`. Standard library only.
Visual language follows skills/academic-schematic-slides/references/visual-system.md.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(IMG))
SAMPLES = os.path.join(ROOT, "skills", "academic-schematic-slides", "assets", "samples")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

FONT = "Inter,'Helvetica Neue',Helvetica,Arial,'Liberation Sans','DejaVu Sans',sans-serif"
INK, MUTED, BLUE, BLUEGREY = "#1F2430", "#5F6773", "#3C5488", "#8491B4"
TEAL, TEAL_T, RED, RED_D, RED_T = "#00A087", "#00806C", "#E64B35", "#B8321F", "#FBE7E3"
VIRIDIS = "#440154 #482878 #3e4989 #31688e #26828e #1f9e89 #35b779 #6ece58 #b5de2b #fde725".split()


def head(w, h, extra_defs=""):
    stops = "".join(f"<stop offset='{i / 9:.3f}' stop-color='{c}'/>" for i, c in enumerate(VIRIDIS))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='{w}' height='{h}' "
            f"viewBox='0 0 {w} {h}'><style>text{{font-family:{FONT};font-kerning:none;font-variant-ligatures:none;"
            f"text-rendering:geometricPrecision}}</style><defs><linearGradient id='vir' x1='0' y1='0' x2='1' y2='1'>"
            f"{stops}</linearGradient>{extra_defs}</defs><rect width='{w}' height='{h}' fill='#FFFFFF'/>")


def text(x, y, s, size, weight=500, fill=MUTED, anchor="start", extra=""):
    return (f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{weight}' fill='{fill}' "
            f"text-anchor='{anchor}'{extra} xml:space='preserve'>{s}</text>")


def arrow(x0, y, x1, color=BLUE, sw=2.4):
    hl = 12 + 2.2 * sw
    return (f"<line x1='{x0}' y1='{y}' x2='{x1 - hl + 1}' y2='{y}' stroke='{color}' stroke-width='{sw}'/>"
            f"<polygon points='{x1},{y} {x1 - hl},{y - hl * 0.42:.1f} {x1 - hl},{y + hl * 0.42:.1f}' fill='{color}'/>")


def bar(x, y, w, h, fill, rx=None):
    rx = h / 2 if rx is None else rx
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}'/>"


# ---------------------------------------------------------------- how-it-works
def how_it_works():
    W, H = 1600, 520
    o = [head(W, H)]
    # zones: a = build (inference blue tint), b = review (neutral)
    o.append("<rect x='40' y='36' width='990' height='448' rx='12' fill='#EEF1F8' stroke='#B5C0DA' stroke-width='1.5'/>")
    o.append("<rect x='1054' y='36' width='506' height='448' rx='12' fill='#F6F7F9' stroke='#D9DDE4' stroke-width='1.5'/>")
    o.append(text(64, 84, "a", 30, 800, INK) + text(98, 84, "Batch Build", 26, 700, BLUE))
    o.append(text(1078, 84, "b", 30, 800, INK) + text(1112, 84, "Visual Review", 26, 700, MUTED))
    cy, ly = 290, 432
    xs = [130, 380, 630, 900, 1150, 1420]
    labels = ["1 · Outline", "2 · Components", "3 · Script", "4 · SVG per Slide", "5 · Inspect", "6 · Whole Deck"]
    for x, s in zip(xs, labels):
        o.append(text(x, ly, s, 24, 500, MUTED, "middle"))

    # 1 outline: document with check boxes
    x0, y0 = 68, 206
    o.append(f"<rect x='{x0}' y='{y0}' width='124' height='168' rx='8' fill='#FFFFFF' stroke='{BLUE}' stroke-width='1.8'/>")
    o.append(f"<path d='M{x0},{y0 + 14} v-6 a8,8 0 0 1 8,-8 h108 a8,8 0 0 1 8,8 v6 z' fill='{BLUE}'/>")
    for i, (w1, w2) in enumerate(((62, 34), (50, 26), (58, 40), (40, 22))):
        y = y0 + 32 + i * 34
        o.append(f"<rect x='{x0 + 18}' y='{y}' width='17' height='17' rx='3' fill='#FFFFFF' stroke='{BLUE}' stroke-width='1.6'/>")
        o.append(bar(x0 + 44, y + 2, w1, 6, "#9AA6C3") + bar(x0 + 44, y + 11, w2, 4, "#C9CDD4"))

    # 2 shared components: layer stack, vector, MLP, token grid, colour bar
    for i in range(3):
        y = 222 + i * 26
        o.append(f"<polygon points='306,{y} 318,{y - 8} 376,{y - 8} 364,{y}' fill='#F5F6FA' stroke='{BLUEGREY}' stroke-width='1.2' stroke-linejoin='round'/>")
        o.append(f"<polygon points='364,{y} 376,{y - 8} 376,{y + 12} 364,{y + 20}' fill='#C5CCDD' stroke='{BLUEGREY}' stroke-width='1.2' stroke-linejoin='round'/>")
        o.append(f"<rect x='306' y='{y}' width='58' height='20' fill='#E9EDF4' stroke='{BLUEGREY}' stroke-width='1.2'/>")
    for i, c in enumerate(("#C0C8D8", "#4B6191", "#8C9AB9", "#DADFE8", "#6578A1", "#B3BCD0")):
        o.append(f"<rect x='{390 + i * 10}' y='206' width='10' height='50' fill='{c}' stroke='#FFFFFF' stroke-width='0.8'/>")
    o.append(f"<rect x='390' y='206' width='60' height='50' fill='none' stroke='{BLUE}' stroke-width='1.3'/>")
    cols = [(314, (318, 340, 362)), (344, (308, 329, 351, 372)), (374, (329, 351))]
    for (xa, ya), (xb, yb) in zip(cols, cols[1:]):
        for p in ya:
            for q in yb:
                o.append(f"<line x1='{xa}' y1='{p}' x2='{xb}' y2='{q}' stroke='{BLUE}' stroke-width='0.9' opacity='0.45'/>")
    for xa, ya in cols:
        for p in ya:
            o.append(f"<circle cx='{xa}' cy='{p}' r='7' fill='#FFFFFF' stroke='{BLUE}' stroke-width='1.6'/>")
    grid = ["#C0C8D8 #4B6191 #8C9AB9 #E7EAF0".split(), "#7F8FB1 #DADFE8 #586D99 #B3BCD0".split(),
            "#99A6C1 #6578A1 #CDD3E0 #4B6191".split()]
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            o.append(f"<rect x='{392 + c * 15}' y='{296 + r * 13}' width='15' height='13' fill='{col}' stroke='#FFFFFF' stroke-width='0.8'/>")
    o.append(f"<rect x='392' y='296' width='60' height='39' fill='none' stroke='{BLUE}' stroke-width='1.3'/>")
    o.append("<linearGradient id='virh' x1='0' y1='0' x2='1' y2='0'>" +
             "".join(f"<stop offset='{i / 9:.3f}' stop-color='{c}'/>" for i, c in enumerate(VIRIDIS)) + "</linearGradient>")
    o.append(f"<rect x='392' y='346' width='60' height='16' fill='url(#virh)' stroke='{INK}' stroke-width='1'/>")

    # 3 generator script: editor window with code lines
    x0, y0 = 562, 218
    o.append(f"<rect x='{x0}' y='{y0}' width='136' height='144' rx='8' fill='#FFFFFF' stroke='{BLUE}' stroke-width='1.8'/>")
    o.append(f"<path d='M{x0 + 0.9},{y0 + 22} v-14 a7,7 0 0 1 7,-7 h120 a7,7 0 0 1 7,7 v14 z' fill='#DDE2EC'/>")
    o.append(f"<line x1='{x0}' y1='{y0 + 22}' x2='{x0 + 136}' y2='{y0 + 22}' stroke='{BLUE}' stroke-width='1.2'/>")
    for i in range(3):
        o.append(f"<circle cx='{x0 + 14 + i * 12}' cy='{y0 + 11}' r='3.2' fill='{BLUEGREY}'/>")
    code = [(16, 58, "#8491B4"), (30, 70, "#5BC2AE"), (30, 46, "#A3A5A8"), (16, 62, "#8491B4"),
            (30, 82, "#A3A5A8"), (30, 36, "#5BC2AE"), (16, 76, "#8491B4")]
    for i, (dx, w, c) in enumerate(code):
        o.append(bar(x0 + dx, y0 + 34 + i * 16, w, 5, c))

    # 4 one SVG per slide: stacked slide frames
    def slide(x, y, w, h, stroke=BLUE, sw=1.5, content=True):
        s = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='5' fill='#FFFFFF' stroke='{stroke}' stroke-width='{sw}'/>"
        if content:
            u = w / 128
            s += bar(x + 10 * u, y + 10 * u, 32 * u, 5 * u, MUTED)
            s += f"<rect x='{x + 10 * u:.1f}' y='{y + 24 * u:.1f}' width='{24 * u:.1f}' height='{32 * u:.1f}' fill='#BFC5D8' stroke='{BLUEGREY}' stroke-width='1'/>"
            s += f"<rect x='{x + 50 * u:.1f}' y='{y + 24 * u:.1f}' width='{30 * u:.1f}' height='{32 * u:.1f}' fill='#A8DDD3' stroke='{TEAL}' stroke-width='1'/>"
            s += f"<rect x='{x + 88 * u:.1f}' y='{y + 24 * u:.1f}' width='{30 * u:.1f}' height='{32 * u:.1f}' fill='url(#vir)' stroke='{INK}' stroke-width='1'/>"
        return s
    o.append(slide(824, 224, 128, 72, content=False) + slide(838, 238, 128, 72, content=False) + slide(852, 252, 128, 72))

    # 5 inspect: one slide under a magnifier
    o.append(slide(1072, 242, 156, 88, stroke=INK, sw=1.6))
    o.append(f"<line x1='1210' y1='352' x2='1236' y2='380' stroke='{RED}' stroke-width='5' stroke-linecap='round'/>")
    o.append(f"<circle cx='1190' cy='330' r='28' fill='#FFFFFF' fill-opacity='0.75' stroke='{RED}' stroke-width='3'/>")
    o.append(f"<rect x='1170' y='316' width='40' height='26' rx='2' fill='#BFC5D8' stroke='{BLUEGREY}' stroke-width='1'/>")
    o.append(bar(1176, 322, 22, 4, MUTED) + bar(1176, 331, 14, 4, "#8E95A2"))

    # 6 whole deck: contact sheet with a check mark
    pal = [("#BFC5D8", "#DADFE8"), ("#A8DDD3", "#BFC5D8"), ("#C9CDD4", "#8E9BBD")]
    for r in range(3):
        for c in range(3):
            x, y = 1342 + c * 54, 228 + r * 40
            o.append(f"<rect x='{x}' y='{y}' width='48' height='26' rx='3' fill='#FFFFFF' stroke='{BLUE}' stroke-width='1.4'/>")
            o.append(bar(x + 5, y + 5, 12, 3, MUTED))
            a, b = pal[c]
            o.append(f"<rect x='{x + 5}' y='{y + 12}' width='15' height='9' fill='{a}' stroke='{BLUEGREY}' stroke-width='0.8'/>")
            o.append(f"<rect x='{x + 25}' y='{y + 12}' width='15' height='9' fill='{b}' stroke='{BLUEGREY}' stroke-width='0.8'/>")
    o.append("<polyline points='1486,352 1499,365 1520,342' fill='none' stroke='#3B8A5E' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>")

    # flow arrows
    for a, b in ((204, 290), (468, 552), (708, 812), (984, 1062), (1244, 1330)):
        o.append(arrow(a, cy, b))
    # fix loop: from the inspected slide back to the script (orange-red, dashed)
    o.append(f"<polyline points='1150,240 1150,146 630,146 630,197' fill='none' stroke='{RED}' stroke-width='2' stroke-dasharray='7 6'/>")
    o.append(f"<polygon points='630,214 624.5,199 635.5,199' fill='{RED}'/>")
    o.append(f"<rect x='782' y='124' width='216' height='44' rx='22' fill='{RED_T}' stroke='{RED}' stroke-width='1.5'/>")
    o.append(text(890, 154, "Fix + Re-Render", 24, 700, RED_D, "middle"))
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- social preview
def social_preview():
    W, H = 1280, 640
    cards = [("03_architecture.png", 620, 44, 620, 349), ("07_results_chart.png", 620, 420, 300, 169),
             ("08_math_annotated.png", 940, 420, 300, 169)]
    clips = "".join(f"<clipPath id='c{i}'><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='8'/></clipPath>"
                    for i, (_, x, y, w, h) in enumerate(cards))
    o = [head(W, H, clips)]
    o.append(f"<rect x='56' y='151' width='12' height='298' rx='6' fill='{RED}'/>")
    for i, s in enumerate(("Academic", "Schematic", "Slides")):
        o.append(text(95, 196 + i * 65, s, 60, 700, INK))
    o.append(text(96, 389, "Draw the Data", 30, 700, BLUE))
    o.append(text(96, 441, "Journal-Style Slides · Figures", 21, 500, MUTED))
    o.append(text(96, 470, "One SVG per Slide · 1920×1080 PNG", 21, 500, MUTED))
    x = 96
    for label, fill, stroke, col, w in (("Schematic-First", RED_T, "#F1BAB0", RED_D, 155),
                                        ("Typeset Maths", "#EEF1F8", "#B5C0DA", BLUE, 146),
                                        ("Visual Self-Check", "#E3F4F0", "#8FD1C3", TEAL_T, 168)):
        o.append(f"<rect x='{x}' y='500' width='{w}' height='35' rx='17.5' fill='{fill}' stroke='{stroke}' stroke-width='1.2'/>")
        o.append(text(x + w / 2, 523, label, 16, 600, col, "middle"))
        x += w + 10
    rel = os.path.relpath(SAMPLES, HERE)
    for i, (png, x, y, w, h) in enumerate(cards):
        o.append(f"<image x='{x}' y='{y}' width='{w}' height='{w * 9 / 16:.2f}' preserveAspectRatio='none' "
                 f"clip-path='url(#c{i})' xlink:href='{rel}/{png}'/>")
        o.append(f"<rect x='{x + 0.5}' y='{y + 0.5}' width='{w - 1}' height='{h - 1}' rx='8' fill='none' stroke='#D9DDE4' stroke-width='1'/>")
    o.append("</svg>")
    return "".join(o)


def render(svg, png, w, h):
    prof = tempfile.mkdtemp(prefix="chrome-profile-")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", f"--user-data-dir={prof}", f"--window-size={w},{h}",
                    f"--screenshot={png}", "file://" + svg], capture_output=True, check=True)
    shutil.rmtree(prof, ignore_errors=True)


def main():
    only_svg = sys.argv[1:] == ["svg"]
    for name, fn, (w, h) in (("how-it-works", how_it_works, (1600, 520)), ("social-preview", social_preview, (1280, 640))):
        svg = os.path.join(HERE, name + ".svg")
        open(svg, "w").write(fn())
        if not only_svg:
            render(svg, os.path.join(IMG, name + ".png"), w, h)
    if only_svg:
        return
    subprocess.run(["sips", "-z", "900", "1600", os.path.join(SAMPLES, "03_architecture.png"),
                    "--out", os.path.join(IMG, "hero-architecture.png")], capture_output=True, check=True)
    for f in sorted(os.listdir(SAMPLES)):
        if f.endswith(".png"):
            subprocess.run(["sips", "-z", "540", "960", os.path.join(SAMPLES, f),
                            "--out", os.path.join(IMG, "gallery", f)], capture_output=True, check=True)
    print("done")


if __name__ == "__main__":
    main()
