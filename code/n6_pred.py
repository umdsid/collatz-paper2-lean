# Mixing prediction for E log d: sum over prime powers m coprime to 6 of Lambda(m)/(m*|<2,3> mod m|), m<=LIM.
# (translation part assumed fully mixed; P(F_w = id mod m) ~ 1/|group|, |group| = m * |<2,3> in (Z/m)^*|.)
import math, sys
from math import gcd, log
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 20000
def subgroup_order(m):
    seen={1}; fr=[1]
    while fr:
        x=fr.pop()
        for b in (2,3):
            y=x*b%m
            if y not in seen: seen.add(y); fr.append(y)
    return len(seen)
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
tot=0.0; tot_full=0.0
for p in range(5,LIM):
    if not isprime(p): continue
    q=p
    while q<=LIM:
        o=subgroup_order(q); phi=q-q//p
        tot+=log(p)/(q*o); tot_full+=log(p)/(q*phi)
        q*=p
print("LIM=%d  prediction with <2,3>: %.4f   with full unit group: %.4f"%(LIM,tot,tot_full))
