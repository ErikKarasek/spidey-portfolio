"""Cuts a film out of real app footage: still screens and frame sequences, a camera that moves over them, a cursor, subtitles."""
import json, math, os, functools, skia as sk
W, H, FPS = 1920, 1080, 60
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.environ.get('FOOTAGE', '.'))
def data(n): return open(os.path.join(HERE, 'data', n))
SM = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kLinear)
def ease(p): p = min(1, max(0, p)); return p * p * p * (p * (6 * p - 15) + 10)
def follow(keys, t):
    v = list(keys[0][2:])
    for a, b, *w in keys[1:]:
        if t < a: break
        p = 1 if b <= a else ease((t - a) / (b - a)); v = [x + (y - x) * p for x, y in zip(v, w)]
    return v
def at(keys, t): return [n for a, n in keys if t >= a][-1]
@functools.lru_cache(48)
def img(p): im = sk.Image.open(p); return im.withDefaultMipmaps() if hasattr(im, 'withDefaultMipmaps') else im
@functools.lru_cache(6)
def frame(p): return sk.Image.open(p)
def boxes(n): return json.load(open(f'shots/{n}/boxes.json'))['boxes']
def mid(b, fx=.5, fy=.5): return b[0] + b[2] * fx, b[1] + b[3] * fy
def put(c, im, x, y, w, src=None, o=1, r=0):
    """Draw an image (or a part of it) w wide with its top left corner at x, y."""
    s = sk.Rect.MakeXYWH(*src) if src else sk.Rect.MakeWH(im.width(), im.height()); d = sk.Rect.MakeXYWH(x, y, w, w * s.height() / s.width())
    c.save()
    if r: c.clipRRect(sk.RRect.MakeRectXY(d, r, r), True)
    c.drawImageRect(im, s, d, SM, sk.Paint(Alphaf=o)); c.restore()
def seq(name, t, ext='png', n=None):
    n = n or count(name); return frame(f'seq/{name}/{min(n - 1, max(0, int(t * FPS + .5))):04d}.{ext}')
@functools.lru_cache(None)
def count(name): return len([f for f in os.listdir('seq/' + name) if f[0].isdigit()])
def font(size, bold=True, face='Helvetica Neue'): f = sk.Font(sk.Typeface(face, sk.FontStyle.Bold() if bold else sk.FontStyle.Normal()), size); f.setSubpixel(True); return f
SUB = font(62); ARROW = sk.Path(); ARROW.moveTo(0, 0); [ARROW.lineTo(*q) for q in ((0,17.2),(3.9,13.6),(6.5,19.6),(9.2,18.4),(6.7,12.6),(12,12.2))]; ARROW.close()
def blur(s): return sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, s)
def box(c, x, y, w, h, r, color, shadow=0):
    q = sk.Rect.MakeXYWH(x, y, w, h)
    if shadow: c.drawRoundRect(q.makeOffset(0, shadow * .4), r, r, sk.Paint(AntiAlias=True, Color=0x90000000, MaskFilter=blur(shadow)))
    c.drawRoundRect(q, r, r, sk.Paint(AntiAlias=True, Color=color))
def press(clicks, t): return max([math.exp(-((t - a) / .06) ** 2) for a in clicks] + [0])
def cursor(c, x, y, k, t, clicks=(), size=2.4):
    s = size / k * (1 - .12 * press(clicks, t)); c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.translate(.6, 1.2); c.drawPath(ARROW, sk.Paint(AntiAlias=True, Color=0x66000000, MaskFilter=blur(1.4))); c.restore()
    c.drawPath(ARROW, sk.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=sk.Paint.kStroke_Style, StrokeWidth=2.2, StrokeJoin=sk.Paint.kRound_Join)); c.drawPath(ARROW, sk.Paint(AntiAlias=True, Color=0xFF000000)); c.restore()
def touch(c, x, y, t, taps, r=15):
    """The dot iOS screen recordings leave under a finger."""
    for a in taps:
        o = min(ease((t - a + .28) / .2), 1 - ease((t - a - .1) / .25))
        if o > 0: c.drawCircle(x, y, r * (1.25 - .25 * o), sk.Paint(AntiAlias=True, Color=0xFFFFFFFF, Alphaf=.42 * o))
def subtitles(c, t, rows, dark=(8, 13, 26)):
    d = dark[0] << 16 | dark[1] << 8 | dark[2]
    for a, b, s in rows:
        o = min(ease((t - a) / .35), 1 - ease((t - b) / .3))
        if o > 0:
            c.drawRect(sk.Rect.MakeXYWH(0, H - 330, W, 330), sk.Paint(Alphaf=o, Shader=sk.GradientShader.MakeLinear([(0, H - 330), (0, H - 60)], [d, 0xF0000000 | d])))
            c.drawString(s, (W - SUB.measureText(s)) / 2, H - 84, SUB, sk.Paint(AntiAlias=True, Color=0xFFFFFFFF, Alphaf=o))
