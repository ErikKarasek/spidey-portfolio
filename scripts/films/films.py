"""Ten seconds per project. Each film is one object doing what the project does.
Figures shown are the ones already on the site; everything else is plainly schematic."""
import math, random
import skia as sk
from kit import *

LANG = "cs"
def T(cs, en): return cs if LANG == "cs" else en
SECONDS = 10
WHITE = 0xFFFFFFFF
def ground(c, col): c.drawRect(sk.Rect(0, 0, W, H), fill(col))

# ------------------------------------------------------------------ Automation: the clock runs, the work gets done
def automation(c, t):
    day = ease(t, 5.0, 1.2); g = mix(0xFF0E1D3A, 0xFFFFCB52, day); ink = mix(0xFFEAF1FF, 0xFF1C1503, day); ground(c, g)
    moon, sun = 0xFFFFE9A8, 0xFFFF7A1A
    my = 270 + 1200 * into(t, 4.7, 1.0)
    c.drawCircle(1590, my, 130, fill(moon)); c.drawCircle(1535, my - 35, 112, fill(g))
    c.drawCircle(1590, lerp(1300, 270, out(t, 5.3, 1.1)), 150, fill(sun))
    m = 22 * 60
    for a, d, to in ((.7, 1.1, 27 * 60), (2.9, .4, 27 * 60 + 7), (4.7, 1.4, 34 * 60)): m = lerp(m, to, ease(t, a, d))
    m = int(round(m)) % 1440; s = f"{m // 60:02d}:{m % 60:02d}"; x = 140
    for ch in s:
        w = 95 if ch == ":" else 190; txt(c, ch, 320, x + w / 2, 400, ink, .5); x += w
    rise(c, T("Já spím", "I'm asleep"), 110, 150, 620, ink, t, .15, 1.6)
    for i, (a, s) in enumerate(((1.9, T("Zapsat, co jsem dneska udělal", "Write up what I did today")), (3.3, T("Zkontrolovat nový kód", "Check the new code")))):
        y = 620 + 150 * i; rise(c, s, 88, 260, y, ink, t, a, 4.9)
        k = pop(t, a) * (1 - ease(t, 4.9, .25))
        if k > 0:
            with at(c, 190, y - 30, k):
                box(c, -42, -42, 84, 84, 24, mix(g, 0xFF35D07F, ease(t, a + .55, .12))); box(c, -42, -42, 84, 84, 24, 0, paint=stroke(0xFF35D07F, 6))
                tick(c, -2, 2, 44, ease(t, a + .55, .2), 0xFF0E1D3A)
    k = pop(t, 6.0)
    if k > 0:
        with at(c, 150, 520, k):
            box(c, 0, 0, 1130, 400, 44, WHITE); txt(c, T("3 nové nabídky", "3 new postings"), 112, 60, 145, 0xFF1C1503)
            ok = ease(t, 7.1, .12); d = 1 - .06 * bump(t, 7.02)
            with at(c, 315, 285, d):
                box(c, -255, -65, 510, 130, 36, mix(0xFFE9EDF3, 0xFF35D07F, ok)); txt(c, T("Schválit", "Approve"), 76, 0, 26, 0xFF1C1503, .5)
            box(c, 600, 220, 470, 130, 36, 0xFFE9EDF3); txt(c, T("Zahodit", "Discard"), 76, 835, 311, 0xFF1C1503, .5)
    def mark(c): c.drawCircle(0, 0, 120, fill(0xFF0B2A1A)); tick(c, -4, 6, 120, 1, 0xFF35D07F)
    ending(c, t, 7.6, (465, 805), 0xFF35D07F, 0xFF0B2A1A, T("Automatizace", "Automation"), T("Rutina běží sama. Schvaluju já.", "Routine runs itself. I approve."), mark)

