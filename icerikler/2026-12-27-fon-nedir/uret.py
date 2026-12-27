# Kullanım: python3 icerikler/2026-12-27-fon-nedir/uret.py (tasarim.html üretir)
import math,os
css='''.baslik{margin-top:50px;position:relative;z-index:4}.govde{margin-top:24px;position:relative;z-index:4;text-wrap:pretty}
.d{position:absolute;border-radius:50%;display:grid;place-items:center;text-align:center;line-height:1.2;font-weight:600}
.buyuk{border:5px solid var(--gold);background:rgba(196,156,86,.09)}
.a{background:#C49C56;color:#1B1612}.b{background:#35251D;color:#FAF3E9}.c{background:#E3D3B6;color:#35251D}.e{background:#6B5545;color:#FAF3E9}
.not{position:absolute;left:84px;right:84px;bottom:76px;font-size:32px;line-height:1.45;z-index:4}.not b{font-weight:600}
.kare .yasal{position:absolute;left:84px;right:84px;bottom:66px}
.tem{position:absolute;left:84px;right:84px;bottom:66px;font-size:24px;opacity:.72}
.not{bottom:124px}.k2not{bottom:76px}
table{position:absolute;left:84px;top:440px;width:912px;border-collapse:collapse}td{border-top:2px solid rgba(129,99,55,.35);padding:24px 0;vertical-align:top;font-size:31px;line-height:1.4}
td:first-child{width:300px;font-size:38px;font-weight:700;line-height:1.2;padding-right:24px}td small{display:block;font-size:25px;color:#816337;font-weight:600;margin-bottom:2px}td div+div{margin-top:8px}'''
def d(x,y,r,c,t='',fs=30): return f'<div class="d {c}" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;font-size:{fs}px">{t}</div>'
def pts(cx,cy,R,n):
    return [(cx+R*math.sqrt((i+.5)/n)*math.cos(i*2.39996),cy+R*math.sqrt((i+.5)/n)*math.sin(i*2.39996)) for i in range(n)]
def noktalar(cx,cy,R,n,r,renk='aceb',bos=0): return ''.join(d(x,y,r,renk[i%len(renk)]) for i,(x,y) in enumerate(pts(cx,cy,R,n)) if math.hypot(x-cx,y-cy)>bos)
def kare(n,acik,h,p,ic,fs=78):
    return f'<section class="kare{" acik" if acik else ""}"><div class="ust"><div class="logo"></div><div class="sayac">{n}/6</div></div><h2 class="baslik" style="font-size:{fs}px">{h}</h2>'+(f'<p class="govde">{p}</p>' if p else '')+ic+'</section>'
TEM='<p class="tem">Temsilî gösterimdir, portföy oranlarını göstermez.</p>'
ic=lambda bs:d(540,770,290,'buyuk')+''.join(d(b[0],b[1]-20,*b[2:]) for b in bs)+TEM
K=[
kare(1,0,'Herkes fon konuşuyor. <em>Fon tam olarak ne?</em>','',d(540,1010,440,'buyuk')+noktalar(540,1010,395,58,34,'ace'),88),
kare(2,1,'Fon, birçok kişinin <em>ortak havuzudur</em>','Herkesin parası tek havuzda toplanır. Havuzu portföy yöneticileri yönetir. Siz de koyduğunuz tutar oranında pay sahibi olursunuz.',
 d(540,870,262,'buyuk')+noktalar(540,870,222,40,24,'bce',34)+d(540,870,24,'a')+'<div style="position:absolute;left:564px;top:868px;width:290px;height:4px;background:#816337;z-index:2"></div><div style="position:absolute;left:866px;top:830px;font-size:32px;font-weight:700;line-height:1.25;color:#816337">Sizin<br>payınız</div>'+'<p class="not" style="bottom:84px">Havuzun değeri artabilir de azalabilir de. <b>Fonları ayıran şey, bu paranın nereye yatırıldığıdır.</b></p>'),
kare(3,0,'Para piyasası fonunun <em>içinde ne var?</em>','',ic([(418,735,126,'c','Ters repo',34),(666,735,110,'a','Mevduat',30),(540,935,112,'e','Kısa vadeli<br>bono ve tahvil',26)])
 +'<p class="not">Hepsi kısa vadeli. Ters repo, menkul kıymet karşılığında borç vermektir. <b>Getiriyi en çok faizler etkiler. Getiri garanti değildir, fonun değeri düşebilir.</b></p>',74),
kare(4,1,'Altın fonunun <em>içinde ne var?</em>','',ic([(465,745,180,'a','Altın',52),(700,905,90,'b','Altına dayalı<br>araçlar',24)])
 +'<p class="not">Fiziki altın değil, fon payı alırsınız. <b>Fonun değeri altın yükselirse artabilir, düşerse azalabilir.</b></p>'),
kare(5,0,'Katılım fonunun <em>içinde ne var?</em>','',TEM+d(540,775,265,'buyuk')+d(428,690,102,'a','Kira<br>sertifikası',29)+d(645,690,92,'e','Katılma<br>hesabı',28)+d(446,890,86,'e','Uygun<br>hisseler',27)+d(640,885,96,'c','Altın',34)
 +'<p class="not" style="font-size:31px">Katılım finans ilkelerine uygun varlıklar. <b>Faize dayalı araç bulunmaz.</b> Para piyasası fonunun da altın fonunun da katılım türü olabilir.</p>'),
kare(6,1,'Üç fon türü, <em>içinde ne var?</em>','','<table>'+''.join(f'<tr><td>{a}</td><td><div><small>İçinde ne var?</small>{b}</div><div><small>Değerini ne etkiler?</small>{c}</div></td></tr>' for a,b,c in [
 ('Para piyasası fonu','Ters repo, mevduat, kısa vadeli bono','En çok faizler'),
 ('Altın fonu','Altın ve altına dayalı araçlar','En çok altının TL fiyatı'),
 ('Katılım fonu','Faize dayalı olmayan araçlar','İçindeki varlığa göre değişir')])+'</table><p class="yasal">Görsellerdeki büyüklükler temsilîdir, portföy oranını göstermez. Fonun içeriği için KAP’taki izahnamesine ve yatırımcı bilgi formuna bakın. Fonların değeri düşebilir. Yatırım tavsiyesi değildir.</p>')]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tasarim.html'),'w').write('<!doctype html><html lang="tr"><meta charset="utf-8"><title>Fon nedir</title><link rel="stylesheet" href="../../sablonlar/marka.css"><style>'+css+'</style><body>\n'+'\n'.join(K)+'\n</body></html>')
