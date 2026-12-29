# Sparre Andersen check and the explicit prefactor  Phi(u) = sum_m b_m A({u - m kappa}).
# Usage: python3 sparre_andersen.py        (needs numpy, scipy; a minute or so)
import math, numpy as np
from scipy.signal import lfilter
from scipy.stats import nbinom
g=math.log(3); h=math.log(2); kap=g/h
th=math.log2(kap/(kap-1))-1
rho=(kap-1)*math.exp(th*g); sig=math.sqrt(g*(g-h))
R=12000
# exact Z_r(1,0) by the (j,K) recursion
f=np.zeros(1); f[0]=1.0; Z=[1.0]
for j in range(R):
    Kn=int(math.floor((j+1)*kap+1e-12)); x=np.zeros(Kn+1); x[:len(f)]=f
    f=lfilter([0,0.5],[1,-0.5],x); Z.append(f.sum())
Z=np.array(Z); r=np.arange(R+1)
b_dp=Z*rho**(-r.astype(float))            # rho^{-r} Z_r  (safe in double up to r~12000)
# Sparre Andersen: sum Z_r z^r = exp( sum_{r>=1} z^r P(H_r>0)/r )
Kfl=np.floor(r*kap).astype(int)
logP=np.array([0.0]+[nbinom.logcdf(Kfl[k]-k,k,0.5) for k in range(1,R+1)])   # log P(H_k>0)=log P(K_k<=floor(k kappa))
c=np.zeros(R+1); c[1:]=np.exp(logP[1:]-r[1:]*math.log(rho))/r[1:]
b=np.zeros(R+1); b[0]=1.0
jc=r*c
for n in range(1,R+1):
    b[n]=np.dot(jc[1:n+1],b[n-1::-1][:n])/n
print("max relative error  b_r (Sparre Andersen)  vs  rho^-r Z_r (DP):",np.max(np.abs(b[1:]/b_dp[1:]-1)))
# c_r asymptotics
A=lambda u: h/(sig*math.sqrt(2*math.pi))*np.exp(-th*h*u)/(1-math.exp(-th*h))
for n in (100,1000,5000,12000):
    print("r=%5d  r^{3/2} c_r = %.5f   A({r kappa}) = %.5f"%(n,n**1.5*c[n],A((n*kap)%1)))
print("A mean over phase = 1/(theta* sigma sqrt(2 pi)) =",1/(th*sig*math.sqrt(2*math.pi)),"  jump A(0)-A(1-) = h/(sigma sqrt(2pi)) =",h/(sig*math.sqrt(2*math.pi)))
S=c[1:].sum(); print("sum_{r<=%d} c_r = %.5f"%(R,S))
# Phi(u): exact b_m for m<=R, tail with b_m ~ Cinf m^{-3/2}, A replaced by its phase average
Cinf=10.644; Abar=1/(th*sig*math.sqrt(2*math.pi))
tail=Cinf*2/math.sqrt(R)*Abar
def Phi(u):
    m=np.arange(0,R+1); return float(np.sum(b[m]*A(np.mod(u-m*kap,1.0)))+tail)
rs=np.arange(6000,12001); q=r[rs]**1.5*b_dp[rs]
pred=np.array([Phi((k*kap)%1) for k in rs])
d=q-pred
print("r in [6000,12000]: mean q=%.4f mean Phi=%.4f  rms(q-Phi)=%.4f  max|q-Phi|=%.4f"%(q.mean(),pred.mean(),np.sqrt((d**2).mean()),np.abs(d).max()))
print("after removing the mean offset: rms=%.4f  max=%.4f"%(d.std(),np.abs(d-d.mean()).max()))
eps=1e-9
print("Phi(0+)-Phi(1-) = %.5f ; first jumps: m=1 at u={kappa}=%.4f size b_1 h/(sig sqrt 2pi)=%.4f"%(Phi(eps)-Phi(1-eps),kap%1,b[1]*h/(sig*math.sqrt(2*math.pi))))
print("jump at u={kappa}: %.4f"%(Phi((kap%1)+eps)-Phi((kap%1)-eps)))
tailc=Abar*2/math.sqrt(R)          # sum_{r>R} c_r ~ Abar * int_R^inf r^{-3/2} dr
print("tail of sum c beyond R (c_r ~ Abar r^{-3/2}): %.5f ;  s = sum_r c_r ~ %.5f"%(tailc,S+tailc))
print("predicted mean prefactor exp(s)*Abar: truncated sum %.4f ; with the tail %.4f"%(math.exp(S)*Abar,math.exp(S+tailc)*Abar))
np.save("b_sa.npy",b)
