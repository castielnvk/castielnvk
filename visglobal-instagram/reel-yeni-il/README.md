# 31 dekabr Həmrəylik Günü + Yeni il Reel

Nəticə: ../posts/07-hemreylik-yeni-il-reels.mp4 (1080×1920, 17 s), cover 07-hemreylik-yeni-il-reels-cover.png, caption 07-hemreylik-yeni-il-reels-metn.txt.

| Vaxt | Səhnə |
|---|---|
| 0–5.5 s | gecə qlobusu, Bakıdan dünyanın şəhərlərinə xətlər (ritmə), "Dünyanın hər yerində / azərbaycanlılar var" |
| 5.5–8.9 s | kamera Azərbaycana yaxınlaşır, ölkə bayraq rənglərində, "31 dekabr, Dünya Azərbaycanlılarının Həmrəylik Günü mübarək!" |
| 8.9–10.9 s | "2026 bitir", 3-2-1 |
| 10.9–14.2 s | musiqinin zərbəsində fişənglər, 2027, "Yeni iliniz mübarək!" |
| 14.2–17 s | loqo, @visglobal.azerbaijan |

Hər şey canvas-da çəkilir (anim.html); qlobus nöqtələri Natural Earth xəritəsindən (world-atlas paketi, dots.js -> dots.json).
Musiqi: Mixkit "Christmas Gifts" (https://assets.mixkit.co/music/862/862.mp3), girişi uzadılıb (mix.py). Fişəng səsləri Mixkit (2989, 2990, 2993, 2994, 3105), klik/whoosh Envato (../reel-stok).
Qurmaq: npm i && node dots.js && python3 mix.py && node render.js && ./master.sh
