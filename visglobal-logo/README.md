# VISGLOBAL: loqo layihəsi

Müştəri: VISGLOBAL, yeni viza dəstək şirkəti. Loqo sıfırdan yaradılır, şüar olmayacaq.
İstək: yer kürəsi və təyyarə, əsasən deep blue və forest green, müasir və trend rənglər.
Müştəriyə ən azı 4 paket təqdim ediləcək.

## Seçimlər
- **V monoqram SEÇİLİB** (2026-12-17), final 4-lükdə mütləq qalır.
- **G-qlobus SEÇİLİB** (2026-12-17).
- Seçilmiş loqoların rəngləri DƏYİŞMƏMƏLİDİR (istifadəçinin göstərişi). Qalan 2 loqo fərqli palitralarla olacaq.
- 3-cü yer: **Pasport** (Claude-un öz seçimi, Midnight #14213D / Forest #2F5D50 / Apricot #F29E4C). İstifadəçinin rəyi gözlənilir.
- 4-cü yer üçün seçimlər (v4): A Qanadlı qlobus (Navy/Forest/Gold), B Xəritə pini (Ocean/Emerald/Sky), C Sonsuz marşrut (Indigo/Forest/Lime), D Kompas (Petrol/Pine/Sand). Hamısı rədd edildi: istifadəçi söz əsaslı (tipoqrafik) kreativ loqo istədi.
- 4-cü yer üçün söz loqoları (v5): A i-nöqtəsi qlobus, B Viza möhürü yazı, C S-marşrut, D Ekvator. İstifadəçi B-ni seçdi (Viza möhürü yazı).

## Final 4 (müştəriyə təqdim olunur)
1. V monoqram  2. G-qlobus  3. Pasport  4. Viza möhürü yazı
- PDF təqdimat: `VISGLOBAL-loqo-teqdimati.pdf` (`node presentation.js`), 7 səhifə.
- v2-də rədd edilib: Açar dəliyi, Origami.
- Rədd edilib (v1): Orbit, Viza möhürü, GLOBAL wordmark.

## Fayllar
- `build.js`: bütün konseptlər burada SVG kimi yazılıb. `node build.js` → `previews-v5/`, `SET=v4 node build.js` → `previews-v4/`, `SET=v3 node build.js` → `previews-v3/`, `SET=v2 node build.js` → `previews-v2/`, `SET=v1 node build.js` → `previews/`.
- Şrift: Inter (mühitdə Google Fonts yüklənmədi). Final versiyada daha xarakterli şrift seçmək olar.

## MÜŞTƏRİ SEÇDİ: V monoqram (2026-12-21)
- Final paket: `final/VISGLOBAL-loqo.zip` (SVG, PDF, PNG, sosial media, brend təlimatı, OXU-MENI.txt).
- Yenidən qurmaq: `cd final && python3 make_svgs.py && node finalize.js && node guide.js` (lazımdır: `pip install fonttools uharfbuzz`).
- Yazı Inter Display Bold ilə əyrilərə çevrilib (HarfBuzz kerninqi, -0.02em tracking).
