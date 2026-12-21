# Ünvan story + highlight cover

- `../posts/story-unvan.mp4`: 1080×1920, 9.5 s. Kamera bütün Bakıdan Çinar Park Biznes Mərkəzinə enir, pin düşür,
  bina nanə rəngində qalxır, ünvan kartı çıxır.
- `../posts/highlight-unvan.png`: "Ünvan" highlight cover (Instagram mərkəzdəki dairəni göstərir).

Yer: OpenStreetMap node 9395237682 "Çinar Park Biznes" (40.4150992, 49.8572606), Ziya Bünyadov prospekti,
Nərimanov rayonu. Bina vurğusu bu nöqtənin altındakı bina konturudur. Ofisin dəqiq binası müştəri ilə yoxlanmalıdır.

Xəritə: OpenFreeMap vektor tayl-ları (OpenMapTiles sxemi, OSM məlumatı), öz rəng üslubumuz, MapLibre GL ilə
render. Videoda "© OpenStreetMap contributors · OpenFreeMap" qeydi saxlanmalıdır (ODbL tələbi).
Səs: ../reel-stok/audio (Pixabay musiqi, Envato effektləri).

```
npm install                    # maplibre-gl
node render.js --stills        # yoxlama kadrları (internet lazımdır: tile-lar)
node render.js                 # video-silent.mp4
python3 mix.py                 # mix.wav
# master: -14 LUFS sabit gain + limiter (bax ../reel-stok/master.sh), çıxış ../posts/story-unvan.mp4
node cover.js                  # highlight cover
```
