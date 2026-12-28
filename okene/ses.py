import numpy as np,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;D=62.8;N=int(SR*D);rg=np.random.default_rng(4);O=os.environ['OUT']
EK=[(6.9,.35),(37.5,.8),(45.25,.9),(50.78,.5),(55.75,.45)]
m=lambda t:t+sum(d for a,d in EK if t>=a)
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','anlatim.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
v=np.zeros(N);k=[0]+[a for a,_ in EK]+[len(raw)/SR]
for p,q in zip(k,k[1:]):
    x=raw[int(p*SR):int(q*SR)].copy();f=240;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(m(p)*SR);v[i:i+len(x)]+=x[:N-i]
v*=.8/np.abs(v).max()
T=np.arange(N)/SR
F=lambda x,lo=None,hi=None:sosfilt(butter(2,[lo,hi] if lo and hi else (lo or hi),'band' if lo and hi else('high' if lo else 'low'),fs=SR,output='sos'),x)
def env(*pts):return np.interp(T,[p[0] for p in pts],[p[1] for p in pts])
n=lambda:rg.standard_normal(N)
nm=lambda x:x/np.abs(x).max()
B=np.zeros((N,2))
def ek(x,g=1,pan=0):B[:,0]+=x*g*(1-max(0,pan));B[:,1]+=x*g*(1+min(0,pan))
def at(t0,x,g=1,pan=0):
    i=int(t0*SR)
    if i>=N:return
    x=x[:N-i];B[i:i+len(x),0]+=x*g*(1-max(0,pan));B[i:i+len(x),1]+=x*g*(1+min(0,pan))
z=dict(alt=m(6.95),ic=m(14.05),bat=m(18.52),kes=m(21.85),kola=m(27.82),kar=m(34.25),el=m(39.8),cik=m(45.24)+.8,kiyi=m(50.8),isk=m(54.0),su=m(57.17)+.35)
# su altı uğultusu
ug=env((0,.9),(z['alt']-.1,.9),(z['alt'],.1),(z['ic'],.25),(z['bat'],1),(z['kar']-.3,.7),(z['kar']+.4,.22),(m(37.4),.16),(m(37.6)-.0,.0),(m(38.9),.0),(m(39.4),.4),(z['el'],.8),(z['kiyi']-.6,.7),(z['kiyi'],0),(z['su']-.02,0),(z['su'],1),(D-.3,.6),(D,0))
ek(nm(F(n(),40,190))*ug,.16);ek(nm(F(n(),30,120))*ug,.1,.4)
# dron müzik: alçak, minör
dr=np.zeros(N)
for f,g in[(55,1),(82.4,.5),(110.3,.35),(130.8,.22),(164.8,.12)]:dr+=g*np.sin(2*np.pi*f*T+.8*np.sin(2*np.pi*.11*T+f))*(.7+.3*np.sin(2*np.pi*.07*T+f))
ek(nm(dr)*env((0,.4),(4,.7),(z['alt'],.7),(z['ic'],1),(z['kes'],.7),(z['kar'],.55),(m(37.4),.3),(m(37.6),0),(m(39.0),0),(z['el'],.6),(m(44.4),1),(z['cik'],.5),(m(48.3),.25),(m(48.6),0),(z['kiyi'],0),(z['kiyi']+1,.3),(D-2,.5),(D,0)),.12)
# sıcak akor: kurtuluş ve dönüş
def akor(fs,t0,dur,g):
    t=np.arange(int(dur*SR))/SR;x=sum(np.sin(2*np.pi*f*t+i)+.35*np.sin(4*np.pi*f*t) for i,f in enumerate(fs));e=np.minimum(t/1.4,1)*np.minimum((dur-t)/1.6,1);at(t0,F(np.r_[x*e,np.zeros(9)],hi=1400)/len(fs),g)
akor([110,164.8,220,261.6],m(44.4),5.2,.07);akor([87.3,130.8,220,261.6],z['kiyi']+.3,4.2,.05);akor([98,146.8,246.9,293.7],m(54.0)-.4,3.4,.06);akor([110,164.8,277.2,329.6],z['su']-.5,D-z['su']+.5,.085)
# fırtına
dn=nm(F(n(),120,900))*(.55+.45*np.sin(2*np.pi*.33*T)**2)+.35*nm(F(n(),2500,7000));ek(dn*env((z['alt']-.05,0),(z['alt']+.1,.8),(m(12.5),1),(z['ic']-.1,1.1),(z['ic']+.1,.25),(z['bat'],.12),(z['bat']+.4,0)),.15)
def patla(t0,lo,hi,dk,g,pan=0):
    t=np.arange(int(dk*4*SR))/SR;at(t0,nm(F(rg.standard_normal(len(t)),lo,hi))*np.exp(-t/dk)*np.minimum(t/.01,1),g,pan)
