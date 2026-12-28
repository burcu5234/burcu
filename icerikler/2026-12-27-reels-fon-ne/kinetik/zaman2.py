"""python3 zaman2.py [kelimeler.json]  -> zaman2.js + olaylar2.json
kelimeler.json: seslendirmenin kelime başlangıçları [sn, sn, ...]. Verilmezse süreler heceden tahmin edilir (sessiz taslak)."""
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# (sahne, altyazı parçası); sahne adı dolu olan parça yeni sahneyi başlatır
P=[('giris','Bunların *hepsi *fon.'),('ama','Ama *içleri aynı değil.'),('bas','Baştan alalım.'),
('biri','Biri “fon aldım” dediğinde'),('ilk','ilk soru şu:'),('hangi','*Hangi *fon?'),
('t1','*Para *piyasası *fonu,'),('','vadesinin dolmasına az kalmış'),('','araçlara yatırır.'),
('t2','*Borçlanma *araçları *fonu,'),('','ağırlıkla tahvil ve bono'),('','gibi araçlara.'),
('t3','*Hisse *senedi *fonu,'),('','ağırlıkla şirketlerin hisselerine.'),
('t4','*Kıymetli *madenler *fonu,'),('','ağırlıkla altın ve gümüş'),('','gibi madenlere.'),('ornek','*Altın *fonu buna bir örnek.'),
('t5','*Fon *sepeti *fonu,'),('','ağırlıkla başka fonlara.'),
('t6','*Katılım *fonunda faize dayalı'),('','araç bulunmaz.'),
('t7','*Değişken *fon, bu kalıplardan'),('','birine girmez.'),('dagilim','Dağılımı değişebilir.'),
('t8','*Serbest *fon, yalnızca'),('nitelik','nitelikli yatırımcılara satılır.'),
('yani','Yani fonun *çeşidi değişince,'),('','havuzun *içi de değişiyor.'),('risk','*Riski de.'),
('deger','Değeri artabilir de düşebilir de.'),
('soru','Peki *para *piyasası *fonunun'),('ne','içinde *ne *var?'),('sonraki','Onu da *bir *sonraki *videoda anlatalım.')]
W=[w for _,p in P for w in p.split()]
if len(sys.argv)>1:
    b=[round(x+.1,3) for x in json.load(open(sys.argv[1]))];assert len(b)==len(W),(len(b),len(W));son=b[-1]+.8
else:
    t=.1;b=[]
    for w in W:
        b.append(round(t,3));t+=.06+.118*max(1,len(re.findall('[aeıioöuüâî]',w.lower())))+(.36 if w[-1] in'.?' else .16 if w[-1]==',' else 0)
    son=t
A=[];z={};k=0
for ad,p in P:
    n=len(p.split());A.append([p,b[k:k+n]])
    if ad:z[ad]=round(b[k]-.05,3)
    k+=n
kap=round(son+.9,2);z['kap']=kap;sure=round(kap+2.4,2)
open('zaman2.js','w').write('// zaman2.py üretir, elle değiştirme\nconst SURE=%s,SON=%s,Z=%s,ALTYAZI=%s;\n'%(sure,round(son+.1,2),json.dumps(z),json.dumps(A,ensure_ascii=False)))
E=[['vus',max(0,z[k]-.12),.42,0,0] for k in['biri','yani','risk','soru']+['t%d'%i for i in range(1,9)]]
E+=[['kalin',0,.4,0,.5],['vus',z['bas']-.1,.6,0,.7],['pop',z['biri']+.15,.3,-.2,620],['kalin',z['hangi']+.05,.45,0,.5],['can',z['hangi']+.1,.12,0,660]]+[['tik',z['ama']+.1+i*.06,.2,(i%2-.5)*.4,0] for i in range(8)]+[['tik',z['bas']+i*.05,.22,.3-i*.08,0] for i in range(8)]+[['kalin',z['ne']+.1,.45,0,.5],['can',z['ne']+.15,.12,0,660]]
E+=[['pop',z[k]+.05,.26,0,f] for k,f in(('ornek',560),('dagilim',480),('nitelik',520),('deger',520),('sonraki',600))]
E+=[['pop',z['yani']+.35+i*.55,.2,0,440+i*50] for i in range(5)]+[['tik',z['risk']+.05+i*.05,.2,(i%5-2)*.15,0] for i in range(8)]+[['kalin',kap+.05,.5,0,.7],['can',kap+.2,.14,0,660]]
json.dump(E,open('olaylar2.json','w'));print('sure',sure,'kelime',len(W))
