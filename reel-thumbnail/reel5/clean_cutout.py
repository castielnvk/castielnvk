# Reel 5 fon kəsiminin əl ilə düzəlişi: arxadakı stulu silir.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, sys
p = sys.argv[1]
im = Image.open(p); a = np.array(im).astype(float)
m = Image.new('L', im.size, 0)
ImageDraw.Draw(m).polygon([(0,620),(345,620),(345,835),(300,852),(240,878),(170,925),(110,975),(60,1035),(0,1080)], fill=255)
m = np.array(m.filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
a[:,:,3] *= 1 - m
Image.fromarray(a.astype(np.uint8)).save(p)
