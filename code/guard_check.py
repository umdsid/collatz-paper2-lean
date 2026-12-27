# Exact guard threshold U*_r and the crossing condition  e^{r/A} > U*_r  (n with floor(A ln n)=r satisfy n>=e^{r/A}).
# Usage: python3 guard_check.py
from fractions import Fraction
import math
J=3000
U=[Fraction(0)]*(J+1); cur=Fraction(0)
for j in range(1,J+1):
    b=(3**j).bit_length(); cur=max(cur,Fraction(j*3**(j-1),2**b-3**j)); U[j]=cur
for A in (15,18.2,20,25):
    bad=[r for r in range(1,J+1) if math.exp(r/A)<=float(U[r])]
    print("A=%.1f: largest r in [1,%d] with e^{r/A}<=U*_r is r=%d  (n about e^{%d/A}=%.3g);  U*_%d=%.3g, e^{%d/A}=%.3g"%(A,J,max(bad),max(bad),math.exp(max(bad)/A),max(bad),float(U[max(bad)]),J,math.exp(J/A)))
print("U*_r:",{r:"%.3g"%float(U[r]) for r in (100,500,1000,2000,3000)})
