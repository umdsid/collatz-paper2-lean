# Error control for the conditioned-walk moments of N2: vary the far horizon R and the clipping level.
# Usage: python3 n2_bessel_check.py R CLIP A     e.g.  30000 1e250 80
import numpy as np, math, sys
from scipy.signal import lfilter
g=math.log(3); h=math.log(2); kap=g/h; sig=math.sqrt(g*(g-h))
R=int(sys.argv[1]); CLIP=float(sys.argv[2]); A=int(sys.argv[3]); JM=401; ref=[100,200,400]
Kmax=[int(math.floor(j*kap+1e-12)) for j in range(R+1)]
x=np.ones(Kmax[R]+1); keep={}
for j in range(R-1,-1,-1):
    T=lfilter([0,0.5],[1,-0.5],x[::-1])[::-1]; x=T[:Kmax[j]+1].copy()
    with np.errstate(over='ignore',invalid='ignore'):
        x=x/x[-1]; x=np.minimum(x,CLIP)
    if j<=JM: keep[j]=x.copy()
f=np.zeros(1); f[0]=1.0
for j in range(0,JM+1):
    if j in ref:
        p=f*keep[j]; p/=p.sum(); K=np.arange(len(p)); z=(j*g-h*K)/(sig*math.sqrt(j))
        nxt=keep[j+1]; ea=np.zeros(len(p)); a=np.arange(1,A+1); w=0.5**a
        for i in range(len(p)):
            Kp=i+a; ok=Kp<len(nxt); wv=w[ok]*nxt[Kp[ok]]; ea[i]=(a[ok]*wv).sum()/wv.sum()
        Ea=(p*ea).sum()
        print("R=%d clip=%g A=%d  j=%d  Ez=%.5f Ez2=%.5f  sqrt(j)(E a-kappa)=%.5f"%(R,CLIP,A,j,(p*z).sum(),(p*z*z).sum(),(Ea-kap)*math.sqrt(j)))
    if j<JM:
        Kn=Kmax[j+1]; xx=np.zeros(Kn+1); xx[:len(f)]=f; f=lfilter([0,0.5],[1,-0.5],xx); f/=f.sum()
