"""Geçiş sesleri (telifsiz, sıfırdan üretilir). python3 ses.py cikti.wav"""
import numpy as np,sys,wave
R=48000;N=36*R;L=np.zeros(N+R);Sg=np.zeros(N+R);g=np.random.default_rng(3)
def koy(x,t,v=1,p=0):
    i=int(t*R);n=min(len(x),len(L)-i);L[i:i+n]+=x[:n]*v*(1-max(0,p));Sg[i:i+n]+=x[:n]*v*(1+min(0,p))
def vus(d=.5):  # yumuşak süpürme
    n=int(d*R);u=np.linspace(0,1,n);w=g.normal(size=n);o=np.zeros(n);a=b=0
    fc=300+2600*np.sin(np.pi*u)**2;k=1-np.exp(-2*np.pi*fc/R)
    for i in range(n):a+=k[i]*(w[i]-a);b+=k[i]*(a-b);o[i]=b
    o-=np.convolve(o,np.ones(200)/200,'same');return o*np.sin(np.pi*u)**1.6*1.3
def pop(f=520,d=.12):u=np.arange(int(d*R))/R;return np.sin(2*np.pi*(f*u+f*.012*(1-np.exp(-u*60))))*np.exp(-u*38)*np.minimum(1,u*900)
def tik():u=np.arange(int(.03*R))/R;return (g.normal(size=len(u))*.5+np.sin(2*np.pi*2100*u))*np.exp(-u*260)*.5
def kalin(d=.7):u=np.arange(int(d*R))/R;return np.sin(2*np.pi*(46*u+5*(1-np.exp(-u*18))))*np.exp(-u*6)*np.minimum(1,u*400)
def can(f=880,d=1.4):u=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*f*m*u)*np.exp(-u*(3+2*m))/m**1.5 for m in(1,2,3))*np.minimum(1,u*500)*.5
W=vus(.55)
for t in(2.7,5.4,8.85,11.35,16.55,21.95,26.85):koy(W,t,.5)
for t in(0,.32,.95,3.5,27.5,27.9):koy(kalin(.4),t,.32);
for t in(3.5,):koy(can(660),t,.13)
koy(can(990,.9),6.2,.14)
for i in range(24):koy(tik(),7.15+i*1.3/24,.16+.05*g.random(),g.random()*.4-.2)
for i in range(12):koy(pop(420+i*22),9+i*.045,.17,(i%4-1.5)*.3)
for i in range(30):koy(pop(360+(i*7%12)*30,.08),12.35+i*.055,.13,((i*5)%7-3)*.13)
for t,f in((15.1,560),(17.5,480),(19.9,600),(20.4,540),(22.8,620),(24.85,380),(29.9,520),(33.1,560)):koy(pop(f),t,.3)
for i in range(4):koy(vus(.25),28.9+i*.14,.3,(i-1.5)*.3)
koy(vus(.8),31.2,.7);koy(kalin(),31.75,.6);koy(can(660,2),31.95,.16);koy(can(990,2),32.15,.1)
X=np.stack([L,Sg],1)[:N];X=np.tanh(X*1.1);X=X/np.abs(X).max()*.6
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((X*32767).astype('<i2').tobytes());w.close()
