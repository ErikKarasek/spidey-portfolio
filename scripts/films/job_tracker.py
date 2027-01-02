import sys, json, math, subprocess, skia as sk, numpy as np
W, H, FPS, END, D = 1920, 1080, 60, 13.6, 3
B = json.load(open('boxes.json')); IM = {n: sk.Image.open(n + '.png') for n in ('inbox','inbox_h','inbox2','board','over','dropped','prep_h','prep')}
mid = lambda b, fx=.5, fy=.5: (b[0] + b[2] * fx, b[1] + b[3] * fy)
SCR = [(0,'inbox'),(2.75,'inbox_h'),(3.2,'inbox2'),(4.6,'board'),(6.15,'over'),(6.75,'dropped'),(8.55,'prep_h'),(8.95,'prep')]
# camera: (start, end, cx, cy, zoom); a cut is a move with start == end
CAM = [(0,0,512,300,1.25),(.5,2.2,285,318,2.24),(3.45,4.35,285,160,2.24),(4.75,5.55,300,300,1.9),(7.15,8.1,600,300,2.3),(8.95,8.95,640,230,1.66),(9.35,10.6,600,455,2.02),(10.6,13.6,600,492,2.02)]
CUR = [(0,0,560,520),(1.7,2.7,*mid(B['add'],.55,.55)),(3.5,4.35,*mid(B['board'],.5,.55)),(4.8,5.5,*mid(B['w1'],.45,.2)),(5.7,6.55,*mid(B['w1b'],.45,.24)),(7.3,8.4,*mid(B['prep'],.55,.55)),(9.3,10.3,1010,560)]
CLICK = [3.1, 4.5, 8.85]
TXT = {'cs': [(.3,3.0,"Ráno tu čekají ohodnocené nabídky"),(4.9,7.1,"Rozhoduju já"),(9.5,13.3,"A na pohovor jdu připravený")],
       'en': [(.3,3.0,"Scored job offers, waiting every morning"),(4.9,7.1,"I make the call"),(9.5,13.3,"And I walk in prepared")]}
def ease(p): p = min(1, max(0, p)); return p * p * p * (p * (6 * p - 15) + 10)
def follow(keys, t):
    v = list(keys[0][2:])
    for a, b, *w in keys[1:]:
        if t < a: break
        p = 1 if b <= a else ease((t - a) / (b - a)); v = [x + (y - x) * p for x, y in zip(v, w)]
    return v
SM = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kLinear); IM = {k: v.withDefaultMipmaps() if hasattr(v,'withDefaultMipmaps') else v for k, v in IM.items()}
BOLD = sk.Font(sk.Typeface('Helvetica Neue', sk.FontStyle.Bold()), 62); BOLD.setSubpixel(True)
ARROW = sk.Path(); ARROW.moveTo(0,0); [ARROW.lineTo(*q) for q in ((0,17.2),(3.9,13.6),(6.5,19.6),(9.2,18.4),(6.7,12.6),(12,12.2))]; ARROW.close()
def draw(c, t, lang):
    c.clear(0xFF0F172A); cx, cy, z = follow(CAM, t); k = z * 1.5; hw, hh = W / k / 2, H / k / 2; cx, cy = max(hw, min(1280 - hw, cx)), max(hh, cy)
    name = [n for a, n in SCR if t >= a][-1]; im = IM[name]
    c.save(); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy)
    c.drawImageRect(im, sk.Rect.MakeWH(im.width() / D, im.height() / D), SM)
    x, y = follow(CUR, t)
    if 5.65 < t < 6.75:                                       # the browser's own drag picture: the card, a little see-through
        b = B['w1']; gx, gy = mid(b, .45, .2); r = sk.Rect.MakeXYWH(b[0] + x - gx, b[1] + y - gy, b[2], b[3]); c.drawRoundRect(r.makeOffset(0, 5), 6, 6, sk.Paint(AntiAlias=True, Color=0x99000000, MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 9))); c.save(); c.clipRRect(sk.RRect.MakeRectXY(r, 6, 6), True)
        c.drawImageRect(IM['board'], sk.Rect.MakeXYWH(*[v * D for v in b]), r, SM, sk.Paint(Alphaf=.94)); c.restore()
    press = max([math.exp(-((t - a) / .06) ** 2) for a in CLICK] + [1 if 5.6 < t < 6.72 else 0]); c.translate(x, y); s = (1 - .12 * press) * 1.25 / (z / 1.9) ** .4; c.scale(s, s)
    sh = sk.Paint(AntiAlias=True, Color=0x66000000, MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 1.4)); c.save(); c.translate(.6, 1.2); c.drawPath(ARROW, sh); c.restore()
    c.drawPath(ARROW, sk.Paint(AntiAlias=True, Color=0xFFFFFFFF, Style=sk.Paint.kStroke_Style, StrokeWidth=2.2, StrokeJoin=sk.Paint.kRound_Join)); c.drawPath(ARROW, sk.Paint(AntiAlias=True, Color=0xFF000000)); c.restore()
    for a, b, s in TXT[lang]:
        o = min(ease((t - a) / .35), 1 - ease((t - b) / .3))
        if o > 0:
            c.drawRect(sk.Rect.MakeXYWH(0, H - 330, W, 330), sk.Paint(Alphaf=o, Shader=sk.GradientShader.MakeLinear([(0, H - 330), (0, H - 60)], [0x00080D1A, 0xF0080D1A])))
            c.drawString(s, (W - BOLD.measureText(s)) / 2, H - 84, BOLD, sk.Paint(AntiAlias=True, Color=0xFFFFFFFF, Alphaf=o))
def frames(ts, lang):
    sf = sk.Surface(W, H)
    for t in ts: draw(sf.getCanvas(), t, lang); yield sf.toarray(colorType=sk.kRGBA_8888_ColorType)
if sys.argv[1] == 'sheet':
    import cv2; ts = [float(x) for x in sys.argv[3].split(',')]; f = [cv2.resize(a[:, :, 2::-1], (640, 360), interpolation=cv2.INTER_AREA) for a in frames(ts, sys.argv[2])]; cv2.imwrite(sys.argv[4], np.vstack([np.hstack(f[i:i + 3]) for i in range(0, len(f), 3)]))
else:
    lang, i, n = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); N = int(END * FPS); a, b = N * i // n, N * (i + 1) // n
    p = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 part-{lang}-{i}.mp4'.split(), stdin=subprocess.PIPE)
    for f in frames([j / FPS for j in range(a, b)], lang): p.stdin.write(f.tobytes())
    p.stdin.close(); sys.exit(p.wait())