class View:
    """The camera: cx, cy is the middle of the picture in the page's own pixels, k how many film pixels one of them takes."""
    def __init__(s, c, cam, t, w=None, h=None, top=True):
        s.c = c; cx, cy, s.k = follow(cam, t); hw, hh = W / s.k / 2, H / s.k / 2
        if w: cx = w / 2 if 2 * hw >= w else max(hw, min(w - hw, cx))
        if top: cy = max(hh, cy)
        if h and 2 * hh < h: cy = min(h - hh, cy)
        s.cx, s.cy = cx, cy
    def __enter__(s): s.c.save(); s.c.translate(W / 2, H / 2); s.c.scale(s.k, s.k); s.c.translate(-s.cx, -s.cy); return s
    def __exit__(s, *a): s.c.restore()
def app(src, w, scr, cam, cur, clicks, bg, h=None):
    """The plain case: one window, its screens by time, camera and cursor."""
    def draw(c, t, lang):
        n = src.replace('*', lang); c.clear(0xFF000000 | bg)
        with View(c, cam, t, w, h) as v:
            put(c, img(f'shots/{n}/{at(scr, t)}.png'), 0, 0, w); cursor(c, *follow(cur, t), v.k, t, clicks)
    return draw
# --- a terminal -------------------------------------------------------------
MONO = font(15, False, 'Menlo'); MONOB = font(15, True, 'Menlo'); CW = MONO.measureText('m'); LH = 21
def terminal(c, t, script, title, w=1040, h=620, x=120, y=50, prompt=''):
    """script: (time, 'type', text, seconds) is typed after the prompt, (time, 'out', text) is printed at once."""
    box(c, x, y, w, h, 12, 0xFF15181E, 30); box(c, x, y, w, 30, 12, 0xFF262A32); c.drawRect(sk.Rect.MakeXYWH(x, y + 18, w, 14), sk.Paint(Color=0xFF262A32))
    for i, q in enumerate((0xFFFF5F57, 0xFFFEBC2E, 0xFF28C840)): c.drawCircle(x + 20 + i * 20, y + 16, 6, sk.Paint(AntiAlias=True, Color=q))
    f = font(13, True); c.drawString(title, x + (w - f.measureText(title)) / 2, y + 21, f, sk.Paint(AntiAlias=True, Color=0xFF9AA3B2)); rows = []; caret = None
    for e in script:
        if t < e[0]: break
        if e[1] == 'type':
            n = len(e[2]) if t >= e[0] + e[3] else int(len(e[2]) * (t - e[0]) / e[3]); rows.append((e[4] if len(e) > 4 else prompt, e[2][:n])); caret = len(rows) - 1
        else: rows += [('', r) for r in e[2].split('\n')]; caret = None
    fit = int((h - 52) / LH); s = max(0, len(rows) - fit); c.save(); c.clipRect(sk.Rect.MakeXYWH(x, y + 32, w, h - 34))
    for i, (p, r) in enumerate(rows[s:]):
        yy = y + 56 + i * LH; c.drawString(p, x + 18, yy, MONOB, sk.Paint(AntiAlias=True, Color=0xFF7FD48A)); col = 0xFFE7EBF2 if p else 0xFFB9C2D0
        if r.startswith('Time:'): col = 0xFFFFC66D
        c.drawString(r, x + 18 + CW * len(p), yy, MONO, sk.Paint(AntiAlias=True, Color=col))
        if caret == i + s: c.drawRect(sk.Rect.MakeXYWH(x + 18 + CW * (len(p) + len(r)) + 1, yy - 14, CW, 18), sk.Paint(Color=0xCCE7EBF2))
    c.restore()
def desk(c, w=1280, h=720, a=0xFF2A3A5E, b=0xFF6B4A78, menu=''):
    """A desktop: wallpaper and the menu bar."""
    c.drawRect(sk.Rect.MakeXYWH(-800, -400, w + 1600, h + 800), sk.Paint(Dither=True, Shader=sk.GradientShader.MakeLinear([(0, 0), (w, h)], [a, b])))
    if menu:
        c.drawRect(sk.Rect.MakeXYWH(-800, 0, w + 1600, 30), sk.Paint(Color=0x55000000)); f, g = font(13), font(13, False); x = 24
        for i, m in enumerate(menu.split('|')): q = f if i == 0 else g; c.drawString(m, x, 20, q, sk.Paint(AntiAlias=True, Color=0xFFF2F4F8)); x += q.measureText(m) + 20
        c.drawString('9:41', w - 24 - g.measureText('9:41'), 20, g, sk.Paint(AntiAlias=True, Color=0xFFF2F4F8))
