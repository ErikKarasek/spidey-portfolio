import sys, subprocess, skia as sk, numpy as np
from films import F
from kit import W, H, FPS, subtitles
def draw(c, n, t, lang): f = F[n]; c.save(); f['draw'](c, t, lang); c.restore(); subtitles(c, t, f['txt'][lang], f['dark'])
def frames(n, ts, lang):
    sf = sk.Surface(W, H)
    for t in ts: draw(sf.getCanvas(), n, t, lang); yield sf.toarray(colorType=sk.kRGBA_8888_ColorType)
if sys.argv[1] == 'sheet':
    import cv2; n, lang, N = sys.argv[2], sys.argv[3], int(sys.argv[4]); e = F[n]['end']; f = [cv2.resize(a[:, :, 2::-1], (640, 360), interpolation=cv2.INTER_AREA) for a in frames(n, [e * (i + .5) / N for i in range(N)], lang)]; cv2.imwrite(sys.argv[5], np.vstack([np.hstack(f[i:i + 4]) for i in range(0, N, 4)]))
else:
    n, lang, out, crf = sys.argv[1:5]; N = int(F[n]['end'] * FPS)
    p = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s {W}x{H} -r {FPS} -i - -vf scale=1600:900:flags=lanczos -c:v libx264 -preset medium -crf {crf} -threads 2 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart {out}'.split(), stdin=subprocess.PIPE)
    for a in frames(n, [j / FPS for j in range(N)], lang): p.stdin.write(a.tobytes())
    p.stdin.close(); sys.exit(p.wait())
