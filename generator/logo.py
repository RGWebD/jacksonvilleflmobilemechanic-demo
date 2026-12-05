"""Vector redraw of the Jacksonville's Best Mobile Mechanic lettering lockup.
Faithful to the FB profile mark: brush-script "jacksonville's", script "best",
hand-lettered caps "MOBILE MECHANIC", gold-foil fill, white drop shadow, burst dashes.
Text converted to paths with fontTools."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg, math, io
from PIL import Image

G = Path(__file__).resolve().parent
ROOT = G.parent
BRAND = ROOT / "brand"; BRAND.mkdir(exist_ok=True)
IMG = ROOT / "site" / "img"; IMG.mkdir(parents=True, exist_ok=True)
F = G / "fonts"
SCRIPT = TTFont(F / "KaushanScript-Regular.ttf")
CAPS = TTFont(F / "AmaticSC-Bold.ttf")

GOLD = ["#FBE7A1", "#E3B64C", "#F6D77E", "#B4852A", "#EBC35F", "#C9962F"]
ASPHALT = "#121315"; CHALK = "#F6F2E8"; RED = "#D3263A"

def text_path(font, text, size, tracking=0.0):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
    s = size / upm; x = 0; d = []
    hmtx = font["hmtx"]
    bp_all = None
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None: continue
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x, 0))
        gs[gname].draw(tp)
        d.append(pen.getCommands())
        x += hmtx[gname][0] * s + tracking * size
    # bounds
    bp = BoundsPen(gs); xx = 0
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None: continue
        tp = TransformPen(bp, (s, 0, 0, -s, xx, 0)); gs[gname].draw(tp)
        xx += hmtx[gname][0] * s + tracking * size
    return " ".join(d), bp.bounds  # bounds: xmin,ymin,xmax,ymax in y-down coords

def placed(font, text, size, cx, cy, width=None, rot=0, tracking=0.0, skew=0):
    d, (x0, y0, x1, y1) = text_path(font, text, size, tracking)
    w = x1 - x0; h = y1 - y0
    sc = (width / w) if width else 1.0
    # transform: translate to center, scale, rotate
    tf = f"translate({cx:.1f} {cy:.1f}) rotate({rot}) skewX({skew}) scale({sc:.4f}) translate({-(x0 + w/2):.1f} {-(y0 + h/2):.1f})"
    return d, tf, (w * sc, h * sc)

def defs(uid):
    stops = "".join(f'<stop offset="{i/(len(GOLD)-1):.2f}" stop-color="{c}"/>' for i, c in enumerate(GOLD))
    return (f'<defs><linearGradient id="gold{uid}" x1="0" y1="0" x2="1" y2="1" gradientUnits="objectBoundingBox">{stops}</linearGradient>'
            f'<linearGradient id="goldv{uid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#FCEBAE"/><stop offset=".45" stop-color="#E2B44A"/><stop offset=".55" stop-color="#C08E2E"/><stop offset="1" stop-color="#F0CC6C"/></linearGradient></defs>')

def lettering(d, tf, fill, shadow, sh=(7, 7), stroke=0):
    out = ""
    st = lambda c: (f' stroke="{c}" stroke-width="{stroke}" stroke-linejoin="round"' if stroke else "")
    if shadow:
        out += f'<path d="{d}" transform="translate({sh[0]} {sh[1]}) {tf}" fill="{shadow}"{st(shadow)}/>'
    out += f'<path d="{d}" transform="{tf}" fill="{fill}"{st(fill)}/>'
    return out

def dash(x1, y1, x2, y2, color, w=11):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'

def burst(cx, cy, rx, ry, angles, length, color, w=11):
    s = ""
    for a in angles:
        r = math.radians(a)
        x1 = cx + rx * math.cos(r); y1 = cy + ry * math.sin(r)
        x2 = cx + (rx + length) * math.cos(r); y2 = cy + (ry + length * ry / rx) * math.sin(r)
        s += dash(x1, y1, x2, y2, color, w)
    return s

def stacked(mode="dark", uid="s"):
    """1000x1000 stacked lockup like the FB mark."""
    fill = f"url(#goldv{uid})" if mode != "mono" else (CHALK if mode == "mono" else ASPHALT)
    shadow = "#FFFFFF" if mode == "dark" else ("#1A1A1A" if mode == "light" else None)
    if mode == "mono-dark": fill, shadow = ASPHALT, None
    if mode == "mono": fill, shadow = CHALK, None
    dcol = "#FFFFFF" if mode == "dark" else (ASPHALT if mode in ("light", "mono-dark") else CHALK)
    gcol = "#E7BC55" if mode in ("dark", "light") else dcol
    body = ""
    d, tf, (w, h) = placed(SCRIPT, "jacksonville's", 200, 500, 345, width=660, rot=-3)
    body += lettering(d, tf, fill, shadow)
    # gold dashes flanking jacksonville's (like original)
    body += burst(500, 345, 365, 95, [200, 180, 160], 64, gcol, 12)
    body += burst(500, 345, 365, 95, [-20, 0, 20], 64, gcol, 12)
    d, tf, (w, h) = placed(SCRIPT, "best", 200, 500, 565, width=230, rot=-4)
    body += lettering(d, tf, fill, shadow)
    body += burst(500, 565, 168, 92, [215, 190, 165, 140, -35, -10, 15, 40], 66, dcol, 11)
    d, tf, (w, h) = placed(CAPS, "MOBILE MECHANIC", 200, 500, 800, width=940, tracking=0.04)
    body += lettering(d, tf, fill, shadow, (6, 6), 9)
    bg = {"dark": f'<rect width="1000" height="1000" fill="{ASPHALT}"/>', "light": f'<rect width="1000" height="1000" fill="{CHALK}"/>'}.get(mode, "")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{defs(uid)}{bg}{body}</svg>'

def stacked_t(mode="dark", uid="t"):
    """transparent stacked (no bg)"""
    s = stacked(mode, uid)
    return s.replace(f'<rect width="1000" height="1000" fill="{ASPHALT}"/>', "").replace(f'<rect width="1000" height="1000" fill="{CHALK}"/>', "")

def horizontal(mode="dark", uid="h"):
    """1400x360: script line on top, caps below, small dashes."""
    fill = f"url(#goldv{uid})"; shadow = "#FFFFFF" if mode == "dark" else "#1A1A1A"
    dcol = "#FFFFFF" if mode == "dark" else ASPHALT
    if mode == "mono": fill, shadow, dcol = CHALK, None, CHALK
    if mode == "mono-dark": fill, shadow, dcol = ASPHALT, None, ASPHALT
    body = ""
    d, tf, _ = placed(SCRIPT, "jacksonville's best", 160, 700, 100, width=860, rot=-2)
    body += lettering(d, tf, fill, shadow, (5, 5))
    body += burst(700, 100, 455, 62, [195, 180, 165, -15, 0, 15], 60, "#E7BC55" if mode in ("dark", "light") else dcol, 10)
    d, tf, _ = placed(CAPS, "MOBILE MECHANIC", 160, 700, 268, width=1180, tracking=0.05)
    body += lettering(d, tf, fill, shadow, (5, 5), 8)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 360">{defs(uid)}{body}</svg>'

def emblem(mode="dark", uid="e"):
    """Round badge for favicon/social: asphalt disc, gold ring, script 'jb' style mark: 'best' + burst."""
    fill = f"url(#goldv{uid})"
    body = f'<circle cx="256" cy="256" r="248" fill="{ASPHALT}"/><circle cx="256" cy="256" r="226" fill="none" stroke="url(#gold{uid})" stroke-width="12"/>'
    d, tf, _ = placed(SCRIPT, "j", 300, 250, 262, width=170, rot=-6)
    body += lettering(d, tf, fill, "#FFFFFF", (7, 7))
    body += burst(256, 256, 120, 120, [200, 180, 160, -20, 0, 20], 52, "#FFFFFF", 14)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{defs(uid)}{body}</svg>'

def write(name, svg, png_w=None, dirs=(BRAND,)):
    for d in dirs:
        (d / f"{name}.svg").write_text(svg)
        if png_w:
            cairosvg.svg2png(bytestring=svg.encode(), write_to=str(d / f"{name}.png"), output_width=png_w)

def sheet():
    from PIL import ImageDraw, ImageFont
    W, H = 2000, 1500
    s = Image.new("RGB", (W, H), "#0D0E10"); dr = ImageDraw.Draw(s)
    def put(path, box, bg):
        x, y, w, h = box; dr.rectangle([x, y, x+w, y+h], fill=bg)
        im = Image.open(path).convert("RGBA"); im.thumbnail((w-60, h-60))
        s.paste(im, (x + (w-im.width)//2, y + (h-im.height)//2), im)
    put(BRAND/"lockup-stacked.png", (40, 40, 760, 760), ASPHALT)
    put(BRAND/"lockup-stacked-light.png", (820, 40, 560, 560), CHALK)
    put(BRAND/"emblem.png", (1400, 40, 560, 560), "#1C1D20")
    put(BRAND/"lockup-horizontal.png", (820, 620, 1140, 340), ASPHALT)
    put(BRAND/"lockup-horizontal-light.png", (40, 820, 760, 300), CHALK)
    put(BRAND/"lockup-horizontal-mono.png", (820, 980, 560, 220), "#2A2B2F")
    put(BRAND/"lockup-horizontal-mono-dark.png", (1400, 980, 560, 220), "#E7BC55")
    x = 40
    for sz in (16, 32, 180):
        im = Image.open(BRAND/f"favicon-{sz}.png").convert("RGBA"); s.paste(im, (x, 1150 + (180-sz)//2), im); x += sz + 40
    sw = [("#121315","Asphalt"),("#1C1D20","Tar"),("#E5B94E","Foil gold"),("#A87A22","Deep gold"),("#F6E3A4","Pale leaf"),("#F6F2E8","Chalk"),("#D3263A","Taillight")]
    try: ft = ImageFont.truetype(str(F/"BarlowCondensed-700.ttf"), 26)
    except Exception: ft = None
    for i,(c,n) in enumerate(sw):
        x0 = 420 + i*225; dr.rectangle([x0, 1240, x0+200, 1400], fill=c, outline="#333")
        dr.text((x0, 1410), f"{n} {c}", fill="#ddd", font=ft)
    s.save(BRAND/"logo-sheet.png")


if __name__ == "__main__":
    write("lockup-stacked-dark", stacked("dark", "a"), 1200, (BRAND, IMG))
    write("lockup-stacked-light", stacked("light", "b"), 1200)
    write("lockup-stacked", stacked_t("dark", "c"), 1200, (BRAND, IMG))
    write("lockup-horizontal", horizontal("dark", "d"), 1400, (BRAND, IMG))
    write("lockup-horizontal-light", horizontal("light", "e2"), 1400)
    write("lockup-horizontal-mono", horizontal("mono", "f"), 1400, (BRAND, IMG))
    write("lockup-horizontal-mono-dark", horizontal("mono-dark", "g"), 1400)
    write("emblem", emblem("dark", "h"), 512, (BRAND, IMG))
    # favicons
    em = emblem("dark", "i")
    for sz in (16, 32, 180, 512):
        cairosvg.svg2png(bytestring=em.encode(), write_to=str(BRAND / f"favicon-{sz}.png"), output_width=sz)
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "favicon.svg").write_text(em)
    Image.open(BRAND / "favicon-180.png").save(ROOT / "site" / "apple-touch-icon.png")
    Image.open(BRAND / "favicon-32.png").save(ROOT / "site" / "favicon-32.png")
    Image.open(BRAND / "favicon-512.png").save(ROOT / "site" / "icon-512.png")
    Image.open(BRAND / "favicon-512.png").save(ROOT / "site" / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    sheet(); print("logo assets written")
