# Reel 4 fon kəsiminin əl ilə düzəlişi: sağ qulaqlıq yastığını bərpa edir.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
p = sys.argv[1]
im = Image.open(p); a = np.array(im).astype(float)
m = Image.new('L', im.size, 0)
ImageDraw.Draw(m).polygon([(718,664),(724,676),(734,690),(734,860),(712,872),(668,876),(660,800),(663,730),(684,684)], fill=255)
m = np.array(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float)
a[:,:,3] = np.maximum(a[:,:,3], m)
Image.fromarray(a.astype(np.uint8)).save(p)
