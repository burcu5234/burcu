"""marka/fontlar içindeki Poppins'i Blender'ın okuyacağı TTF'e çevirir.
Kullanım: python font_hazirla.py CIKTI.ttf
"2" harfinin sol altındaki 3 birimlik geri dönüş, kalınlaştırınca diken çıkarıyor; yalnızca o nokta düzeltilir."""
import os, sys
from fontTools.ttLib import TTFont
f = TTFont(os.path.join(os.path.dirname(__file__), '../../marka/fontlar/poppins-latin-700-normal.woff2')); f.flavor = None
k = f['glyf'][f.getBestCmap()[ord('2')]].coordinates
for i, p in enumerate(k):
    if tuple(p) == (73, 164): k[i] = (55, 150)
f.save(sys.argv[1])
