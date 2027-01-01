"""Contact sheet: python sheet.py out.png cs t1,t2,.. film [film ..]"""
import sys, numpy as np, skia as sk, films
from render import frame
films.LANG = sys.argv[2]; rows = []
for n in sys.argv[4:]: rows.append(np.hstack([np.pad(frame(n, float(t), .25, 1), ((3, 3), (3, 3), (0, 0)), constant_values=128) for t in sys.argv[3].split(",")]))
a = np.vstack(rows); sk.Image.fromarray(np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), colorType=sk.kRGBA_8888_ColorType).save(sys.argv[1], sk.kPNG)
