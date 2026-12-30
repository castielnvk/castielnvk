# Tünd saç + naxışlı divar üçün kənar təmizləmə: python3 cutout_hair.py <orijinal> <rembg PNG> <nəticə PNG>
# Divar ləkələrini (saça yapışmış nöqtələri) atır, kənar piksellərə ən yaxın bütöv pikselin rəngini verir.
import sys, numpy as np
from PIL import Image
from scipy.ndimage import binary_opening, binary_dilation, label, distance_transform_edt, gaussian_filter
src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
a = np.asarray(Image.open(sys.argv[2]).split()[3]).astype(np.float32) / 255
yy, xx = np.mgrid[-6:7, -6:7]; disk = xx**2 + yy**2 <= 36
core = binary_opening(a > 0.6, disk)                       # nazik/kiçik ləkələr açılışla itir
l, n = label(core); core = l == (np.argmax(np.bincount(l.ravel())[1:]) + 1)
near = binary_dilation(core, iterations=4)                 # yalnız gövdəyə bitişik incə tellər qalır
al = np.clip((a - 0.3) / 0.55, 0, 1) * gaussian_filter(near.astype(np.float32), 1.5)
solid = (a > 0.97) & core
_, (iy, ix) = distance_transform_edt(~solid, return_indices=True)
fill = gaussian_filter(src[iy, ix], (1, 1, 0))
w = np.clip((0.97 - a) / 0.25, 0, 1)[..., None]            # yarımşəffaf kənarda divarın rəngi yox, saçın rəngi
rgb = src * (1 - w) + fill * w
Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8), 'RGBA').save(sys.argv[3])