patla(m(12.75),40,300,.9,.34);patla(m(13.4),80,1400,.6,.3);patla(z['ic'],50,500,.4,.28)
# metal gıcırtı
def gic(t0,dur,f0,g,pan=0):
    t=np.arange(int(dur*SR))/SR;f=f0*(1+.18*np.sin(2*np.pi*.6*t+1)+.03*np.sin(2*np.pi*7*t));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*h)/h for h in(1,2.76,4.1,5.4))*(.5+.5*np.sign(np.sin(2*np.pi*23*t+3*np.sin(5*t)))*.6)*np.sin(np.pi*t/dur)**1.5
    y=fftconvolve(x,rg.standard_normal(int(1.4*SR))*np.exp(-np.arange(int(1.4*SR))/SR/.35));at(t0,nm(F(y,80,1500)),g,pan)
gic(1.4,2.2,96,.06,.3);gic(m(12.9),2.0,130,.12,-.2);gic(z['bat']+.2,2.8,82,.12,.2);gic(z['kes']+1.2,2.0,70,.06,-.4);gic(m(35.0),2.0,66,.05,.4)
for i,q in enumerate([14.5,15.1,15.8,16.6,17.3,18.0]):patla(m(q),200,2600,.05,.13,(-1)**i*.5)
# regülatör nefesi
def nefes(t0,al,ver,g,pan=0):
    t=np.arange(int(al*SR))/SR;at(t0,nm(F(rg.standard_normal(len(t)),700,3200))*np.sin(np.pi*t/al)**.8,g*.55,pan)
    t=np.arange(int(ver*SR))/SR;x=nm(F(rg.standard_normal(len(t)),110,900))*(.55+.45*np.sin(2*np.pi*(13+4*np.sin(3*t))*t))*np.sin(np.pi*t/ver)**.7;at(t0+al+.15,x,g,pan)
for q in(.15,2.65):nefes(q,1.0,1.2,.13)
nefes(z['el']+.2,.9,1.2,.08,.5);nefes(m(43.0),.9,1.1,.1,.4);nefes(z['su']+1.2,1.0,1.1,.12)
# insan nefesi (hava cebi), giderek ağır
def ins(t0,d,g):
    t=np.arange(int(d*SR))/SR;at(t0,nm(F(rg.standard_normal(len(t)),350,1500))*np.sin(np.pi*t/d)**1.6,g)
q=z['kola']+.1;i=0
while q<m(37.0):ins(q,.85+i*.05,.05);ins(q+1.1+i*.06,1.1+i*.07,.065);q+=2.7+i*.16;i+=1
# damla
def damla(t0,f,g,pan):
    t=np.arange(int(.5*SR))/SR;x=np.sin(2*np.pi*(f*t+f*.9*t*t))*np.exp(-t/.045);y=np.r_[x,np.zeros(SR)];y+=np.roll(y,int(.11*SR))*.35+np.roll(y,int(.23*SR))*.18;at(t0,y,g,pan)
for i,q in enumerate([22.6,24.2,25.7,27.0,28.7,30.2,32.2,34.3,36.0,37.35]):damla(m(q),620+rg.random()*500,.075,(-1)**i*.5)
# kalp
def kalp(t0,g):
    t=np.arange(int(.4*SR))/SR;b=np.sin(2*np.pi*(62*t-40*t*t))*np.exp(-t/.09);at(t0,b,g);at(t0+.27,b,g*.7)
for q in(40.1,41.2,42.3):kalp(m(q),.22)
kalp(m(44.45),.42)
patla(m(44.42),60,700,.12,.22)
# ışık çanı
def can(t0,f,g,pan=0):
    t=np.arange(int(2.6*SR))/SR;at(t0,(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t/.7)*np.minimum(t/.02,1),g,pan)
can(m(39.03),659,.05)
# on bir ışık sönerken
for i in range(11):can(m(48.4)+.45+i*.17,440*2**(-[0,2,4,5,7,9,10,12,14,16,17][i]/12),.02,(-1)**i*.4)
# kıyı
kd=nm(F(n(),200,2400))*(.25+.75*np.sin(2*np.pi*.17*(T-z['kiyi'])+.3)**2);ek(kd*env((z['kiyi']-.1,0),(z['kiyi']+.6,1),(z['su']-.05,.8),(z['su'],0)),.07)
# dalış
patla(z['su'],90,2600,.35,.42);patla(z['su']+.05,300,1200,.7,.16)
t=np.arange(int(1.6*SR))/SR;at(z['su']+.1,nm(F(rg.standard_normal(len(t)),250,1100))*(.5+.5*np.sin(2*np.pi*17*t))*np.exp(-t/.6),.13)
# karışım: anlatımda ortam kısılır
e=np.sqrt(F(v**2,hi=4).clip(0));duck=1-.45*np.clip(e/.08,0,1)
M=B*duck[:,None]+v[:,None];M[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None];M=np.tanh(M*1.05)
wavfile.write(O+'/mix.wav',SR,(M/np.abs(M).max()*.95*32767).astype(np.int16))
