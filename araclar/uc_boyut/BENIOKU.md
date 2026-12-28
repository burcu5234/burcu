# Üç boyutlu yıl özeti sahneleri
Kurulum (bir kez, geçici klasörde): `uv venv --python 3.13 b3 && uv pip install --python b3/bin/python bpy fonttools brotli`
1. `b3/bin/python font_hazirla.py poppins.ttf`
2. Türkiye sınırı: npm `world-atlas` 10m + `topojson-client`; id 792 çokgenlerinin dış halkaları `[[[boylam, enlem], ...], ...]` olarak `tr.json`.
3. `icerikler/2026-12-28-yil-ozeti/veri.json` içinde `deger` ve `kaynak` doldurulur.
4. `b3/bin/python sahne.py VERI.json ICERIK/3B poppins.ttf tr.json` (deneme için `--taslak`, tek kare için `--kareler 2`)
5. `python3 ICERIK/uret.py` ve `node araclar/render.js ICERIK/tasarim.html`
