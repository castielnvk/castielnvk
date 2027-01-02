import sys; sys.path.append('/workspace/castielnvk/kadr-xarici/template')
from render import *
import cover as C
g = grade(raw('hd', 1767.0), 'arc') * 1.05; k = 1.16; top = cv2.warpAffine(g.astype(np.float32), np.float32([[k, 0, 540 - .53 * 1280 * k], [0, k, 172]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); q = lambda a: np.clip(a, 0, 1) ** 2 * (3 - 2 * np.clip(a, 0, 1)); top = top * (.02 + .98 * q((YY - 172) / 110))[..., None] * (.02 + .98 * q((1010 - XX) / 190) * q(XX / 150))[..., None]      # face inside the 3:4 grid crop
C.cover(top, C.fit(grade(raw('a4', .3), 'seaai') * 1.15, 1000, .5, .46, 1.0), 'XƏZƏR, 1942', 'HİTLER BAKINI', 'NİYƏ İSTƏYİRDİ?', 'Bir tortun sirri', 'cover.jpg', 'fonts')
im = Image.open('cover.jpg'); s = Image.new('RGB', (920, 960)); s.paste(im.resize((540, 960)), (0, 0)); s.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480)), (550, 0)); s.save('qc/cover.jpg')
