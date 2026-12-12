"""Profile icons (1080x1080) in the same style as the chat videos."""
import math, skia
S = 1080
XB = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf")

def C(r, g, b, a=255): return skia.ColorSetARGB(a, r, g, b)

def base(cv):
    cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(S/2, S/2), S*0.75, [C(30, 26, 52), C(12, 13, 17)])))

def grad():
    return skia.GradientShader.MakeLinear([skia.Point(200, 250), skia.Point(880, 830)],
                                          [C(150, 96, 255), C(70, 120, 255)])

def bubble(cv, x0, y0, x1, y1, r, tail_left=False, paint=None):
    rr = skia.RRect(); rad = [skia.Point(r, r)] * 4
    rad[3 if tail_left else 2] = skia.Point(r * 0.25, r * 0.25)
    rr.setRectRadii(skia.Rect(x0, y0, x1, y1), rad); cv.drawRRect(rr, paint)

def dots(cv, cx, cy, gap, rad, col, alphas=(1, .7, .4)):
    for k, a in enumerate(alphas):
        p = skia.Paint(AntiAlias=True, Color=col); p.setAlphaf(a)
        cv.drawCircle(cx + (k - 1) * gap, cy, rad, p)

def save(name, draw):
    surf = skia.Surface(S, S); cv = surf.getCanvas(); draw(cv)
    surf.makeImageSnapshot().save(name)

# A: gradient bubble with typing dots
def a(cv):
    base(cv)
    glow = skia.Paint(AntiAlias=True, Color=C(130, 100, 255, 150))
    glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(250, 340, 830, 740), 190, 190), glow)
    bubble(cv, 230, 320, 850, 760, 200, paint=skia.Paint(AntiAlias=True, Shader=grad()))
    dots(cv, 540, 540, 150, 52, C(255, 255, 255))
save("icon_A_typing.png", a)

# B: grey incoming bubble with "?" + small purple reply bubble
def b(cv):
    base(cv)
    bubble(cv, 170, 250, 760, 640, 170, tail_left=True, paint=skia.Paint(AntiAlias=True, Color=C(48, 49, 58)))
    f = skia.Font(XB, 300); w = f.measureText("?")
    cv.drawString("?", 465 - w/2, 555, f, skia.Paint(AntiAlias=True, Color=C(255, 255, 255)))
    bubble(cv, 500, 600, 910, 850, 125, paint=skia.Paint(AntiAlias=True, Shader=grad()))
    dots(cv, 705, 725, 95, 32, C(255, 255, 255))
save("icon_B_unknown.png", b)

# C: wordmark "seen." with typing bubble
def c(cv):
    base(cv)
    f = skia.Font(XB, 290); w = f.measureText("seen")
    cv.drawString("seen", 540 - w/2 - 40, 640, f, skia.Paint(AntiAlias=True, Color=C(255, 255, 255)))
    cv.drawCircle(540 + w/2 + 10, 615, 34, skia.Paint(AntiAlias=True, Shader=grad()))
save("icon_C_wordmark.png", c)
