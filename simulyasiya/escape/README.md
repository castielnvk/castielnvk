# Simulyasiya kanalı — "Which country escapes first?"

Dünya auditoriyası üçün, üz və səs tələb etməyən fizika simulyasiyası Reels-ləri (1080×1920, 60 fps).

    python3 escape.py search          # 1..39 seed: yarış müddəti və qalib
    python3 escape.py all --seed 11   # simulyasiya → səs → render → out/escape_seed11.mp4

- Qalibi fizika müəyyən edir; seed yalnız yarışın müddətinə görə seçilir (24–30 s).
- Ölkə siyahısı: `COUNTRIES` (bayraqlar `assets/flags/`, flag-icons, MIT).
- Səslər və melodiya kodla sintez olunur — müəllif hüququ problemi yoxdur.
- Asılılıqlar: `pip install skia-python cairosvg`, `apt-get install libegl1`, ffmpeg, Inter şrifti.

## Nümunələr
| seed | qalib | müddət |
|---|---|---|
| 11 | SPAIN | 23.5 s yarış, 28.1 s video |
