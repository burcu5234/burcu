"""Geçiş sesleri (telifsiz, sıfırdan üretilir). python3 ses.py cikti.wav olaylar.json SURE"""
import numpy as np,sys,wave
R=48000;N=int(float(sys.argv[3])*R);L=np.zeros(N+R);Sg=np.zeros(N+R);g=np.random.default_rng(3)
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
import json
# olaylar.json: [["vus|pop|tik|kalin|can", saniye, güç, yan(-1..1), frekans], ...]
for ad,t,v,p,f in json.load(open(sys.argv[2])):koy({'vus':lambda:vus(f or .55),'pop':lambda:pop(f or 520),'tik':tik,'kalin':lambda:kalin(f or .5),'can':lambda:can(f or 880)}[ad](),t,v,p)
X=np.stack([L,Sg],1)[:N];X=np.tanh(X*1.1);X=X/np.abs(X).max()*.6
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((X*32767).astype('<i2').tobytes());w.close()
