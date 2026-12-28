"""python3 zaman2.py [kelimeler.json]  -> zaman2.js + olaylar2.json
kelimeler.json: seslendirmenin kelime başlangıçları [sn, sn, ...]. Verilmezse süreler heceden tahmin edilir (sessiz taslak)."""
import json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# (sahne, altyazı parçası); sahne adı dolu olan parça yeni sahneyi başlatır
P=[('giris','*Altın *fonu,'),('g2','*hisse *senedi *fonu,'),('g3','*katılım *fonu...'),('hepsi','Hepsi fon ama'),('degil','hepsi aynı *değil.'),
('fark','Aralarındaki fark, çoğunlukla'),('icinde','*içinde *ne *olduğu.'),
('t1','Ağırlıkla altın yer alıyorsa,'),('n1','*altın *fonu.'),
('t2','Şirketlerin hisseleri yer alıyorsa,'),('n2','*hisse *senedi *fonu.'),
('t3','Tahvil ve bono gibi araçlar'),('','yer alıyorsa,'),('n3','*borçlanma *araçları *fonu.'),
('t4','Vadesine kısa süre kalmış'),('arac','mevduat, bono gibi araçlar'),('','yer alıyorsa,'),('n4','*para *piyasası *fonu.'),
('t5','Faize dayalı araçlara'),('','yer verilmiyorsa,'),('n5','*katılım *fonu.'),('ak','*Altın *katılım *fonu da'),('','bunlardan biri.'),
('t6','Farklı fonları'),('','bir araya getiriyorsa'),('n6','*fon *sepeti,'),
('t7','bu türlerin dışında kalıyorsa'),('n7','*değişken *fon.'),
('t8','*Serbest *fonlar ise yalnızca'),('nitelik','nitelikli yatırımcılara yönelik.'),
('yani','Yani bir fonun adı, çoğu zaman'),('adi','*içinde *ne *olduğunu da anlatıyor.'),('degis','İçindekiler değiştikçe'),('risk','*riski de değişiyor.'),
('ayri','Bu yüzden fonları *ayrı *ayrı'),('','ele almak istedik.'),('sonraki','Bir sonraki videoda'),('pp','*para *piyasası *fonlarıyla başlıyoruz.')]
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
E=[['vus',max(0,z[k]-.12),.42,0,0] for k in['hepsi','fark','yani','ayri','sonraki']+['t%d'%i for i in range(1,9)]]
E+=[['kalin',z[k]+.03,.38,0,.45] for k in('giris','g2','g3','degil')]+[['can',z['degil']+.3,.12,0,660]]
E+=[['pop',z['n%d'%i]+.05,.28,0,500+i*25] for i in range(1,8)]+[['pop',z[k]+.05,.26,0,f] for k,f in(('ak',640),('nitelik',520),('risk',440))]
E+=[['pop',z['fark']+.6+i*.42,.2,0,440+i*50] for i in range(4)]+[['tik',z['yani']+.05+i*.05,.2,(i%5-2)*.15,0] for i in range(8)]+[['tik',z['adi']+.1+i*.06,.2,(i%2-.5)*.4,0] for i in range(8)]+[['kalin',kap+.05,.5,0,.7],['can',kap+.2,.14,0,660]]
json.dump(E,open('olaylar2.json','w'));print('sure',sure,'kelime',len(W))
