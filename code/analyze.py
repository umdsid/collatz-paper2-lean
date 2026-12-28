# Compare sieve counts with the exact survival function Z_r(1,0) of paper 1 (exact DP over (j,K)).
# usage: python3 analyze.py sieve_small.csv sieve_34.csv
import sys, math, csv, collections
import numpy as np
from scipy.signal import lfilter
g=math.log(3); h=math.log(2); kap=g/h
def Z(Rmax):
    f=np.zeros(1); f[0]=1.0; z=[1.0]
    for j in range(Rmax):
        Kn=int(math.floor((j+1)*kap+1e-12)); x=np.zeros(Kn+1); x[:len(f)]=f
        f=lfilter([0,0.5],[1,-0.5],x); z.append(f.sum())
    return z
z=Z(400)
data=collections.defaultdict(dict)
for fn in sys.argv[1:]:
    for row in csv.reader(open(fn)):
        if not row or not row[0].strip().lstrip('-').isdigit(): continue   # skip a header line
        lg,r,c=int(row[0]),int(row[1]),int(row[2]); data[lg][r]=c
print("logM  M          ln M   0.91lnM  r*(5%)  r*(10%)  c_emp(5%)  last r with count>=1000  rmax")
for lg in sorted(data):
    M=2**lg; lnM=math.log(M); d=data[lg]
    R={r:(d[r]/M)/z[r] for r in d if r>=1 and d[r]>0}
    def rstar(tol,minc):
        best=0
        for r in sorted(R):
            if d[r]<minc: break
            if abs(R[r]-1)<tol: best=r
            else: break
        return best
    r5=rstar(0.05,1000); r10=rstar(0.10,1000)
    last=max([r for r in d if d[r]>=1000]); 
    print("%3d  %.2e  %5.2f  %6.2f   %4d    %4d     %.2f        %4d                    %4d"%(lg,M,lnM,0.9102*lnM,r5,r10,r5/lnM,last,max(d)))
lg=max(data); M=2**lg; d=data[lg]
print("\nM=2^%d: r, count, count/M, Z_r, R=(count/M)/Z_r, 3^r/M"%lg)
for r in (5,10,15,20,21,22,25,30,40,50,60,80,100,120,150,180,200,250,300):
    if r in d and d[r]>0: print("%4d %12d %.4e %.4e  %.4f   %.2e"%(r,d[r],d[r]/M,z[r],(d[r]/M)/z[r],3.0**r/M))
