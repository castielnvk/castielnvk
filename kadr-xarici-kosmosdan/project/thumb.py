import sys; sys.path.append('/workspace/castielnvk/kadr-xarici/template')
from render import *
import cover as C
f=azv('az2026',47.62,39.0,6.3)*1.1+azl(47.62,39.0,6.3)*np.array([.94,.80,.54],np.float32)*.8; g=issv(1.15,1830,1500)
C.cover(f[:1000], g[520:1520], '38 YENİ İL', 'AZƏRBAYCAN', 'KOSMOSDAN', '1988 — 2027', 'cover_n.jpg', '../king/fonts')
