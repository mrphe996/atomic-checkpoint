#!/usr/bin/env python3
"""Add the two primary-data symbols that device fonts often lack to the CamdaySymbols subset fonts (web/vendor/lexend/camday-symbols-*.woff2):
U+1D378 tally mark five (four strokes crossed by one) and U+25D0 half-black circle (half a pictogram symbol, same size as the font's ●).
Run once: python3 tools/font_symbols_add.py   (safe to run again: it redraws the two glyphs)."""
import math, os
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web', 'vendor', 'lexend')


def poly(pen, pts):
    pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()


def arc(pen, cx, cy, r, a0, a1, n=8):   # quadratic arcs from angle a0 to a1 (degrees); the pen is already at the start point
    step = (a1 - a0) / n
    for i in range(n):
        m, e = math.radians(a0 + (i + .5) * step), math.radians(a0 + (i + 1) * step); k = r / math.cos(math.radians(step) / 2)
        pen.qCurveTo((round(cx + k * math.cos(m)), round(cy + k * math.sin(m))), (round(cx + r * math.cos(e)), round(cy + r * math.sin(e))))


def tally(bar):
    pen = TTGlyphPen(None); h, gap, x0 = 1500, 330, 150
    for i in range(4): poly(pen, [(x0 + i * gap, -200), (x0 + i * gap, h), (x0 + i * gap + bar, h), (x0 + i * gap + bar, -200)])
    x1 = x0 + 3 * gap + bar + 110; poly(pen, [(40, 230), (40, 230 + bar * 1.25), (x1, 1070 + bar * 1.25), (x1, 1070)])   # the crossing stroke
    return pen.glyph(), x1 + 150


def half(font, stroke):
    bp = BoundsPen(font.getGlyphSet()); font.getGlyphSet()[font.getBestCmap()[0x25CF]].draw(bp); x0, y0, x1, y1 = bp.bounds
    cx, cy, r, pen = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, TTGlyphPen(None); ri = r - stroke
    pen.moveTo((round(cx + r), round(cy))); arc(pen, cx, cy, r, 0, 360, 16); pen.closePath()                        # the whole disc
    pen.moveTo((round(cx), round(cy + ri))); arc(pen, cx, cy, ri, 90, -90, 8); pen.closePath()                      # cut out the right half, inside the rim
    return pen.glyph(), font['hmtx'][font.getBestCmap()[0x25CF]][0]


for w, bar, stroke in (('400', 120, 110), ('700', 190, 170)):
    p = os.path.join(D, f'camday-symbols-{w}.woff2'); f = TTFont(p); glyf, order = f['glyf'], f.getGlyphOrder()
    for name, cp, (g, adv) in (('u1D378', 0x1D378, tally(bar)), ('uni25D0', 0x25D0, half(f, stroke))):
        if name not in order: order.append(name)
        f.setGlyphOrder(order); glyf[name] = g; g.recalcBounds(glyf); f['hmtx'][name] = (adv, g.xMin)
        for t in f['cmap'].tables:
            if t.isUnicode() and (cp < 0x10000 or t.format == 12): t.cmap[cp] = name
    if not any(t.format == 12 for t in f['cmap'].tables):   # U+1D378 is outside the BMP: it needs a format 12 table
        t = CmapSubtable.newSubtable(12); t.platformID, t.platEncID, t.language = 3, 10, 0
        t.cmap = dict(f.getBestCmap()); t.cmap[0x1D378] = 'u1D378'; f['cmap'].tables.append(t)
    f['maxp'].numGlyphs = len(order); f.flavor = 'woff2'; f.save(p)
    c = TTFont(p).getBestCmap(); assert c.get(0x1D378) == 'u1D378' and c.get(0x25D0) == 'uni25D0' and 0x25CF in c, p
    print(p, len(c), 'characters')
