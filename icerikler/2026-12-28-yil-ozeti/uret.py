"""veri.json + 3B/*.png → tasarim.html. Rakam elle yazılmaz: veri.json'da 'deger' ve 'kaynak' doldurulur.
Kaynağı olmayan değer kabul edilmez; boş değer 'XX' görünür (TASLAK)."""
import json, os, sys
K = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(os.path.join(K, 'veri.json'), encoding='utf8'))
eksik = [k for k, d in V.items() if d['deger'] is None]
for k, d in V.items():
    if d['deger'] is not None and not d['kaynak']: sys.exit(f'{k}: değer var, kaynak yok')
o = lambda k: '%' + ('XX' if V[k]['deger'] is None else str(V[k]['deger']).replace('.', ','))
n = lambda k, ek='': f"Kaynak: {V[k]['kaynak'] or 'Ahlatcı Portföy verileri, XX.12.2026'}. {ek}".strip()
ornek = '<span class="ornek">Örnek dizilim</span>' if V['ilk_yatirim']['deger'] is None else ''


def koyu(no, k, baslik, metin, ek):
    return f'<section class="kare" style="background-image:url(3B/{no:02d}.png)"><div class="alt"><h2>{baslik}</h2><p>{metin}</p></div><p class="not">{n(k, ek)}</p></section>'


def kart(no, k, baslik, metin, ek, ust=''):
    return f'''<section class="kare acik zemin"><div class="kart"><div class="yan"><span>2026 ÖZETİ</span></div><div class="on"><div class="pencere"><img src="3B/{no:02d}.png">{ust}</div>
<h2>{baslik}</h2><hr><p>{metin}</p><div class="oran">{o(k)}</div></div></div><p class="not">{n(k, ek)}</p></section>'''


satir = ''.join(f"<tr><td>{d['ad']}</td><td>{o(k)}</td></tr>" for k, d in V.items())
html = f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>2026 Özeti</title><link rel="stylesheet" href="../../sablonlar/marka.css"><style>
.kare{{background-size:cover!important;background-position:center!important}}h2{{font-weight:700;letter-spacing:-.015em;line-height:1.15}}
.kapak .logo{{position:absolute;right:84px;bottom:62px;height:92px}}.kapak .logo img{{height:92px}}
.alt{{position:absolute;left:84px;right:84px;top:900px;text-align:center}}.alt h2{{font-size:66px}}.alt p{{font-family:"Playfair Display";font-style:italic;font-weight:500;font-size:42px;line-height:1.34;color:var(--acik-gold);margin-top:20px;text-wrap:balance}}
.not{{position:absolute;left:84px;right:84px;bottom:62px;font-size:24px;line-height:1.45;text-align:center;opacity:.8;text-wrap:balance}}
.zemin{{background:radial-gradient(circle at 28% 12%,#FBF8F2,#EFE6D8 75%)}}
.kart{{position:absolute;left:128px;top:70px;width:824px;height:1080px;transform:rotate(1.6deg)}}
.yan{{position:absolute;right:0;top:44px;bottom:0;width:150px;border-radius:0 34px 34px 0;background:#8A6239;box-shadow:0 34px 60px -20px rgba(53,37,29,.4)}}
.yan span{{position:absolute;right:26px;top:50px;writing-mode:vertical-rl;font-size:30px;font-weight:500;letter-spacing:.2em;color:#FAF3E9}}
.on{{position:absolute;inset:0 84px 0 0;border-radius:150px 0 0 40px;background:linear-gradient(155deg,#5A3C29,#35251D 45%,#231812);color:#FAF3E9;padding:52px 52px 0;box-shadow:0 34px 60px -20px rgba(53,37,29,.45)}}
.pencere{{position:relative;height:530px;border-radius:112px 24px 24px 24px;overflow:hidden}}.pencere img{{width:100%;height:100%;object-fit:cover;display:block}}
.ornek{{position:absolute;right:20px;bottom:18px;font-size:24px;font-weight:500;color:#35251D;background:#F6F2EA;padding:6px 18px;border-radius:30px}}
.on h2{{font-size:52px;margin-top:34px}}.on hr{{border:0;height:3px;background:#C49C56;margin:24px 0 20px}}.on p{{font-size:31px;line-height:1.4;color:#EADCC8}}
.oran{{font-size:196px;font-weight:700;line-height:1;letter-spacing:-.04em;margin-top:20px}}
.son h2{{position:relative;text-align:center;font-size:72px;margin-top:-4px}}.son h2 em{{display:block;font:italic 500 76px/1.15 "Playfair Display";color:var(--koyu-gold);letter-spacing:0}}
.son table{{position:relative;width:100%;border-collapse:collapse;margin-top:34px}}.son td{{border-bottom:2px solid rgba(129,99,55,.35);padding:15px 0;font-size:33px;font-weight:500}}.son td+td{{text-align:right;font-size:50px;font-weight:700;color:var(--koyu-gold);line-height:1}}
</style><body>
<section class="kare acik kapak" style="background-image:url(3B/01.png)"><div class="logo"></div></section>
{koyu(2, 'artis', 'Ailemiz büyüdü', "Yatırımcı sayımızın 2025 sonuna göre artışı. Güveniniz için teşekkür ederiz.", 'Yatırımcı sayısındaki değişimi gösterir, fon getirisi değildir.')}
{kart(3, 'ilk_yatirim', 'Bu yıl tanıştık', "Yatırımcılarımız arasında, aramıza 2026'da katılanların payı", 'Fon getirisi değildir.', ornek)}
{koyu(4, 'yas', '35 yaşın altındakiler', 'Yatırımcılarımız arasındaki payları. Peki siz ilk fonunuzla kaç yaşında tanıştınız?', 'Fon getirisi değildir. Ekrandaki grafik temsilîdir.')}
{kart(5, 'sehir', 'Üç büyük şehrin ötesi', 'İstanbul, Ankara ve İzmir dışında yaşayan yatırımcılarımızın payı', 'Fon getirisi değildir. Haritadaki figürler temsilîdir.')}
{koyu(6, 'egitim', 'Önce kavramlar', "2026'daki paylaşımlarımız içinde finansal kavramları anlattıklarımızın payı.", 'Fon getirisi değildir.')}
<section class="kare acik son" style="background-image:url(3B/07.png)"><h2>2026'dan <em>geriye kalanlar</em></h2><table>{satir}</table><div class="logo" style="position:absolute;right:84px;bottom:186px"></div><p class="not" style="left:610px;bottom:52px;text-align:right;text-wrap:wrap">Kaynak: Ahlatcı Portföy<br>Oranlar fon getirisi değildir.<br>Yatırım tavsiyesi değildir.</p></section>
</body></html>'''
open(os.path.join(K, 'tasarim.html'), 'w', encoding='utf8').write(html)
print('TASLAK, eksik: ' + ', '.join(eksik) if eksik else 'Bütün veriler dolu')
