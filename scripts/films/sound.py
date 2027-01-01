"""Score and effects for one film, synthesised, so there is nothing to license: python sound.py <film> <picture.mp4> <out.mp4>
The loudness pass and mux come from the cinetic-studio skill (MIT), expected in ~/.claude/skills."""
import os, sys
import numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.expanduser("~/.claude/skills/cinetic-studio/scripts"))
SR, SEC = 48000, 10
# film: four bass roots, beat style, when the music starts, when the name opens, then what is heard when
CUES = {
 "wisp-link": ([43, 43, 47, 40], "four", 0, 7.6, [("whoosh", .85), ("note", 1.05, 2), ("click", 2.5), ("whoosh", 3.05), ("note", 3.27, 1), ("click", 3.85), ("pop", 3.9), ("pop", 4.5), ("whoosh", 4.95), ("thud", 5.6), ("bell", 6.35)]),
 "automation": ([45, 41, 48, 43], "soft", 0, 7.6, [("tick", 2.45), ("tick", 3.85), ("rise", 4.8), ("bell", 6.0), ("click", 7.05)]),
 "job-tracker": ([43, 43, 48, 50], "four", 2, 7.4, [("rain", .25, 1.3), ("sweep", 2.3), ("pop", 2.75), ("pop", 2.95), ("pop", 3.1), ("whoosh", 3.9), ("tick", 5.3), ("tick", 6.0), ("bell", 6.7)]),
 "wisp-studio": ([40, 40, 43, 45], "break", 0, 7.5, [("click", .5), ("click", 1), ("click", 1.5), ("click", 2), ("click", 2.5), ("rain", 3.3, .6), ("thud", 4.8), ("whoosh", 5.9)]),
 "kick-clips": ([38, 38, 41, 36], "break", 1, 7.5, [("pop", 0), ("pop", .5), ("thud", 1.15), ("thud", 1.6), ("thud", 2.0), ("bell", 2.15), ("whoosh", 3.3), ("click", 4.7), ("click", 5.1), ("thud", 5.5)]),
 "rust-sql-engine": ([36, 36, 39, 34], "four", 2, 7.3, [("rain", .15, 1.2), ("tick", 1.9), ("sweep", 2.3), ("tick", 3.1), ("sweep", 3.5), ("tick", 4.3), ("bell", 5.0)]),
 "tiny-lm": ([41, 44, 46, 39], "soft", 0, 7.6, [("rise", .3), ("whoosh", 2.2), ("rain", 2.7, .6), ("rain", 3.5, 1.0), ("whoosh", 5.4), ("pop", 5.8), ("pop", 6.0), ("bell", 6.2)]),
 "lol-stats": ([45, 45, 41, 43], "four", 0, 7.5, [("rain", .2, 1.6), ("sweep", 2.5), ("rain", 2.6, .8), ("sweep", 4.5), ("rain", 4.6, .8), ("bell", 5.6)]),
 "monster-watch": ([40, 43, 38, 40], "break", 0, 7.4, [("rain", 1.8, 1.0), ("pop", 4.0), ("pop", 4.14), ("pop", 4.28), ("pop", 4.42), ("whoosh", 4.85), ("thud", 5.55), ("bell", 5.6)]),
 "github-reels": ([43, 46, 41, 48], "four", 0, 7.4, [("rain", .3, .6), ("sweep", 2.2), ("bell", 3.1), ("whoosh", 3.95), ("rain", 4.8, 1.9)]),
 "subscription-tracker": ([41, 41, 46, 44], "soft", 0, 7.5, [("thud", .6), ("thud", 1.1), ("thud", 1.6), ("thud", 2.1), ("thud", 2.6), ("low", 3.6), ("whoosh", 4.95), ("bell", 5.95)]),
 "nexus-grind-mobile": ([48, 45, 41, 43], "soft", 0, 7.2, [("note", .95, 0), ("note", 1.95, 1), ("note", 2.95, 2), ("note", 3.95, 3), ("note", 4.95, 4), ("rise", 5.9)]),
}
rng = np.random.default_rng(11); bus = np.zeros((SR * SEC, 2))
def tt(d): return np.arange(int(d * SR)) / SR
def filt(x, f, kind): return sosfilt(butter(2, f, kind, fs=SR, output="sos"), x)
def put(x, t, db=0, pan=0.0):
    i = int(t * SR); x = x[:max(0, len(bus) - i)] * 10 ** (db / 20); a = (pan + 1) * np.pi / 4; bus[i:i + len(x)] += np.c_[x * np.cos(a), x * np.sin(a)] * 1.414
