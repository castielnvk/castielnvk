# Builds a film-look 3D LUT (.cube, 33^3) for Rec.709 SDR input.
# Look: slightly under-exposed, filmic S-curve with rolled highlights and soft (not crushed) blacks,
# teal shadows / warm highlights split-tone, greens pushed toward teal-olive, warm tones kept,
# subtractive density (saturated colours get darker), overall restrained saturation.
import numpy as np, sys
n = 33
g = np.linspace(0, 1, n)
b, gg, r = np.meshgrid(g, g, g, indexing='ij')  # .cube order: R fastest
rgb = np.stack([r, gg, b], -1)

lin = rgb ** 2.4                       # to ~linear
lin *= 0.82                            # -0.3 stop, moodier
def filmic(x):                         # Hable-ish shoulder + toe
    A, B, C, D, E, F = 0.22, 0.30, 0.10, 0.20, 0.012, 0.30
    return ((x * (A * x + C * B) + D * E) / (x * (A * x + B) + D * F)) - E / F
import os
K=float(os.environ.get('K','0.8')); CON=float(os.environ.get('CON','1.25')); TON=float(os.environ.get('TON','2.0'))
W = 1.6
out = filmic(lin * K) / filmic(np.array(W))
out = np.clip(out, 0, 1) ** (1 / 2.4)

# extra contrast in the mids (S around 0.45)
out = np.clip(0.42 + (out - 0.42) * CON, 0, 1)

luma = out @ np.array([0.2126, 0.7152, 0.0722])
L = luma[..., None]

# hue-selective work in a simple chroma space
mx = out.max(-1); mn = out.min(-1); sat = (mx - mn) / (mx + 1e-6)
R_, G_, B_ = out[..., 0], out[..., 1], out[..., 2]
greenish = np.clip((G_ - np.maximum(R_, B_)) * 6, 0, 1)        # foliage / green bins
orange = np.clip((R_ - B_) * 3, 0, 1) * np.clip(1 - np.abs(G_ - (R_ + B_) / 2) * 3, 0, 1)
# push greens toward teal-olive and desaturate them
out[..., 1] -= greenish * 0.04
out[..., 2] += greenish * 0.03
# global saturation 0.80, but keep warm/orange tones (fur, leaves) at 0.95
s = 0.80 + 0.15 * orange
out = L + (out - L) * s[..., None]

# subtractive density: saturated colours get a little darker (film dye look)
out *= (1 - 0.10 * np.clip(sat, 0, 1))[..., None]

# split toning: teal shadows, warm amber highlights
luma = (out @ np.array([0.2126, 0.7152, 0.0722]))[..., None]
sh = np.clip(1 - luma / 0.45, 0, 1) ** 1.5
hi = np.clip((luma - 0.55) / 0.45, 0, 1) ** 1.2
out += sh * TON * np.array([-0.030, 0.010, 0.030])
out += hi * TON * np.array([0.028, 0.006, -0.032])

# soft black floor (lifted ~2%) and highlight ceiling (~96%) — print-film feel
out = 0.018 + np.clip(out, 0, 1) * (0.958 - 0.018)

out = np.clip(out, 0, 1).reshape(-1, 3)
with open(sys.argv[1], 'w') as f:
    f.write('TITLE "kino"\nLUT_3D_SIZE %d\n' % n)
    for v in out: f.write('%.6f %.6f %.6f\n' % tuple(v))
print('ok')