# ------------------------------------------------------------------ Job Tracker: a pile of postings, three stay, one travels
KEEP = {4: 84, 10: 77, 17: 71}
def job_tracker(c, t):
    bg, ink, acc = 0xFFBFE0FF, 0xFF0B1B33, 0xFFFF6B1A; ground(c, bg)
    rise(c, T("Každé ráno projde inzeráty", "Every morning it reads the postings"), 96, 140, 180, ink, t, .1, 2.1)
    rise(c, T("Nechá ty, co mi sednou", "It keeps the ones that fit"), 96, 140, 180, ink, t, 2.4, 4.0)
    rise(c, T("A pohlídá je až k nabídce", "And follows them to an offer"), 96, 140, 180, ink, t, 4.3, 7.5)
    cols = ease(t, 4.2, .5)
    if cols > 0:
        for i, s in enumerate((T("Zájem", "Wishlist"), T("Odesláno", "Applied"), T("Pohovor", "Interview"), T("Nabídka", "Offer"))):
            x = 140 + 416 * i; box(c, x, 290 + 90 * (1 - cols), 392, 660, 36, WHITE, .5 * cols); txt(c, s, 64, x + 196, 375 + 90 * (1 - cols), ink, .5, cols)
    def card(x, y, k, deg, score, a=1):
        with at(c, x, y, k, deg):
            box(c, -96, -96, 192, 192, 26, WHITE, a)
            if score: txt(c, str(score), 112, 0, 40, acc, .5)
            else:
                for j, w in enumerate((130, 96, 112)): box(c, -66, -52 + 40 * j, w, 20, 10, 0xFF9DB7D3, a)
    scan = lerp(60, 1900, ease(t, 2.3, 1.2)); order = sorted(range(24), key=lambda i: i in KEEP)
    for i in order:
        x, y = 236 + 207 * (i % 8), 370 + 222 * (i // 8); a = .25 + .05 * ((i * 7) % 24); k = pop(t, a, .35)
        if k <= 0: continue
        hit = 2.3 + 1.2 * (.5 - math.sin(math.asin(1 - 2 * clamp((x - 60) / 1840)) / 3)) if x else 0
        if i not in KEEP:
            f = into(t, hit + .05, .55)
            if f < 1: card(x, y + 900 * f, k, 40 * f * (1 if i % 2 else -1), None)
            continue
        n = list(KEEP).index(i); p = ease(t, 3.95, .55); cx, cy = 336, 500 + 176 * n; col = 0.0; hop = 0.0
        if n == 0:
            for a in (5.0, 5.7, 6.4): col += ease(t, a, .4); hop += bump(t, a, .4)
        X, Y = lerp(x, cx, p) + 416 * col, lerp(y, cy, p) - 120 * hop
        card(X, Y, k * (1 + .12 * bump(t, hit, .3)) * lerp(1, .86, p), 7 * hop, KEEP[i] if t > hit else None)
    if 2.25 < t < 3.6: box(c, scan - 8, 250, 16, 700, 8, acc)
    def mark(c): box(c, -105, -105, 210, 210, 30, WHITE); txt(c, "84", 124, 0, 44, acc, .5)
    ending(c, t, 7.4, (1584, 500), acc, 0xFF1D0B00, "Job Tracker", T("Nabídky si hledá sám", "It finds the jobs itself"), mark)

# ------------------------------------------------------------------ Wisp Studio: cuts on the beat, one stamp, three places
SHOTS = [(0xFFFF4B2B, 0), (0xFF2B59FF, 1), (0xFFFFC21A, 2), (0xFF12B886, 3), (0xFFB14BFF, 1), (0xFFFF4B2B, 2)]
def shot(c, n, w, h, t):
    col, kind = SHOTS[n % len(SHOTS)]; c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(-w / 2, -h / 2, w, h), 34, 34), sk.ClipOp.kIntersect, True)
    c.drawRect(sk.Rect.MakeXYWH(-w / 2, -h / 2, w, h), fill(col)); u = (t % .5) * 60; f = fill(0xFF111111)
    if kind == 0: c.drawCircle(-15 + u * 2, 0, 95, f)
    elif kind == 1:
        for j in range(-5, 6): line(c, [(-w, j * 130 + u * 2), (w, j * 130 - 260 + u * 2)], 0xFF111111, 44)
    elif kind == 2: line(c, [(-85, 90 - u), (0, -90 - u), (85, 90 - u), (-85, 90 - u)], 0xFF111111, 60)
    else: box(c, -90, -90 + u, 180, 180, 20, 0xFF111111)
    c.restore()
def wisp_studio(c, t):
    bg, ink, acc = 0xFFF4EFE4, 0xFF111111, 0xFFFF4B2B; ground(c, bg)
    two = T((("Střih", "do rytmu"), ("Název", "navrhne AI"), ("Schválím", "já"), ("A jde", "to ven")), (("Cut", "to the beat"), ("AI suggests", "a title"), ("I approve", "it"), ("And out", "it goes")))
    for (l1, l2), a, b in zip(two, (.1, 3.1, 4.6, 5.9), (2.8, 4.3, 5.6, 7.4)):
        rise(c, l1, 168, 140, 440, ink, t, a, b); rise(c, l2, 168, 140, 620, ink, t, a + .07, b)
    n = int(min(t, 3.0) / .5); sp = ease(t, 5.9, .5)
    bars = 1 - ease(t, 2.9, .3)
    for i in range(34):
        b = abs(math.sin(i * 1.7)) * .5 + (.5 if i % 4 == 0 else .15); on = i / 34 < t / 3
        h = 130 * b * bars * (1 + .5 * bump(t, math.floor(t / .5) * .5, .2)); box(c, 145 + 25 * i, 790 - h / 2, 13, h, 6, acc if on else 0xFFC9C1B0)
    for i, s in enumerate(("YouTube", "TikTok", "Instagram")):
        x, k = lerp(1450, 1040 + 300 * i, sp), lerp(1, .66, sp)
        if i != 1 and sp == 0: continue
        with at(c, x, 530, k * (1 + .04 * bump(t, n * .5, .2) * (t < 3))):
            shot(c, n, 440, 782, t if t < 3 else 3.2)
            if t > 3.2:
                u = pop(t, 3.3); s2 = T("TRIPLE KILL", "TRIPLE KILL"); m = len(s2) if t > 4 else int((t - 3.3) / .06)
                if u > 0: box(c, -195, 200, 390, 100, 22, WHITE, u); txt(c, s2[:max(0, m)], 58, -width(s2, 58) / 2, 270, ink)
            k2 = pop(t, 4.75, .3)
            if k2 > 0: c.drawCircle(9, 0, 135 * k2, fill(0xFF19C37D)); tick(c, 5, 6, 130, ease(t, 4.85, .2), WHITE)
        if sp > .6: txt(c, s, 58, x, 880, ink, .5, ease(t, 6.25 + .1 * i, .25))
    def mark(c):
        for x in (-95, 0, 95): box(c, x - 38, -95, 76, 150, 18, ink)
        for x in (-95, 0, 95): tick(c, x - 2, -18, 36, 1, acc)
    ending(c, t, 7.5, (1340, 530), acc, 0xFF1B0500, "Wisp Studio", T("Krátká videa od střihu po zveřejnění", "Short videos, from cut to publish"), mark)

