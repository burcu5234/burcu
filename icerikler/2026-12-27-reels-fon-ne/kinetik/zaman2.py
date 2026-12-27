"""python3 zaman2.py [kelimeler.json]  -> zaman2.js + olaylar2.json
kelimeler.json: seslendirmenin kelime başlangıçları [sn, sn, ...]. Verilmezse süreler heceden tahmin edilir (sessiz taslak)."""
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# (sahne, altyazı parçası); sahne adı dolu olan parça yeni sahneyi başlatır
P=[('giris','Fonun ne olduğunu öğrendik.'),('kac','Peki *kaç *çeşidi var?'),('on','Yatırım fonları tebliğinde *on *tür var.'),
('t1','*Para *piyasası *fonu,'),('','vadesinin dolmasına az kalmış'),('','araçlara yatırır.'),
('t2','*Borçlanma *araçları *fonu,'),('','ağırlıkla tahvil ve bono'),('','gibi araçlara.'),
('t3','*Hisse *senedi *fonu,'),('','ağırlıkla şirketlerin hisselerine.'),
('t4','*Kıymetli *madenler *fonu,'),('','ağırlıkla altın ve gümüş'),('','gibi madenlere.'),('ornek','*Altın *fonu buna bir örnek.'),
('t5','*Fon *sepeti *fonu,'),('','ağırlıkla başka fonlara.'),
('t6','*Katılım *fonunda faize dayalı'),('','araç bulunmaz.'),
('t7','*Değişken *fon, bu kalıplardan'),('','birine girmez.'),('dagilim','Dağılımı değişebilir.'),
('t8','*Serbest *fon, yalnızca'),('nitelik','nitelikli yatırımcılara satılır.'),
('t9','*Garantili *fonda, vadede ödenecek'),('','tutar baştan belirlenir.'),('eksik','Fon bunu karşılayamazsa'),('garantor','eksiğini garantör tamamlar.'),('tamami','Bu tutar, yatırılan paranın'),('','tamamı olmayabilir.'),
('t10','*Koruma *amaçlı *fonda ise'),('','belirlenen tutarı ödemek'),('hedef','yalnızca hedeftir, *garanti *değildir.'),
('ayri','Borsa yatırım fonları, gayrimenkul'),('','ve girişim sermayesi fonları ise'),('','ayrı kurallara tabi.'),
('hepsi','Her birinin *riski *farklı.'),('deger','Değeri artabilir de düşebilir de.'),
('sonraki','Bir sonraki videoda'),('','*para *piyasası *fonunu anlatalım.')]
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
E=[['vus',max(0,z[k]-.12),.42,0,0] for k in['kac','on','ayri','hepsi','sonraki']+['t%d'%i for i in range(1,11)]]
E+=[['kalin',.05,.3,0,.4],['kalin',z['kac']+.25,.3,0,.4],['kalin',z['on']+.9,.45,0,.5],['can',z['on']+.95,.12,0,660]]
E+=[['pop',z[k]+.05,.26,0,f] for k,f in(('ornek',560),('dagilim',480),('nitelik',520),('eksik',420),('garantor',600),('tamami',480),('hedef',440),('deger',520))]
E+=[['tik',z['hepsi']+.1+i*.06,.2,(i%5-2)*.15,0] for i in range(10)]+[['kalin',kap+.05,.5,0,.7],['can',kap+.2,.14,0,660]]
json.dump(E,open('olaylar2.json','w'));print('sure',sure,'kelime',len(W))
