# N6: distribution of log d_w, d_w=gcd(G_w,C_w), for survivor words under the tilted law P^* (and reweighted to mu_r).
# Usage: python3 n6_dtail.py  [samples]   (pure Python big integers; a few minutes for the default)
import math, random, sys
from math import gcd, log
g=log(3); h=log(2); kap=g/h; th=math.log2(kap/(kap-1))-1
p=1/kap
def geom():
    # P*(a)=p(1-p)^(a-1)
    u=random.random(); return 1+int(math.log(1-u)/math.log(1-p))
def sample(r):
    while True:
        K=0; C=0; ok=True
        for j in range(1,r+1):
            a=geom(); C=3*C+(1<<K); K+=a      # C_j = 3 C_{j-1} + 2^{K_{j-1}}
            if j*g-h*K<0: ok=False; break
        if ok: return K,C
random.seed(12345)
N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
print("r  N  mean_logd(P*)  mean_logd(mu_r)  median  q90  q99  max   mean_logd_over_sqrt_r")
for r in (25,50,100,200,400):
    L=[];W=[]
    for _ in range(N):
        K,C=sample(r); G=3**r-(1<<K); d=gcd(G,C)
        L.append(log(d)); W.append(math.exp(-th*(r*g-h*K)))
    L2=sorted(L); n=len(L)
    mP=sum(L)/n; mW=sum(l*w for l,w in zip(L,W))/sum(W)
    print("%4d %5d  %.3f  %.3f  %.3f  %.3f  %.3f  %.3f   %.4f"%(r,n,mP,mW,L2[n//2],L2[int(.9*n)],L2[int(.99*n)],L2[-1],mP/math.sqrt(r)))
