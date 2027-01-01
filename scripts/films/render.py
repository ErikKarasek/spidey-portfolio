"""Silent picture of one film: python render.py <film> <cs|en> out.mp4"""
import subprocess, sys
import numpy as np, skia as sk, films
from kit import W, H
FPS = 60
def frame(name, t, scale=1.0, n=3):
    w, h = int(W * scale), int(H * scale); acc = 0
    for k in range(n):                                       # a few moments per frame: motion blur
        s = sk.Surface(w, h); c = s.getCanvas(); c.scale(scale, scale); films.FILMS[name](c, max(0, t + (k - (n - 1) / 2) / n * .45 / FPS))
        acc = acc + s.toarray(colorType=sk.kRGB_888x_ColorType)[:, :, :3].astype(np.uint16)
    return (acc / n + .5).astype(np.uint8)
if __name__ == "__main__":
    name, films.LANG, dst = sys.argv[1:4]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-threads", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", dst], stdin=subprocess.PIPE)
    for i in range(films.SECONDS * FPS): p.stdin.write(frame(name, i / FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