# ------------------------------------------------------------------ Kick Clips: a chat message turns the stream upright
def kick_clips(c, t):
    bg, acc, ink = 0xFF0A0D0A, 0xFF53FC18, 0xFFF2FFF0; ground(c, bg); p = ease(t, 3.3, .7)
    w, h = lerp(1130, 470, p), lerp(636, 836, p); cx, cy = lerp(705, 1480, p), lerp(560, 540, p); c.save()
    c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), 36, 36), sk.ClipOp.kIntersect, True)
    c.drawRect(sk.Rect(0, 0, W, H), fill(0xFF1B3A2C)); u = min(t, 99)
    for i in range(7): x = cx - 620 + ((i * 230 - u * 150) % 1500); box(c, x, cy + 40 - 50 * (i % 3), 150, 600, 10, 0xFF14291F)
    for i, a in enumerate((1.0, 1.4, 1.8)):                            # three targets, three hits
        x, y = cx + (-130, 20, 120)[i], cy + (-90, -20, -130)[i]; z = bump(t, a, .9) + bump(t, a + 3.6, .9)
        if z > 0: c.drawCircle(x, y, 62 * min(1, z * 1.6), fill(0xFFFF4D4D)); c.drawCircle(x, y, 90 * z, stroke(WHITE, 7, z))
    line(c, [(cx - 34, cy), (cx + 34, cy)], ink, 8); line(c, [(cx, cy - 34), (cx, cy + 34)], ink, 8)
    for i, s in enumerate(T(("JEDEN", "DVA", "TŘI"), ("ONE", "TWO", "THREE"))):
        a = 4.7 + .4 * i
        if a < t < a + .4 or (i == 2 and t >= a):
            with at(c, cx, cy + 270, max(.01, pop(t, a, .2))): box(c, -width(s, 104) / 2 - 30, -95, width(s, 104) + 60, 130, 24, acc); txt(c, s, 104, 0, 8, bg, .5)
    c.restore(); q = 1 - p
    if q > 0:
        box(c, 145, 180 - 60, 190, 76, 20, 0xFFFF3B3B, q); txt(c, "LIVE", 54, 240, 177, WHITE, .5, q)
        msgs = [(0, "gg"), (.5, T("ty jo", "no way")), (1.3, T("viděli jste to", "did you see that")), (2.1, "!clip")]
        for i, (a, s) in enumerate(msgs):
            if t < a: continue
            up = sum(out(t, b, .3) for b, _ in msgs[i + 1:]); y = 840 - 130 * up; big = s == "!clip"
            with at(c, 1330 + 700 * into(t, 3.2, .4), y, max(.01, pop(t, a, .3)) * (1 + .7 * ease(t, 2.5, .3) if big else 1)):
                if big: box(c, -24, -74, width(s, 84) + 48, 110, 26, acc)
                txt(c, s, 84 if big else 62, 0, 0, bg if big else ink, 0, 1 if big else .75 * (1 - ease(t, 2.45, .25)))
    for s, y, a in (("!clip", 400, 3.9), (T("a za pár minut", "and minutes later"), 560, 4.1), (T("je hotové video", "there's a video"), 690, 4.2)):
        rise(c, s, 190 if s[0] == "!" else 112, 140, y, acc if s[0] == "!" else ink, t, a, 7.4)
    def mark(c): box(c, -72, -125, 144, 250, 28, bg); tick(c, -2, 4, 74, 1, acc)
    ending(c, t, 7.5, (1480, 540), acc, bg, "Kick Clips", T("Ze streamu rovnou krátké video", "From the stream straight to a short"), mark)

