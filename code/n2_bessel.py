# N2: exact moments of y_j under mu_R (R=60000): E z, E z^2, E z^3 and sqrt(j)(E a_{j+1}-kappa). Heavy (minutes, ~2GB RAM). Usage: python3 n2_bessel.py
import numpy as np, math
from scipy.signal import lfilter
g=math.log(3); h=math.log(2); kap=g/h
sig=math.sqrt(g*(g-h))
R=60000; JM=1001
Kmax=[int(math.floor(j*kap+1e-12)) for j in range(R+1)]
# backward, keep v_j only for j<=JM (rescale to avoid underflow: store logs via scaling constant)
x=np.ones(Kmax[R]+1); logscale=0.0
keep={}
for j in range(R-1,-1,-1):
    T=lfilter([0,0.5],[1,-0.5],x[::-1])[::-1]
    x=T[:Kmax[j]+1].copy()
    with np.errstate(over='ignore',invalid='ignore'):
        sc=x[-1]; x=x/sc; x=np.minimum(x,1e250)
    if j<=JM: keep[j]=x.copy()
# forward masses and exact conditioned law of K_j: p_j(K) ∝ f_j(K) v_j(K)
f=np.zeros(1); f[0]=1.0
ref=[100,200,400,800,1000]
print("Maxwell: Ez=%.4f Ez2=3.0000 Ez3=%.4f ; predicted drift of a: -0.7683/sqrt(j)"%(2*math.sqrt(2/math.pi),8*math.sqrt(2/math.pi)))
for j in range(0,JM+1):
    if j in ref:
        p=f*keep[j]; p/=p.sum()
        K=np.arange(len(p)); H=j*g-h*K; z=H/(sig*math.sqrt(j))
        # exact E[a_{j+1}]: kernel prob 2^-a v_{j+1}(K')/ sum
        nxt=keep[j+1]; Ea=0.0
        # compute via arrays: for each K, sum_{a} a 2^-a nxt[K+a] / sum_a 2^-a nxt[K+a]
        num=lfilter([0,0.5],[1,-0.5],np.zeros(1))  # dummy
        A=80; ea=np.zeros(len(p))
        for idx in range(len(p)):
            Kp=idx+np.arange(1,A+1); ok=Kp<len(nxt)
            wv=(0.5**np.arange(1,A+1))[ok]*nxt[Kp[ok]]
            ea[idx]=(np.arange(1,A+1)[ok]*wv).sum()/wv.sum()
        Ea=(p*ea).sum()
        print("j=%4d  Ez=%.4f Ez2=%.4f Ez3=%.4f   E[a_{j+1}]-kappa=%.4f  *sqrt(j)=%.4f   shift delta=(Maxwell Ez-Ez)*sig*sqrt(j)=%.3f"%(j,(p*z).sum(),(p*z*z).sum(),(p*z**3).sum(),Ea-kap,(Ea-kap)*math.sqrt(j),(1.5958-(p*z).sum())*sig*math.sqrt(j)))
    if j<JM:
        Kn=Kmax[j+1]; xx=np.zeros(Kn+1); xx[:len(f)]=f
        f=lfilter([0,0.5],[1,-0.5],xx)
        f/=f.sum()