def env(d, atk, dec): t = tt(d); return np.minimum(1, t / atk) * np.exp(-t / dec) * np.minimum(1, (d - t) / .01)
def noise(d): return rng.standard_normal(int(d * SR))
def kick(): t = tt(.35); return np.sin(2 * np.pi * (48 * t + 5.2 * (1 - np.exp(-t / .028)))) * env(.35, .001, .11)
def hat(d=.03): return filt(noise(.12), 7500, "high") * env(.12, .001, d)
def snap(): return filt(noise(.25), [1100, 3800], "band") * env(.25, .001, .05)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def bass(m, d=.3): t = tt(d); p = 2 * np.pi * hz(m) * t; return np.tanh(1.6 * (np.sin(p) + .35 * np.sin(2 * p))) * env(d, .004, .16)
def pluck(m, d=.9, dec=.22): t = tt(d); return sum(np.sin(2 * np.pi * hz(m) * k * t) * np.exp(-t * k * 2.2) / k ** 1.3 for k in (1, 2, 3, 5)) * env(d, .002, dec)
def click(f=1900): t = tt(.06); return (np.sin(2 * np.pi * f * t) + .5 * filt(noise(.06), 3000, "high")[:len(t)]) * env(.06, .0005, .009)
def blip(f0, f1, d=.12): t = tt(d); return np.sin(2 * np.pi * (f0 * t + (f1 - f0) * t * t / 2 / d)) * env(d, .002, d / 3)
def whoosh(d, lo, hi): n = noise(d); u = np.linspace(0, 1, len(n)); return (filt(n, [lo, lo * 2.2], "band") * (1 - u) + filt(n, [hi, hi * 2], "band") * u) * np.sin(np.pi * u) ** 1.6

def main(film, picture, dst):
    import stage as st
    root, style, start, end, cues = CUES[film]; key = root[0]; third = 3 if style != "soft" else 4
    beat = .5
    for b in range(int(start / beat), int((end - .01) / beat) + 1):
        t = b * beat; r = root[(b // 4) % 4]; bar = b % 4
        if style == "four": put(kick(), t, -8); put(hat(), t + .25, -24, .25)
        elif style == "break":
            if bar in (0, 2): put(kick(), t, -7)
            if bar == 1: put(kick(), t + .25, -11)
            for k in (0, .125, .25, .375): put(hat(.014), t + k, -29 + 4 * (k == .25), .3 - 2 * k)
        elif bar in (0, 2): put(kick(), t, -12)
        if bar % 2 and style != "soft": put(snap(), t, -19)
        put(bass(r, .42 if style == "soft" else .3), t, -15 if style == "soft" else -13)
        if style != "soft": put(bass(r + (12 if b % 2 else 7), .18), t + .25, -19)
        for j, m in enumerate(((12, 19), (12 + third, 24))[b % 2]): put(pluck(r + m + 12, .6, .18 if style == "soft" else .11), t + .25 * j + (.125 if style != "soft" else 0), -23 if style == "soft" else -26, (-.4, .4)[j])
    for cue in cues:
        k, t = cue[:2]
        if k == "tick": put(click(1500), t, -11); put(pluck(key + 36, .5, .12), t, -20)
        elif k == "click": put(click(), t, -12)
        elif k == "pop": put(blip(420, 900), t, -15, rng.uniform(-.4, .4))
        elif k == "thud": put(blip(190, 70, .2), t, -9); put(click(900), t, -18)
        elif k == "low": put(blip(300, 120, .4), t, -11)
        elif k == "bell": put(pluck(key + 31, 1.4, .4), t, -16, -.2); put(pluck(key + 36, 1.4, .4), t + .09, -16, .2)
        elif k == "whoosh": put(whoosh(.55, 350, 2200), t - .05, -15)
        elif k == "sweep": put(whoosh(.9, 1600, 500), t, -20)
        elif k == "rise": put(whoosh(1.2, 250, 1500), t, -19)
        elif k == "note": put(pluck(key + 24 + (0, 4, 7, 12, 16)[cue[2]], 1.4, .45), t, -13)
        elif k == "rain":
            n = int(cue[2] / .075)
            for i in range(n): put(click(1100 + 700 * rng.random()), t + cue[2] * i / n, -24 + 3 * rng.random(), rng.uniform(-.6, .6))
    i = int(end * SR); bus[i:] *= np.exp(-np.arange(len(bus) - i) / SR / .06)[:, None]
    put(whoosh(.5, 300, 2600), end - .05, -14); put(kick(), end + .4, -6)
    for m, p in ((0, 0), (12, -.2), (19, .3), (24, -.4), (24 + third, .4), (31, 0)): put(pluck(key + m, 2.0, .7), end + .4, -15, p)
    if os.path.exists(dst): os.remove(dst)
    print(film, st.finish(picture, dst, SEC, 60, bed=np.tanh(bus * 1.1).astype(np.float32), fade=.35)["true_peak_dbtp"])
if __name__ == "__main__": main(*sys.argv[1:4])