# ------------------------------------------------------------------ Rust SQL Engine: three page reads, each one a zoom
PX, PY, PW, PH, NC, NR = 130, 330, 1190, 600, 8, 4
PICK = [(5, 2), (2, 1), (4, 1)]
def sql(c, t):
    bg, ink, hot = 0xFFE5383B, 0xFFFFF3E8, 0xFF1B0506; ground(c, bg)
    q = "select * from zbozi where id = 73412;" if LANG == "cs" else "select * from goods where id = 73412;"
    n = int(clamp((t - .15) / 1.2) * len(q)); txt(c, q[:n], 70, 130, 210, ink, file=MENLO)
    if t < 1.9 and int(t * 4) % 2 == 0: box(c, 136 + width(q[:n], 70, MENLO) if n else 136, 150, 36, 76, 4, ink)
    z = [ease(t, 2.3, .7), ease(t, 3.5, .7)]; cw, ch = PW / NC, PH / NR
    c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(PX - 20, PY - 20, PW + 40, PH + 40), 40, 40), sk.ClipOp.kIntersect, True)
    ground(c, 0xFFC9252B)
    def level(n, x, y, k, a):
        for j in range(NR):
            for i in range(NC):
                on = (i, j) == PICK[n] and t > (1.9, 3.1, 4.3)[n]; gx, gy = x + i * cw * k, y + j * ch * k
                box(c, gx + 7 * k, gy + 7 * k, (cw - 14) * k, (ch - 14) * k, 16 * k, hot if on else ink, a if on else a * .9)
                if n == 2: txt(c, str(73400 + j * NC + i), 42 * k, gx + cw * k / 2, gy + ch * k / 2 + 16 * k, ink if on else hot, .5, a, MENLO)
                elif not on and a > .5:
                    for m in range(3): box(c, gx + 26 * k, gy + (36 + 30 * m) * k, (cw - 52 - 22 * ((i + j + m) % 3)) * k, 13 * k, 6 * k, bg, .55 * a)
    cur = 0 if z[0] < 1 else (1 if z[1] < 1 else 2)
    for n in (0, 1):
        if cur == n:
            p = z[n]; i, j = PICK[n]; k = NC ** p; f = (k - 1) * NC / (NC - 1)      # zoom about the point that lands the picked page on the panel
            x, y = PX - i * cw * f, PY - j * ch * f
            level(n, x, y, k, 1)
            if p > .25:
                gx, gy = x + i * cw * k, y + j * ch * k; v = ease(p, .3, .6); box(c, gx, gy, cw * k, ch * k, 16, 0xFFC9252B, v); level(n + 1, gx, gy, k / NC, v)
    if cur == 2: level(2, PX, PY, 1, 1)
    c.restore()
    r = sum(t > a for a in (1.9, 3.1, 4.3))
    if r:
        a = (1.9, 3.1, 4.3)[r - 1]
        with at(c, 1610, 720, 1 + .15 * bump(t, a, .25)): txt(c, str(r), 460, 0, 0, ink, .5)
        rise(c, T(("čtení" if r else ""), "page read" if r == 1 else "page reads"), 84, 1610, 840, ink, t, 1.9, 99, .5)
    if t > 5.0:
        k = pop(t, 5.0); x, y = PX + (PICK[2][0] + .5) * cw, PY + (PICK[2][1] + .5) * ch
        with at(c, lerp(x, PX + PW / 2, clamp(k)), lerp(y, PY + PH / 2, clamp(k)), max(.05, k)):
            box(c, -470, -190, 940, 380, 50, hot); txt(c, "73412", 200, 0, 10, ink, .5, file=MENLO)
            txt(c, T("jeden ze sta tisíc", "one in a hundred thousand"), 74, 0, 120, ink, .5)
    def mark(c):
        for j in range(3): box(c, -50 - 50 * j, -110 + 80 * j, 100 + 100 * j, 60, 18, bg if j == 2 else ink)
    ending(c, t, 7.3, (725, 630), hot, ink, "Rust SQL Engine", T("Databáze od nuly, bez jediné knihovny", "A database from scratch, no libraries"), mark)

# ------------------------------------------------------------------ Tiny LM: the same sentence, cut into tokens
EN = "Write|a|short|summary|of|what|changed|in|the|project|this|week|.".split("|")
CS = "N|api|š|krát|ké|shr|nutí|toho|,|co|se|v|projektu|ten|hle|tý|den|změ|n|ilo|.".split("|")
def tokens(c, t, a, items, y, col, ink, step):
    x = 130
    for i, s in enumerate(items):
        w = width(s, 62) + 36
        if x + w > 1500: x, y = 130, y + 112
        k = pop(t, a + i * step, .25)
        if k > 0:
            with at(c, x + w / 2, y, k): box(c, -w / 2, -50, w, 96, 18, col); txt(c, s, 62, 0, 19, ink, .5)
        x += w + 10
    return y
def tiny_lm(c, t):
    bg, ink, acc = 0xFFFFD2C7, 0xFF21102B, 0xFF3D3BFF; ground(c, bg)
    n = int(11_000_000 * out(t, .3, 1.3)); s = f"{n:,}".replace(",", T(" ", ",")); d = "0" if n < 10 else s
    if t < 2.6:
        up = -1100 * into(t, 2.2, .35); c.save(); c.translate(0, up); txt(c, d, 300, W / 2, 560, acc, .5)
        rise(c, T("parametrů, žádné stažené váhy", "parameters, no downloaded weights"), 84, W / 2, 720, ink, t, .5, al=.5); c.restore()
    if 2.4 < t < 5.9:
        dx = -2100 * into(t, 5.4, .35); c.save(); c.translate(dx, 0)
        rise(c, T("Stejná věta", "The same sentence"), 96, 130, 170, ink, t, 2.5)
        tokens(c, t, 2.7, EN, 290, 0xFF2BC4B2, ink, .045); tokens(c, t, 3.5, CS, 620, acc, WHITE, .045)
        for a, v, y, l in ((2.7, sum(t > 2.7 + i * .045 for i in range(13)), 370, T("anglicky", "English")), (3.5, sum(t > 3.5 + i * .045 for i in range(21)), 700, T("česky", "Czech"))):
            if t > a: txt(c, str(v), 220, 1680, y, ink, .5); txt(c, l, 64, 1680, y + 78, ink, .5)
        rise(c, T("tokenů, podle tokenizeru o200k", "tokens, by the o200k tokenizer"), 64, 130, 930, ink, t, 4.5); c.restore()
    if t > 5.6:
        rise(c, T("Můj kód zabalí líp než gzip i xz", "Packs my code tighter than gzip or xz"), 96, 130, 210, ink, t, 5.65, 7.5)
        for i, (s, v) in enumerate((("gzip", 2.42), ("xz", 2.10), ("Tiny LM", 1.45))):
            y = 320 + 190 * i; me = i == 2; w = 1180 * v / 2.42 * out(t, 5.8 + .2 * i, .5)
            rise(c, s, 84, 130, y + 95, ink, t, 5.75 + .2 * i)
            if w > 40: box(c, 470, y + 5, w, 125, 28, acc if me else ink, 1 if me else .3); txt(c, f"{v:.2f}".replace(".", T(",", ".")), 84, 470 + w - 30, y + 97, WHITE if me else ink, 1, ease(t, 6.0 + .2 * i, .2))
        rise(c, T("bitů na bajt", "bits per byte"), 64, 470, 950, ink, t, 6.3)
    def mark(c):
        for x, w, k in ((-150, 90, 0xFF2BC4B2), (-50, 60, bg), (20, 130, 0xFF2BC4B2)): box(c, x, -50, w, 100, 20, k)
    ending(c, t, 7.6, (800, 760), acc, WHITE, "Tiny LM", T("Jazykový model od nuly", "A language model from scratch"), mark)

