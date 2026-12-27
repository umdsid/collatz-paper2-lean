# Figures for paper 2.  Usage: python3 figs.py   (run in paper2/code; writes ../figures/*.pdf)
import math, csv, numpy as np
from scipy.signal import lfilter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
g=math.log(3); h=math.log(2); kap=g/h
rho=math.exp(kap*math.log(kap)-(kap-1)*math.log(kap-1)-g)
R=9000
f=np.zeros(1); f[0]=1.0; u=[1.0]
for j in range(R):
    Kn=int(math.floor((j+1)*kap+1e-12)); x=np.zeros(Kn+1); x[:len(f)]=f
    f=lfilter([0,0.5],[1,-0.5],x); u.append(f.sum())
u=np.array(u); r=np.arange(len(u))
q=np.exp(np.log(u)-r*math.log(rho)+1.5*np.log(np.maximum(r,1)))
th=(r*kap)%1
plt.rcParams.update({"font.size":9})
fig,ax=plt.subplots(1,2,figsize=(7.2,2.8))
m=(r>=4000)
m0=(r>=8000)&(r<8200)
ax[0].plot(r[m0],q[m0],lw=.8); ax[0].set_xlabel("$r$"); ax[0].set_ylabel(r"$r^{3/2}Z_r(1,0)\rho^{-r}$")
ax[0].set_title("Exact prefactor, $8000 \\leq r < 8200$",fontsize=9)
ax[1].scatter(th[m],q[m],s=.5,label="exact data, $4000\\leq r\\leq 9000$")
# explicit prefactor Phi(u)=sum_m b_m A({u-m kappa}) from the Sparre Andersen coefficients (run sparre_andersen.py first)
sig=math.sqrt(g*(g-h)); ths=math.log2(kap/(kap-1))-1
Afun=lambda u: h/(sig*math.sqrt(2*math.pi))*np.exp(-ths*h*u)/(1-math.exp(-ths*h))
b=np.load("b_sa.npy"); mm=np.arange(len(b)); Rr=len(b)-1
tail=10.644*2/math.sqrt(Rr)/(ths*sig*math.sqrt(2*math.pi))
us=np.linspace(0,1,1500,endpoint=False)+1e-6
Phi=np.array([np.sum(b*Afun(np.mod(u-mm*kap,1.0)))+tail for u in us])
ax[1].plot(us,Phi,"k",lw=.8,label=r"explicit $\Phi(u)$")
ax[1].set_xlabel(r"$\theta_r=\{r\kappa\}$"); ax[1].set_title("Data against $\\theta_r$ and the explicit prefactor",fontsize=8); ax[1].legend(fontsize=6,loc="upper right")
plt.tight_layout(); plt.savefig("../paper/figures/prefactor.pdf"); plt.close()
# sieve ratio
z=u
d={}
for row in csv.reader(open("../data/sieve_34.csv")):
    lg,rr,c=map(int,row); d[rr]=c
M=2**34
rs=[k for k in sorted(d) if 1<=k<=330 and d[k]>0 and k<len(z)]
ratio=[(d[k]/M)/z[k] for k in rs]; err=[1/math.sqrt(d[k]) for k in rs]
fig,ax=plt.subplots(figsize=(4.6,2.8))
ax.errorbar(rs,ratio,yerr=err,fmt=".",ms=2,lw=.5)
ax.axhline(1,color="k",lw=.5); ax.axvline(0.9102*math.log(M),color="r",lw=.6,ls="--")
ax.set_ylim(0.8,2.0); ax.set_xlabel("$r$"); ax.set_ylabel(r"$(\#\{\sigma_c>r\}/M)\,/\,Z_r(1,0)$")
ax.text(0.9102*math.log(M)+2,1.8,"proved window",color="r",fontsize=7)
plt.tight_layout(); plt.savefig("../paper/figures/sieve_ratio.pdf"); plt.close()
print("ok", q[5000],q[8000])
