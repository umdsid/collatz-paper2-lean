# Exact modular DP for P_{mu_r}(m | d_w), and the selection-rule prediction.
# State (K, C mod m) with C_{j+1}=3C_j+2^{K_j}; weights 2^{-a}; survivors K_j<=floor(j kappa).
# Usage: python3 n6_modular.py
import math, numpy as np
from scipy.signal import lfilter
g=math.log(3); h=math.log(2); kap=g/h
def dp(m, rlist):
    out={}
    rmax=max(rlist); K0=int(rmax*kap)+2
    f=np.zeros((1,m)); f[0,0]=1.0            # K=0, C=0 ; j=0
    pw=[pow(2,k,m) for k in range(K0+rmax+5)]
    for j in range(rmax):
        Kn=int(math.floor((j+1)*kap+1e-12))
        nK=f.shape[0]
        gmat=np.zeros((Kn+1,m))
        for K in range(nK):
            # move mass: c -> 3c + 2^K mod m
            idx=(3*np.arange(m)+pw[K])%m
            row=np.zeros(m); np.add.at(row,idx,f[K]); gmat[K]=row
        f=lfilter([0,0.5],[1,-0.5],gmat,axis=0)     # K' = K + a, weight 2^{-a}
        r=j+1
        if r in rlist:
            tot=f.sum()
            hit=0.0
            for K in range(f.shape[0]):
                if (pow(3,r,m)-pow(2,K,m))%m==0: hit+=f[K,0]
            out[r]=hit/tot
    return out
def order2(m):
    x=2%m;k=1
    while x!=1: x=x*2%m;k+=1
    return k
def pred(m,r):
    # 3^r in <2> mod m ?
    sub=set(); x=1
    while True:
        sub.add(x); x=x*2%m
        if x==1: break
    ok = pow(3,r,m) in sub
    return (1.0/(m*order2(m))) if ok else 0.0
rl=[100,101,102,103,200,201]
print("m   r   exact_DP   prediction 1[3^r in <2>]/(m ord_m(2))")
for m in (5,7,11,13,17,19,23,25,49):
    out=dp(m,set(rl))
    for r in rl:
        print("%3d %3d  %.5f   %.5f"%(m,r,out[r],pred(m,r)))

# partial sums  S_{<=Mmax}(r) = sum_{prime powers m<=Mmax, (m,6)=1} Lambda(m) P_{mu_r}(m|d_w)
def primepowers(Mmax):
    out=[]
    for p in range(5,Mmax+1):
        if all(p%q for q in range(2,int(p**.5)+1)):
            q=p
            while q<=Mmax: out.append((q,math.log(p))); q*=p
    return sorted(out)
Mmax=100
rl2=[100,101,200,201]
tot={r:0.0 for r in rl2}
for m,L in primepowers(Mmax):
    out=dp(m,set(rl2))
    for r in rl2: tot[r]+=L*out[r]
print("\nPartial sums over prime powers m<=%d of Lambda(m) P(m|d):"%Mmax,{r:round(tot[r],4) for r in rl2})
