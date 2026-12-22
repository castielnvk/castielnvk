# VISGLOBAL blank və vizit kart

| Fayl | Nə üçündür | Necə redaktə olunur |
|---|---|---|
| `out/VISGLOBAL-blank-A.docx` | A4 blank, klassik (loqo yuxarıda, qradiyent xətt, küncdə qlobus) | Word / Google Docs. Başlıq və altlıq: yuxarı/aşağı hissəyə iki dəfə klik |
| `out/VISGLOBAL-blank-B.docx` | A4 blank, solda brend zolağı, Tarix/Nömrə sahəsi | eyni |
| `out/VISGLOBAL-vizitka-A.pptx` | Vizit kart: tünd ön üz, ağ arxa üz | PowerPoint / Keynote / Google Slides. 1-ci slayd ön, 2-ci arxa üz |
| `out/VISGLOBAL-vizitka-B.pptx` | Vizit kart: açıq ön üz, tünd arxa üz | eyni |
| `out/*.pdf` | Çap üçün hazır PDF | |

Vizit kart ölçüsü 90 × 50 mm, hər tərəfdən 3 mm bleed (slayd 96 × 56 mm). Mətn kəsik xəttindən ən azı 6 mm içəridədir.

Şrift: **Inter**, Word və PowerPoint fayllarının içinə yerləşdirilib (`fonts.py`), quraşdırmaq lazım deyil. Ehtiyat üçün TTF faylları `out/srift/` qovluğundadır (SIL Open Font License, pulsuz).

Doldurulmalı sahələr: telefon (`+994 __ ___ __ __`), e-poçt, ad soyad, vəzifə.

Yenidən qurmaq: `node assets.js && node blank.js && python3 vizitka.py && python3 fonts.py`
