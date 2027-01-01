"""Drawing and timing helpers shared by the project films."""
import math
from functools import lru_cache
from pathlib import Path
import skia as sk, uharfbuzz as hb

W, H = 1920, 1080
OUTFIT = str(Path(__file__).resolve().parent / "fonts/Outfit-Medium.ttf")
MENLO = "/System/Library/Fonts/Menlo.ttc"

def clamp(x): return max(0.0, min(1.0, x))
def lerp(a, b, p): return a + (b - a) * p
def ease(t, a, d=.5):
    p = clamp((t - a) / d); return p * p * p * (10 + p * (6 * p - 15))
def out(t, a, d=.5): return 1 - (1 - clamp((t - a) / d)) ** 4
def into(t, a, d=.5): return clamp((t - a) / d) ** 3
def pop(t, a, d=.4):
    p = clamp((t - a) / d); return 0.0 if p <= 0 else 1 + 2.3 * (p - 1) ** 3 + 1.3 * (p - 1) ** 2
def bump(t, a, d=.25):
    p = (t - a) / d; return math.sin(math.pi * p) if 0 < p < 1 else 0.0
def mix(a, b, p): return 0xFF000000 | sum(int(lerp((a >> s) & 255, (b >> s) & 255, clamp(p))) << s for s in (16, 8, 0))

def fill(col, a=1.0): return sk.Paint(AntiAlias=True, Color=sk.ColorSetA(col, int(255 * clamp(a))))
def stroke(col, w, a=1.0):
    return sk.Paint(AntiAlias=True, Color=sk.ColorSetA(col, int(255 * clamp(a))), Style=sk.Paint.kStroke_Style, StrokeWidth=w,
                    StrokeCap=sk.Paint.kRound_Cap, StrokeJoin=sk.Paint.kRound_Join)

@lru_cache(None)
def _font(file):
    f = hb.Font(hb.Face(hb.Blob.from_file_path(file))); em = f.face.upem
    s = sk.Font(sk.Typeface.MakeFromFile(file), em); s.setHinting(sk.FontHinting.kNone); return f, s, em
@lru_cache(None)
def shape(text, size, file=OUTFIT, track=-.02):
    f, s, em = _font(file); track = 0 if file == MENLO else track
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(f, buf, {"kern": True})
    run, x = sk.Path(), 0.0
    for g, q in zip(buf.glyph_infos, buf.glyph_positions):
        assert g.codepoint, f"missing glyph in {text!r}"
        p = s.getPath(g.codepoint)
        if p is not None and not p.isEmpty(): run.addPath(p, x + q.x_offset, -q.y_offset)
        x += q.x_advance + track * em
    k = size / em; run.transform(sk.Matrix.Scale(k, k)); return run, (x - track * em) * k
def width(s, size, file=OUTFIT): return shape(s, size, file)[1]
def txt(c, s, size, x, y, col, al=0.0, a=1.0, file=OUTFIT):
    if not s or a <= 0: return
    run, w = shape(s, size, file); c.save(); c.translate(x - w * al, y); c.drawPath(run, fill(col, a)); c.restore()
def box(c, x, y, w, h, r, col, a=1.0, paint=None):
    c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x, y, w, h), r, r), paint or fill(col, a))
def line(c, pts, col, w, p=1.0, a=1.0):
    """A polyline drawn up to the fraction p of its length."""
    path = sk.Path(); path.moveTo(*pts[0]); left = clamp(p) * sum(math.dist(u, v) for u, v in zip(pts, pts[1:]))
    if p <= 0: return
    for u, v in zip(pts, pts[1:]):
        d = math.dist(u, v); k = min(1, left / d) if d else 1; path.lineTo(lerp(u[0], v[0], k), lerp(u[1], v[1], k)); left -= d
        if left <= 0: break
    c.drawPath(path, stroke(col, w, a))
def tick(c, x, y, s, p, col, w=None): line(c, [(x - .5 * s, y), (x - .12 * s, y + .38 * s), (x + .55 * s, y - .42 * s)], col, w or s * .22, p)
def rise(c, s, size, x, y, col, t, a, b=99, al=0.0):
    """A caption that comes up from behind its own baseline and leaves the same way."""
    if t < a or t > b + .25: return
    off = (1 - out(t, a, .45)) * size * 1.25 - into(t, b, .25) * size * 1.25
    c.save(); c.clipRect(sk.Rect(-400, y - size * 1.02, W + 400, y + size * .32)); txt(c, s, size, x, y + off, col, al); c.restore()
class at:
    """with at(c, x, y, scale, degrees): draw around a local origin"""
    def __init__(s, c, x, y, k=1.0, deg=0.0): s.c, s.v = c, (x, y, k, deg)
    def __enter__(s): x, y, k, d = s.v; s.c.save(); s.c.translate(x, y); s.c.rotate(d); s.c.scale(k, k); return s.c
    def __exit__(s, *_): s.c.restore()
def ending(c, t, a, origin, ground, ink, title, sub, motif=None):
    """Every film closes the same way: the last thing touched opens into the name."""
    if t < a: return
    r = into(t, a, .45) * 2300
    if r < 2250: c.drawCircle(*origin, r, fill(ground))
    else: c.drawRect(sk.Rect(0, 0, W, H), fill(ground))
    if motif and t > a + .35:
        with at(c, W / 2, 270, max(.001, pop(t, a + .35, .45))): motif(c)
    size = min(190, 190 * 1560 / width(title, 190))
    rise(c, title, size, W / 2, 610, ink, t, a + .4, al=.5); rise(c, sub, 78, W / 2, 745, ink, t, a + .6, al=.5)
