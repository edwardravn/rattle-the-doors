#!/usr/bin/env python3
"""Generate the cover of Rattle the Doors (in the style of the ServiceNow Platform Series).

Usage: python3 tools/make_cover.py [output.png]
Needs Pillow and the TeX Gyre fonts (set TEXGYRE_DIR if they live elsewhere)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 2000, 2829                     # A4 ratio, high-res
MARGIN = 160
BG_TOP = (15, 26, 46)                 # deep navy
BG_BOT = (10, 17, 30)
BAND_FRAC = 0.70                      # accent band starts at 70% height

import os, sys
FONT_DIR = os.environ.get("TEXGYRE_DIR", "/usr/share/texmf/fonts/opentype/public/tex-gyre/")
ADV_BOLD = FONT_DIR + "texgyreadventor-bold.otf"
HEROS    = FONT_DIR + "texgyreheros-regular.otf"
HEROS_B  = FONT_DIR + "texgyreheros-bold.otf"

def hx(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def blend(c1, c2, t):
    return tuple(int(round(c1[i] + (c2[i]-c1[i])*t)) for i in range(3))

def font(path, size):
    return ImageFont.truetype(path, size)

def text_w(draw, s, f, tracking=0):
    if tracking == 0:
        return draw.textlength(s, font=f)
    return sum(draw.textlength(ch, font=f) + tracking for ch in s) - (tracking if s else 0)

def draw_tracked(draw, xy, s, f, fill, tracking):
    x, y = xy
    for ch in s:
        draw.text((x, y), ch, font=f, fill=fill)
        x += draw.textlength(ch, font=f) + tracking

def wrap(draw, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- icons (monoline, within box x0,y0,x1,y1) ----
def icon(draw, kind, box, col, sw=12):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if kind == "doors":
        gap = w * 0.12
        dw = (w - gap) / 2
        for i in range(2):
            dx0 = x0 + i * (dw + gap)
            draw.rounded_rectangle([dx0, y0, dx0 + dw, y1], radius=22, outline=col, width=sw)
            hy = cy
            hx_ = dx0 + dw * (0.78 if i == 0 else 0.22)
            draw.ellipse([hx_-10, hy-10, hx_+10, hy+10], fill=col)
    elif kind == "walls":
        rows = 4
        rh = h / rows
        for r in range(rows):
            ry = y0 + r * rh
            offset = (rh*0.9) if r % 2 else 0
            bx = x0 - offset
            while bx < x1:
                draw.rectangle([max(bx, x0), ry, min(bx + rh*1.8, x1), ry + rh], outline=col, width=max(6, sw-4))
                bx += rh*1.8
    elif kind == "check":
        rows = 3
        rh = h / rows
        for r in range(rows):
            ry = y0 + r*rh + rh*0.5
            # tick
            draw.line([(x0, ry), (x0+w*0.08, ry+rh*0.28)], fill=col, width=sw)
            draw.line([(x0+w*0.08, ry+rh*0.28), (x0+w*0.22, ry-rh*0.28)], fill=col, width=sw)
            # line
            draw.line([(x0+w*0.33, ry), (x1, ry)], fill=col, width=max(6, sw-4))
    elif kind == "eye":
        draw.arc([x0, cy-h*0.55, x1, cy+h*0.55], 200, 340, fill=col, width=sw)
        draw.arc([x0, cy-h*0.55, x1, cy+h*0.55], 20, 160, fill=col, width=sw)
        draw.ellipse([cx-h*0.22, cy-h*0.22, cx+h*0.22, cy+h*0.22], outline=col, width=sw)
        draw.ellipse([cx-h*0.07, cy-h*0.07, cx+h*0.07, cy+h*0.07], fill=col)
    elif kind == "gauge":
        bb = [x0, y0, x1, y0 + h*1.3]
        draw.arc(bb, 180, 360, fill=col, width=sw)
        import math
        for a in range(180, 361, 30):
            rad = math.radians(a)
            r1, r2 = w*0.5, w*0.42
            ox, oy = (x0+x1)/2, y0 + h*0.65
            draw.line([(ox+r1*math.cos(rad), oy+r1*math.sin(rad)),
                       (ox+r2*math.cos(rad), oy+r2*math.sin(rad))], fill=col, width=max(5, sw-5))
        ang = math.radians(235)
        ox, oy = (x0+x1)/2, y0 + h*0.65
        draw.line([(ox, oy), (ox+w*0.42*math.cos(ang), oy+w*0.42*math.sin(ang))], fill=col, width=sw)
        draw.ellipse([ox-14, oy-14, ox+14, oy+14], fill=col)
    elif kind == "nodes":
        import math
        pts = [(x0+w*0.15, y0+h*0.2), (x1-w*0.1, y0+h*0.12),
               (cx, cy), (x0+w*0.08, y1-h*0.15), (x1-w*0.18, y1-h*0.1)]
        edges = [(0,2),(1,2),(2,3),(2,4),(0,3),(1,4)]
        for a,b in edges:
            draw.line([pts[a], pts[b]], fill=blend(col, BG_TOP, 0.35), width=max(5, sw-6))
        for (px,py) in pts:
            draw.ellipse([px-22, py-22, px+22, py+22], outline=col, width=sw, fill=BG_TOP)
    elif kind == "db":
        n = 3
        ch = h / (n + 0.6)
        ry = h*0.22
        for i in range(n):
            ty = y0 + i*ch*0.95
            draw.ellipse([x0, ty, x1, ty+ry], outline=col, width=sw)
            draw.line([(x0, ty+ry/2), (x0, ty+ch)], fill=col, width=sw)
            draw.line([(x1, ty+ry/2), (x1, ty+ch)], fill=col, width=sw)
            draw.arc([x0, ty+ch-ry/2, x1, ty+ch+ry/2], 0, 180, fill=col, width=sw)
    elif kind == "columns":
        # classical facade: lintel, base, three fluted pillars
        topy = y0 + h*0.16
        basey = y1 - h*0.12
        draw.line([(x0, topy), (x1, topy)], fill=col, width=sw)                 # lintel
        draw.line([(x0 - w*0.03, y0), (x1 + w*0.03, y0)], fill=col, width=max(6, sw-4))  # pediment base
        # pediment triangle
        draw.line([(x0, y0), (cx, y0 - h*0.14)], fill=col, width=max(6, sw-4))
        draw.line([(cx, y0 - h*0.14), (x1, y0)], fill=col, width=max(6, sw-4))
        draw.line([(x0, basey), (x1, basey)], fill=col, width=sw)               # floor
        for i in range(3):
            px = x0 + w*0.12 + i * (w*0.76/2)
            draw.line([(px, topy), (px, basey)], fill=col, width=sw)
    elif kind == "layers":
        # stacked offset panels (modules building up)
        n = 4
        pw, ph = w*0.74, h*0.20
        for i in range(n):
            off = (n-1-i) * (w*0.085)
            ly = y0 + i * (h*0.78/n) * 0.95
            draw.rounded_rectangle([x0+off, ly, x0+off+pw, ly+ph],
                                   radius=16, outline=col, width=max(6, sw-3))

def make_cover(spec):
    img = Image.new("RGB", (W, H), BG_TOP)
    d = ImageDraw.Draw(img)
    # vertical gradient background
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=blend(BG_TOP, BG_BOT, t))
    accent = hx(spec["accent"])
    accent_lt = blend(accent, (255, 255, 255), 0.30)
    icon_col = blend(accent, (255, 255, 255), 0.18)

    # eyebrow
    f_eye = font(HEROS_B, 38)
    draw_tracked(d, (MARGIN, 300), "SERVICENOW", f_eye, accent_lt, 14)

    # icon, upper right
    icon(d, spec["icon"], (W-MARGIN-360, 285, W-MARGIN, 645), icon_col, sw=13)

    # title
    maxw = W - 2*MARGIN
    tsize = spec.get("title_size", 158)
    f_title = font(ADV_BOLD, tsize)
    lines = wrap(d, spec["title"], f_title, maxw)
    while sum(1 for _ in lines) > 3 and tsize > 110:
        tsize -= 8
        f_title = font(ADV_BOLD, tsize)
        lines = wrap(d, spec["title"], f_title, maxw)
    y = 760
    for ln in lines:
        d.text((MARGIN, y), ln, font=f_title, fill=(245, 248, 252))
        y += tsize * 1.06
    # rule
    y += 26
    d.line([(MARGIN, y), (MARGIN + 220, y)], fill=accent_lt, width=10)
    y += 70
    # subtitle
    f_sub = font(HEROS, 60)
    for ln in wrap(d, spec["subtitle"], f_sub, maxw):
        d.text((MARGIN, y), ln, font=f_sub, fill=(196, 206, 220))
        y += 82

    # accent band
    band_top = int(H * BAND_FRAC)
    d.rectangle([0, band_top, W, H], fill=accent)
    # author + series
    f_auth = font(HEROS_B, 58)
    draw_tracked(d, (MARGIN, band_top + 150), spec["author"].upper(), f_auth, (255, 255, 255), 8)
    d.line([(MARGIN, band_top + 250), (MARGIN + 520, band_top + 250)],
           fill=blend(accent, (255, 255, 255), 0.5), width=5)
    f_ser = font(HEROS, 40)
    draw_tracked(d, (MARGIN, band_top + 290), "THE SERVICENOW PLATFORM SERIES",
                 f_ser, blend(accent, (255, 255, 255), 0.75), 6)

    img.save(spec["out"], "PNG")
    print("wrote", spec["out"])

BOOK = dict(stem="rattle-the-doors", title="Rattle the Doors",
            subtitle="ServiceNow configuration security, and how to prove your instance holds",
            accent="#0f8a7e", icon="doors", author="Edward Ravn")

if __name__ == "__main__":
    BOOK["out"] = sys.argv[1] if len(sys.argv) > 1 else "covers/rattle-the-doors.png"
    make_cover(BOOK)
    print("wrote", BOOK["out"])
