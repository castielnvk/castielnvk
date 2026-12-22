"""Edit decision list. Times T are on the output timeline (s). Source crops are in 832x464 source pixels:
keys = [(rel_time, cx, cy, crop_height)], interpolated linearly. Cuts sit on the orchestra's beats
(clip 6, ~108 BPM)."""
import os
UP = "/root/.claude/uploads/45c1dcfb-1296-524b-8329-1a9f917debc0/"
SRC = {
    1: UP + "b80e4dc2-5c8bbc59-ea12-47e1-af3e-a5a779ba93a9.mov",
    2: UP + "1b0aa26f-a1d8285a-cde8-4b00-b39f-fbf46ed1582a.mov",
    3: UP + "772d467f-0d398f85-0f40-452a-a375-df7a0b0890a0.mov",
    4: UP + "5b1f4526-679dba2c-de37-40d2-8c3b-f283e42c37cc.mov",
    5: UP + "fa9f21f2-49fe1b96-fdec-4a57-ad30-c6f2420a62fa.mov",
    6: UP + "6d6e80c1-95410d7b-ca41-4a99-bf43-d4f46bfaa8d2.mov",
}
DUR = 60.0
BED_OFFSET_A = 0.07   # clip-6 time = T + 0.07 before the singer section
BED_OFFSET_B = 0.45   # clip-6 time = T + 0.45 after it (re-enters on a downbeat)
SINGER = {"T0": 27.86, "T1": 35.24, "src": 27.45}

def W(clip, src, *keys):
    return {"clip": clip, "src": src, "keys": list(keys)}

A, Bo = BED_OFFSET_A, BED_OFFSET_B
SHOTS = [
    # T0, T1, layout, windows, transition, text
    dict(T=(0.00, 4.43), layout="single", wins=[W(3, 7.40, (0, 430, 232, 464), (4.4, 400, 232, 464))],
         trans="star", text=dict(kind="title", big="Yeni il", gold="bayramı")),
    dict(T=(4.43, 6.64), layout="big", wins=[W(2, 8.00, (0, 400, 232, 464), (2.2, 380, 232, 440))],
         trans="flash"),
    dict(T=(6.64, 8.85), layout="big", wins=[W(5, 10.00, (0, 470, 260, 420), (2.2, 470, 250, 400))],
         trans="push"),
    dict(T=(8.85, 13.33), layout="stacked",
         wins=[W(6, 8.85 + A, (0, 300, 290, 340), (4.5, 330, 290, 330)),
               W(6, 8.85 + A, (0, 540, 270, 340), (4.5, 520, 270, 330))],
         trans="slide", text=dict(kind="label", small="BAYRAMIN RİTMİ", big="Canlı orkestr")),
    dict(T=(13.33, 15.53), layout="big", wins=[W(3, 1.00, (0, 200, 260, 400), (2.2, 320, 250, 400))],
         trans="flash"),
    dict(T=(15.53, 17.79), layout="single", wins=[W(4, 17.00, (0, 540, 250, 420), (2.3, 560, 250, 420))],
         trans="push", text=dict(kind="line", big="Kiçik elflər", gold="meydanda")),
    dict(T=(17.79, 22.31), layout="stacked",
         wins=[W(5, 16.00, (0, 440, 250, 400), (4.5, 480, 270, 400)),
               W(2, 18.00, (0, 430, 260, 400), (4.5, 400, 260, 400))],
         trans="slide", text=dict(kind="line", big="Rəqsə hamı", gold="qoşuldu!")),
    dict(T=(22.31, 24.54), layout="big", wins=[W(3, 8.40, (0, 380, 232, 464), (2.2, 360, 232, 464))],
         trans="zoom"),
    dict(T=(24.54, 27.86), layout="big", wins=[W(6, 24.54 + A, (0, 470, 232, 464), (3.3, 440, 232, 464))],
         trans="push"),
    # singer: his own live audio from clip 2
    dict(T=(27.86, 31.55), layout="tall", wins=[W(2, 27.45, (0, 385, 232, 464), (3.7, 330, 232, 464))],
         trans="star", text=dict(kind="label", small="SƏHNƏDƏ", big="Canlı ifa")),
    dict(T=(31.55, 35.24), layout="tall", wins=[W(2, 31.14, (0, 320, 205, 370), (3.7, 280, 215, 370))],
         trans="zoom", keep_text=True),
    dict(T=(35.24, 39.70), layout="big", wins=[W(6, 35.24 + Bo, (0, 420, 250, 430), (4.5, 400, 250, 430))],
         trans="flash", kb=0.06),
    dict(T=(39.70, 41.93), layout="single", wins=[W(4, 26.00, (0, 430, 232, 464), (2.2, 430, 232, 464))],
         trans="push", text=dict(kind="line", big="Bütün zal", gold="bayram ovqatında")),
    dict(T=(41.93, 46.45), layout="single", wins=[W(6, 41.93 + Bo, (0, 470, 232, 464), (4.5, 450, 232, 464))],
         trans="flash", keep_text=True),
    dict(T=(46.45, 48.61), layout="single", wins=[W(5, 0.90, (0, 370, 200, 380), (1.1, 372, 190, 380), (1.5, 350, 200, 370), (2.2, 280, 190, 360))],
         trans="zoom", text=dict(kind="line", big="Ən gözəl hədiyyə —", gold="təbəssüm")),
    dict(T=(48.61, 50.82), layout="single", wins=[W(1, 0.50, (0, 360, 232, 464), (2.2, 360, 232, 464))],
         trans="push", keep_text=True),
    dict(T=(50.82, 55.14), layout="stacked_full",
         wins=[W(6, 50.82 + Bo, (0, 260, 300, 330), (4.4, 270, 300, 330)),
               W(6, 50.82 + Bo, (0, 560, 300, 330), (4.4, 557, 300, 330))],
         trans="slide"),
    dict(T=(55.14, 60.00), layout="end", wins=[W(5, 20.55, (0, 450, 232, 464), (0.5, 450, 232, 464))],
         trans="flash", text=dict(kind="end", big="Yeni iliniz", gold="mübarək!", small="Valideyn himayəsindən məhrum olmuş uşaqlar üçün 2 nömrəli Ümumi orta internat məktəbi")),
]

# SFX cues (time of transition)
SFX = [("thump", 0.0)]
for s in SHOTS[1:]:
    if s["trans"] in ("flash", "push", "slide", "star"):
        SFX.append(("whoosh", s["T"][0]))
SFX.append(("shutter", 55.14 + 0.55))
