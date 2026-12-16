# Sung lyrics with approximate line starts (seconds), checked against whisper on the vocal stem.
V1 = ['Yenə qulağımda şəhərin səsi,', 'Zənglərinə dedim mən bəsdir.', 'Minlər içində gəzirəm tənha.', 'Qəmli gəldi eşqimin son fəsli.']
CH = ['Fincanda soyuyur qəhvə,', 'Vaxt əriyir şam kimi.', 'Sən vermisən yol səhvə,', 'Qırıldı eşq sap kimi.', 'Sən məni burax rahat,', 'Sən dərin-dərin nəfəs al.', 'İndi bilirsən: eşqsiz həyat', 'Boş fincana dönür dərhal.']
V2 = ['Məni eşq xumarı etmiş dəli,', 'İndi ömrüm olub çox fərqli.', 'Minlər içində gəzirəm tənha.', 'Qəmli gəldi eşqimin son fəsli.']
HOOK = ['İndi bilirsən'] * 3
plan = [
  ('v1', V1, [19.3, 24.4, 29.8, 33.5]),
  ('v1b', V1, [38.0, 42.2, 47.4, 51.3]),
  ('ch', CH, [55.8, 60.0, 64.4, 69.0, 72.8, 77.3, 82.7, 87.0]),
  ('hook', HOOK, [93.3, 96.9, 101.8]),
  ('v2', V2, [126.0, 131.0, 135.5, 140.0]),
  ('ch2', CH, [144.6, 149.9, 153.3, 158.8, 162.8, 166.3, 171.5, 175.8]),
  ('hook2', HOOK, [186.6, 189.2, 192.4]),
]
