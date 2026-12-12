# Mesajlaşma hekayələri (text-message story Reels)

Dünya auditoriyası üçün ingilisdilli, uydurma çat hekayələri. Çat interfeysi orijinal, ümumi dizayndır
(heç bir real tətbiqin brendi yoxdur). Hekayələr fantastikadır, "real hadisə" kimi təqdim olunmur.

    python3 chatstory.py stories/01-dont-open-the-door.json   # -> out/01-dont-open-the-door.mp4

Yeni hekayə = yeni JSON fayl `stories/` qovluğunda. Mesaj sahələri: `from` (me/them), `text`,
istəyə görə `pause`, `typing`, `sfx` (knock, knock_hard, hit, boom), `fx` (shake, punch, red),
`mood: "tense"` (ürək döyüntüsü başlayır), `after_sfx`/`after_fx`.

Asılılıqlar: `pip install skia-python scipy`, `apt-get install libegl1 fonts-noto-color-emoji`, ffmpeg, Inter.

| # | hekayə | müddət |
|---|---|---|
| 01 | Don't open the door (Part 1, cliffhanger) | 46 s |
| 02 | Don't open the door — Part 2 ("Who's lying?") | 39 s |
