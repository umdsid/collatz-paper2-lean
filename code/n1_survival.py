# N1: survival asymptotics of Z_r(1,0) (exact DP to r=12000), prefactor fits, oscillation. Usage: python3 n1_survival.py (writes lw.npy in cwd)
import numpy as np, math
from scipy.signal import lfilter
g=math.log(3); h=math.log(2); kap=g/h
s=lambda k:k*math.log(k)-(k-1)*math.log(k-1)
rho=math.exp(s(kap)-g)
R=12000
f=np.zeros(1); f[0]=1.0; us=[1.0]
for j in range(R):
    Kmax=int(math.floor((j+1)*kap+1e-12))
    x=np.zeros(Kmax+1); x[:len(f)]=f
    f=lfilter([0,0.5],[1,-0.5],x); us.append(f.sum())
us=np.array(us); r=np.arange(len(us)); 
# log-space to avoid underflow concerns
lw=np.log(us)-r*math.log(rho)
np.save("lw.npy",lw)
q=np.exp(lw+1.5*np.log(np.maximum(r,1)))   # r^1.5 u/rho^r
print("raw r^1.5 u/rho^r at some r:",[ (k,round(q[k],4)) for k in (500,1000,2000,4000,8000,12000)])
# oscillation: fractional part of r*kappa vs q, in a window
for r0 in (1000,6000,11900):
    seg=q[r0:r0+60]; fr=(np.arange(r0,r0+60)*kap)%1
    # detrend linear in r, correlate with fractional part
    t=np.arange(60); p=np.polyfit(t,seg,1); res=seg-np.polyval(p,t)
    print("r0",r0,"rel residual amplitude",(res.max()-res.min())/seg.mean(), " corr(res,frac)",np.corrcoef(res,fr)[0,1])
# averaged windows, fit q = C + D/sqrt(r)
A=[];R0=[]
for r0 in range(400,11800,200):
    A.append(q[r0:r0+200].mean()); R0.append(r0+100)
A=np.array(A);R0=np.array(R0)
M=np.vstack([np.ones_like(R0,dtype=float),1/np.sqrt(R0)]).T
c,res,_,_=np.linalg.lstsq(M,A,rcond=None); print("fit q=C+D/sqrt r :",c," max resid",np.abs(M@c-A).max())
M2=np.vstack([np.ones_like(R0,dtype=float),1/R0]).T
c2,_,_,_=np.linalg.lstsq(M2,A,rcond=None); print("fit q=C+D/r :",c2," max resid",np.abs(M2@c2-A).max())
# free power fit on averaged windows: log u - r log rho = logC - alpha log r
Y=np.array([lw[r0:r0+200].mean() for r0 in range(400,11800,200)])
P=np.polyfit(np.log(R0),Y,1); print("free power fit alpha =",-P[0]," C=",math.exp(P[1]))
for lo,hi in ((0,15),(15,30),(30,len(R0))):
    P=np.polyfit(np.log(R0[lo:hi]),Y[lo:hi],1); print(" alpha on r in",R0[lo],R0[hi-1],":",-P[0])