# ------------------------------------------------------------------ LoL Stats: 200 games re-sort themselves
_r = random.Random(4); GAMES = [(_r.random() < .54, _r.choices(range(5), (2, 3, 6, 5, 2))[0], _r.choices(range(4), (3, 5, 4, 2))[0]) for _ in range(200)]
def _slots(key, place):
    seen, pos = {}, []
    for g in sorted(range(200), key=lambda i: (key(i), not GAMES[i][0])): n = seen.get(key(g), 0); seen[key(g)] = n + 1; pos.append((g, place(key(g), n)))
    return dict(pos)
LANE = _slots(lambda i: GAMES[i][1], lambda k, n: (222 + 345 * k + 54 * (n % 5), 800 - 46 * (n // 5)))
TIER = _slots(lambda i: GAMES[i][2], lambda k, n: (420 + 46 * (n % 30), 300 + 165 * k + 46 * (n // 30)))
def lol_stats(c, t):
    bg, gold, win, loss = 0xFF0A1630, 0xFFE9BE5A, 0xFF2FA8FF, 0xFFE8475B; ground(c, bg)
    for s, a, b in ((T("200 ranked her", "200 ranked games"), .1, 2.2), (T("Podle pozice", "By lane"), 2.5, 4.3), (T("A podle šampionů", "And by champion"), 4.6, 7.4)): rise(c, s, 112, 140, 190, gold, t, a, b)
    for k, s in enumerate(("Top", "Jungle", "Mid", "ADC", "Support")): rise(c, s, 72, 330 + 345 * k - 0, 930, 0xFFEAF1FF, t, 2.7 + .05 * k, 4.3, .5)
    for k, s in enumerate("SABC"):
        v = pop(t, 4.75 + .08 * k)
        if v > 0:
            with at(c, 240, 322 + 165 * k, v): box(c, -65, -65, 130, 130, 28, (gold, 0xFF35D0A5, win, 0xFF8A97B5)[k]); txt(c, s, 104, 0, 37, bg, .5)
    for i, (w, l, r) in enumerate(GAMES):
        k = pop(t, .2 + .0078 * i, .25)
        if k <= 0: continue
        x0, y0 = 174 + 65.5 * (i % 25), 330 + 76 * (i // 25); j = (i * 37 % 200) / 200
        p, q = ease(t, 2.5 + .4 * j, .6), ease(t, 4.5 + .4 * j, .6); x, y = lerp(x0, LANE[i][0], p), lerp(y0, LANE[i][1], p); x, y = lerp(x, TIER[i][0], q), lerp(y, TIER[i][1], q)
        s = lerp(lerp(54, 40, p), 38, q) * k; box(c, x - s / 2, y - s / 2, s, s, s * .24, win if w else loss)
    def mark(c):
        for j, h in enumerate((90, 150, 210)): box(c, -125 + 90 * j, 105 - h, 70, h, 16, (loss, win, bg)[j])
    ending(c, t, 7.5, (240, 322), gold, bg, "LoL Stats", T("Moje ranked hry na jednom místě", "My ranked games in one place"), mark)

# ------------------------------------------------------------------ Monster Watch: the shelf, then the one in the leaflet
CANS = [0xFFA6F000, 0xFFF2F2F2, 0xFF27B5FF, 0xFFFF5D8F, 0xFFFF8A1F, 0xFFB45BFF, 0xFFFFD21F, 0xFFE8373D, 0xFF17D1B2, 0xFF8C9AA6]
def can(c, col, k=1.0):
    """A plain energy drink can, 120 x 260 around the origin. No logo on purpose."""
    c.save(); c.scale(k, k); box(c, -46, -130, 92, 24, 8, 0xFFC7CED3); box(c, -46, 106, 92, 24, 8, 0xFFC7CED3); box(c, -60, -116, 120, 232, 22, 0xFF1C231A)
    c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(-60, -116, 120, 232), 22, 22), sk.ClipOp.kIntersect, True)
    line(c, [(22, -84), (-20, 10), (18, 4), (-16, 88)], col, 24); box(c, -52, -116, 10, 232, 5, WHITE, .16); c.restore()
def monster_watch(c, t):
    bg, acc = 0xFF0E1A08, 0xFFA6F000; ground(c, acc); ink = bg
    l1, l2 = T(("Kde je Monster", "zrovna v akci?"), ("Where is Monster", "on sale right now?"))
    rise(c, l1, 190, 140, 500, ink, t, .1, 1.5); rise(c, l2, 190, 140, 710, ink, t, .2, 1.55)
    rise(c, T("20 příchutí na jedné obrazovce", "20 flavours on one screen"), 104, 140, 180, ink, t, 1.9, 3.7); rise(c, T("Ceny hlídá v letácích", "Prices straight from the flyers"), 104, 140, 180, ink, t, 4.0, 7.3)
    go = ease(t, 4.9, .6); hero = 13
    for i in sorted(range(20), key=lambda i: i == hero):
        k = pop(t, 1.8 + .05 * i, .35)
        if k <= 0: continue
        x, y = 230 + 162 * (i % 10), 410 + 340 * (i // 10); col = CANS[(i * 3) % 10]; me = i == hero; lift = 24 * bump(t, 3.5 + .03 * (i % 10), .35)
        if not me: y += 900 * into(t, 4.8 + .015 * i, .5)
        else: x, y = lerp(x, 620, go), lerp(y, 600, go)
        if y > 1300: continue
        with at(c, x, y - lift, k, -7 * go if me else 0): can(c, CANS[3] if me else col, lerp(1.08, 2.55, go) if me else 1.08)
        if i in (2, 5, 9, 11, 13, 16, 18) and not (me and go > .3):
            v = pop(t, 4.0 + .07 * (i % 7), .3)
            if v > 0:
                with at(c, x + 42, y - 105, v, 10): c.drawCircle(0, 0, 50, fill(0xFFFF3B3B)); txt(c, "%", 64, 0, 23, WHITE, .5)
    v = pop(t, 5.5)
    if v > 0:
        with at(c, 1290, 600, v, -4 + 5 * math.sin((t - 5.5) * 5) * math.exp(-(t - 5.5) * 1.6)):
            box(c, -400, -175, 800, 350, 50, bg); c.drawCircle(-335, 0, 24, fill(acc)); txt(c, T("28,90 Kč", "CZK 28.90"), T(170, 138), 35, 20, acc, .5); txt(c, T("v akci", "on sale"), 84, 35, 120, WHITE, .5)
    def mark(c): can(c, acc, .95)
    ending(c, t, 7.4, (1290, 600), 0xFF1E3A10, acc, "Monster Watch", T("Slevy z letáků na jedné obrazovce", "Flyer deals on one screen"), mark)

# ------------------------------------------------------------------ GitHub Reels: a list sorts itself, the winner becomes a script
LEN = [520, 880, 340, 1230, 700, 430]; RANK = {i: r for r, i in enumerate(sorted(range(6), key=lambda i: -LEN[i]))}
def star(c, x, y, r, col):
    p = sk.Path(); [(p.moveTo if i == 0 else p.lineTo)(x + (r if i % 2 == 0 else r * .46) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .46) * math.cos(i * math.pi / 5)) for i in range(10)]
    p.close(); c.drawPath(p, fill(col)); c.drawPath(p, stroke(col, r * .2))
def github_reels(c, t):
    bg, ink, acc = 0xFF5B37F0, WHITE, 0xFFFFE14D; ground(c, bg)
    rise(c, T("Co dneska letí na GitHubu", "What's trending on GitHub"), 104, 140, 180, ink, t, .1, 1.9); rise(c, T("Seřadí, co má šanci zaujmout", "Ranked by what could land"), 104, 140, 180, ink, t, 2.2, 3.8)
    m = ease(t, 4.0, .6)
    for i in sorted(range(6), key=lambda i: -RANK[i]):
        a = .3 + .09 * i; k = out(t, a, .5)
        if k <= 0: continue
        y = lerp(300 + 112 * i, 300 + 112 * RANK[i], ease(t, 2.2 + .07 * i, .8)); top = RANK[i] == 0; gone = 0 if top else into(t, 3.8 + .05 * RANK[i], .4) * 2000
        w = LEN[i] * k * lerp(.45, 1, ease(t, 1.1, .8)); hot = ease(t, 3.0, .2) if top else 0
        if top and m > 0: continue
        star(c, 190 - gone, y + 44, 36, acc); box(c, 270 - gone, y, w, 88, 26, mix(0xFF8D71FF, acc, hot)); box(c, 304 - gone, y + 32, min(w - 60, 210), 24, 12, mix(ink, bg, hot), .9)
    if m > 0:
        x, y, w, h = lerp(270, 1150, m), lerp(300, 110, m), lerp(1230, 560, m), lerp(88, 860, m); box(c, x, y, w, h, lerp(26, 60, m), acc)
        if t > 4.5:
            box(c, x + 50, y + 62, 300 * out(t, 4.5, .3), 50, 16, bg)
            for i, v in enumerate((450, 420, 460, 300, 0, 440, 460, 380, 0, 450, 330)): 
                if v: box(c, x + 50, y + 165 + 58 * i, v * clamp((t - 4.8 - .18 * i) / .2), 28, 14, 0xFF2A1680, .85)
        rise(c, T("A napíše", "Then writes"), 168, 140, 460, ink, t, 4.3, 7.3); rise(c, T("scénář", "the script"), 168, 140, 640, ink, t, 4.4, 7.3); rise(c, T("v češtině", "in Czech"), 104, 140, 790, acc, t, 4.6, 7.3)
    def mark(c): star(c, 0, 0, 120, bg)
    ending(c, t, 7.4, (1430, 540), acc, 0xFF1E0F66, "GitHub Reels", T("Z trendů rovnou scénáře", "From trending to a script"), mark)

# ------------------------------------------------------------------ Subscription Tracker: slips pile up, one gets torn off
def subscriptions(c, t):
    bg, ink, red = 0xFFFFB224, 0xFF1D1304, 0xFFE5322D; ground(c, bg)
    rows = [(T("AI chat", "AI chat"), 490), (T("Filmy", "Films"), 279), (T("Hudba", "Music"), 249), (T("Psaní kódu", "Coding"), 240), (T("Seriály", "Series"), 199)]
    total = sum(v * ease(t, .6 + .5 * i, .3) for i, (_, v) in enumerate(rows)) - 199 * ease(t, 5.1, .4); cur = lambda v: f"{int(round(v)):,}".replace(",", T(" ", ","))
    for i, (s, v) in enumerate(rows):
        a = .45 + .5 * i; k = out(t, a, .35)
        if t < a: continue
        y, x, deg = 130 + 166 * i, 140 - 1000 * (1 - k), (-1.5, 1, -.6, 1.4, -1)[i]; last = i == 4
        if last: f = into(t, 4.95, .6); y += 900 * f; deg += 28 * f
        if y > 1300: continue
        with at(c, x + 400, y + 70, 1, deg):
            fl = ease(t, 3.6, .2) if last else 0; box(c, -400, -70, 800, 146, 22, mix(0xFFFFF8EA, red, fl)); col = mix(ink, WHITE, fl)
            txt(c, s, 80, -355, 30, col); txt(c, str(v), 80, 355, 30, col, 1)
    with at(c, 1420, 420, 1 + .05 * bump(t, .6 + .5 * math.floor(clamp((t - .6) / 2.5) * 5), .25)): txt(c, cur(total), 290, 0, 0, ink, .5)
    txt(c, T("Kč každý měsíc", "CZK every month"), 84, 1420, 540, ink, .5)
    for s, y in zip(T(("Seriály", "48 dní nepoužité"), ("Series", "unused for 48 days")), (700, 800)): rise(c, s, 92, 1420, y, red if y == 700 else ink, t, 3.7, 5.3, .5)
    v = pop(t, 5.9)
    if v > 0:
        with at(c, 1420, 770, v):
            box(c, -400, -125, 800, 250, 44, ink); line(c, [(-345, -50), (-275, 5), (-205, -50)], bg, 12); box(c, -350, -60, 150, 110, 16, 0, paint=stroke(bg, 12))
            txt(c, T("Zítra odejde", "Due tomorrow"), 74, -155, -18, WHITE); txt(c, T("279 Kč", "CZK 279"), 92, -155, 78, bg)
    def mark(c):
        for d, y in ((-7, -40), (4, 30)):
            with at(c, 0, y, 1, d): box(c, -150, -45, 300, 90, 18, bg); box(c, -115, -12, 110, 24, 12, ink); box(c, 60, -12, 55, 24, 12, red)
    ending(c, t, 7.5, (1420, 770), ink, bg, "Subscription Tracker", T("Víš, co ti odchází z účtu", "Know what leaves your account"), mark)

# ------------------------------------------------------------------ Nexus Grind Mobile: five things done, five petals
def petal(c, k):
    c.save(); c.scale(k, k); p = sk.Path(); p.moveTo(0, 0); p.cubicTo(-135, -70, -125, -235, -34, -250); p.lineTo(0, -222); p.lineTo(34, -250); p.cubicTo(125, -235, 135, -70, 0, 0); p.close()
    c.drawPath(p, fill(0xFFFF9CC7)); c.drawPath(p, stroke(0xFFD6337C, 8)); c.restore()
def flower(c, ks):
    for i, k in enumerate(ks):
        if k > 0:
            c.save(); c.rotate(72 * i); petal(c, k); c.restore()
    c.drawCircle(0, 0, 50, fill(0xFFB5135B))
    for i, k in enumerate(ks):
        if k > 0: a = math.radians(72 * i); c.drawCircle(92 * math.sin(a), -92 * math.cos(a), 13 * min(1, k), fill(WHITE))
def nexus_mobile(c, t):
    bg, ink, acc = 0xFFFFD9E8, 0xFF3E0A24, 0xFFD6337C; ground(c, bg); AT = [.9 + 1.0 * i for i in range(5)]
    sway = 2.5 * math.sin(t * 1.6)
    with at(c, 1390, 540, 1, sway * .4):
        box(c, -265, -460, 530, 920, 86, ink); box(c, -238, -433, 476, 866, 62, 0xFFFFF4F9); box(c, -70, -408, 140, 36, 18, ink)
        with at(c, 0, -20, .82 * (1 + .05 * sum(bump(t, a + .3, .3) for a in AT)), 36 * ease(t, 6.0, .9) * 2): flower(c, [pop(t, a + .2, .45) for a in AT])
        for i, a in enumerate(AT): c.drawCircle(-100 + 50 * i, 335, 15, fill(mix(0xFFF0C3D6, acc, ease(t, a + .2, .15))))
    for i, (s, a) in enumerate(zip(T(("Úkoly", "Návyky", "Spánek", "Kalendář", "Připomínky"), ("Tasks", "Habits", "Sleep", "Calendar", "Reminders")), AT)):
        y = 260 + 165 * i; on = ease(t, a, .15); rise(c, s, 128, 300, y, ink, t, .1 + .08 * i, 7.1)
        k = pop(t, .15 + .08 * i) * (1 - ease(t, 7.1, .2)) * (1 - .12 * bump(t, a - .05, .2))
        if k > 0:
            with at(c, 200, y - 44, k): c.drawCircle(0, 0, 54, fill(mix(bg, acc, on))); c.drawCircle(0, 0, 54, stroke(acc, 9)); tick(c, -2, 3, 54, ease(t, a + .03, .2), WHITE)
    def mark(c): c.scale(.5, .5); c.translate(0, 25); flower(c, [1] * 5)
    ending(c, t, 7.2, (1390, 520), 0xFF3E0A24, 0xFFFFD9E8, "Nexus Grind Mobile", T("Tvůj den pro iPhone a Android", "Your day, on iPhone and Android"), mark)

# ------------------------------------------------------------------ Wisp Link: one pointer, two computers
def pointer(c, x, y, press=0.0):
    with at(c, x, y, 1.5 * (1 - .15 * press)):
        p = sk.Path(); p.moveTo(0, 0); [p.lineTo(*q) for q in ((0, 62), (15, 48), (25, 71), (36, 66), (26, 44), (46, 44))]; p.close()
        c.drawPath(p, stroke(WHITE, 9)); c.drawPath(p, fill(0xFF000000))
def wisp_link(c, t):
    bg, ink, here, there = 0xFF7FD1B9, 0xFF16302B, 0xFFF3F5F1, 0xFFF2B84B; ground(c, bg)
    for s, a, b in ((T("Jedna myš pro Mac i Windows", "One mouse for Mac and Windows"), .1, 2.1), (T("Zkopíruješ tady, vložíš tam", "Copy here, paste there"), 2.35, 4.4),
                    (T("Soubory pošleš rovnou", "Send files straight over"), 4.65, 6.0), (T("A druhou obrazovku vidíš v okně", "And see the other screen in a window"), 6.25, 7.6)): rise(c, s, 104, 120, 180, ink, t, a, b)
    X, Y = 430, 640
    for a, d, x, y in ((.55, 1.0, 1400, 600), (1.9, .5, 1290, 575), (2.85, .85, 500, 560)): p = ease(t, a, d); X, Y = lerp(X, x, p), lerp(Y, y, p)
    copied, pasted, sent = ease(t, 2.5, .12), pop(t, 3.85, .3), ease(t, 4.85, .8)
    def screen(x, col, name):
        box(c, x + 330, 830, 150, 70, 0, ink); box(c, x + 220, 885, 370, 30, 15, ink); box(c, x, 290, 810, 550, 50, ink); box(c, x + 24, 314, 762, 502, 30, col); txt(c, name, 62, x + 60, 776, ink, a=.55)
    def note(x, y, k, hot, col=WHITE):
        if k > 0:
            with at(c, x, y, k): box(c, -150, -62, 300, 124, 28, mix(col, ink, hot)); txt(c, T("Ahoj", "Hello"), 84, 0, 28, mix(ink, WHITE, hot), .5)
    def file(x, y, k=1, deg=0):
        with at(c, x, y, k, deg):
            box(c, -75, -95, 150, 190, 22, ink)
            for j, w in enumerate((90, 90, 56)): box(c, -45, -40 + 38 * j, w, 16, 8, bg)
    screen(120, here, "Mac"); screen(990, there, "Windows")
    for a in (1.03, 3.27):                                   # the edge lights up where the pointer goes through
        g = bump(t, a - .12, .4)
        if g > 0: box(c, 944, 565 - 250 * g, 32, 500 * g, 16, WHITE, g)
    note(1290, 540, 1 - .08 * bump(t, 2.45), copied * (1 - ease(t, 3.9, .3))); note(480, 510, pasted, 0, bg)
    k = pop(t, 4.5, .3)
    if k > 0: file(lerp(780, 1620, sent), 560 - 210 * math.sin(math.pi * sent), k, 14 * math.sin(math.pi * sent)) if sent > 0 else file(780, 560, k)
    if t > 6.3:                                              # the PC's picture opens inside the Mac
        p = pop(t, 6.3, .5); w = .72
        with at(c, 525, 565, max(.02, p * w)):
            box(c, -405, -300, 810, 600, 40, ink); [c.drawCircle(-365 + 44 * i, -268, 13, fill((0xFFFF6B5E, there, bg)[i])) for i in range(3)]; box(c, -381, -236, 762, 502, 24, there)
            c.save(); c.translate(-1395, -551); note(1290, 540, 1, 0); file(1620, 560); txt(c, "Windows", 62, 1050, 766, ink, a=.55); c.restore()
    if t < 6.3: pointer(c, X, Y, bump(t, 2.45) + bump(t, 3.8))
    def mark(c): box(c, -125, -95, 150, 115, 20, 0, paint=stroke(bg, 18)); box(c, -25, -40, 160, 125, 22, there)
    ending(c, t, 7.6, (525, 565), ink, there, "Wisp Link", T("Mac a Windows jako jeden počítač", "A Mac and a PC, used as one"), mark)

FILMS = {"wisp-link": wisp_link, "automation": automation, "job-tracker": job_tracker, "wisp-studio": wisp_studio, "kick-clips": kick_clips, "rust-sql-engine": sql, "tiny-lm": tiny_lm,
         "lol-stats": lol_stats, "monster-watch": monster_watch, "github-reels": github_reels, "subscription-tracker": subscriptions, "nexus-grind-mobile": nexus_mobile}
