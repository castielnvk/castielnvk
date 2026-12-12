"""Cover (1080x1920) for a chat-story Reel. Title kept inside the 4:5 grid crop (y 285..1635)."""
import sys, skia
bg_path, out, lines, part = sys.argv[1], sys.argv[2], sys.argv[3].split("|"), sys.argv[4]
W, H = 1080, 1920
XB = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")
BD = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Bold.otf")
def C(r, g, b, a=255): return skia.ColorSetARGB(a, r, g, b)
surf = skia.Surface(W, H); cv = surf.getCanvas()
img = skia.Image.open(bg_path)
p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(7, 7))
cv.drawImage(img, 0, 0, skia.SamplingOptions(), p)
cv.drawPaint(skia.Paint(Color=C(8, 8, 12, 150)))
cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
    skia.Point(W/2, H/2), 1150, [C(0, 0, 0, 0), C(0, 0, 0, 0), C(190, 0, 20, 220)], [0, 0.42, 1])))
# incoming bubble with the hook line
size = 150 if max(len(l) for l in lines) <= 9 else 126
f = skia.Font(XB, size)
lh = size * 1.02
block_h = lh * len(lines)
top = 960 - block_h / 2 - 40
for k, l in enumerate(lines):
    w = f.measureText(l)
    y = top + (k + 0.82) * lh
    sh = skia.Paint(AntiAlias=True, Color=C(0, 0, 0, 200))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    cv.drawString(l, W/2 - w/2, y + 8, f, sh)
    col = C(255, 255, 255) if k < len(lines) - 1 else C(255, 70, 80)
    cv.drawString(l, W/2 - w/2, y, f, skia.Paint(AntiAlias=True, Color=col))
# "Unknown Number" chip above
fb = skia.Font(BD, 40); t = "❓ Unknown Number"
t = "Unknown Number"; tw = fb.measureText(t)
cy = top - 70
cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W/2 - tw/2 - 90, cy - 45, W/2 + tw/2 + 40, cy + 45), 45, 45),
             skia.Paint(AntiAlias=True, Color=C(42, 43, 50, 235)))
cv.drawCircle(W/2 - tw/2 - 42, cy, 30, skia.Paint(AntiAlias=True, Color=C(80, 82, 94)))
fq = skia.Font(XB, 38); cv.drawString("?", W/2 - tw/2 - 42 - fq.measureText("?")/2, cy + 14, fq, skia.Paint(AntiAlias=True, Color=C(255, 255, 255)))
cv.drawString(t, W/2 - tw/2, cy + 14, fb, skia.Paint(AntiAlias=True, Color=C(255, 255, 255)))
# PART pill below
by = top + block_h + 90
fp = skia.Font(XB, 46); pw = fp.measureText(part)
grad = skia.GradientShader.MakeLinear([skia.Point(W/2 - pw/2, 0), skia.Point(W/2 + pw/2, 0)], [C(150, 96, 255), C(70, 120, 255)])
cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W/2 - pw/2 - 44, by - 50, W/2 + pw/2 + 44, by + 30), 40, 40), skia.Paint(AntiAlias=True, Shader=grad))
cv.drawString(part, W/2 - pw/2, by + 6, fp, skia.Paint(AntiAlias=True, Color=C(255, 255, 255)))
surf.makeImageSnapshot().save(out)
