# Cut-out kənarlarını təmizləyir: python3 cutout_clean.py <orijinal foto> <rembg PNG> <nəticə PNG>
# (rembg birefnet-portrait ilə kəs, sonra bunu işlət — açıq divarın haləsi qalmır)
import numpy as np, sys
from PIL import Image, ImageFilter
from scipy.ndimage import grey_erosion, gaussian_filter
src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
a = np.asarray(Image.open(sys.argv[2]).split()[3]).astype(np.float32) / 255
# 1) kənarı ~2 px içəri çək, sonra yumşalt (halo qalmasın)
a2 = grey_erosion(a, size=(5, 5))
a2 = gaussian_filter(a2, 1.0)
a2 = np.clip((a2 - 0.08) / 0.84, 0, 1)
# 2) yerli fon rəngi: yalnız divar piksellərindən bulanıq orta
bgm = (a < 0.05).astype(np.float32)
num = np.stack([gaussian_filter(src[..., c] * bgm, 25) for c in range(3)], -1)
den = gaussian_filter(bgm, 25)[..., None] + 1e-4
B = num / den
# 3) rəng təmizləmə: F = (C - (1-α)B)/α  (yarımşəffaf kənarlarda divarın rəngi çıxarılır)
al = np.maximum(a2, 0.02)[..., None]
F = np.clip((src - (1 - al) * B) / al, 0, 255)
F = np.where(a2[..., None] > 0.98, src, F)
out = np.dstack([F, a2 * 255]).astype(np.uint8)
Image.fromarray(out, 'RGBA').save(sys.argv[3])
