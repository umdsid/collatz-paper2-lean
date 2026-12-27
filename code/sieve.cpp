// Coefficient-stopping-time histogram for the accelerated Collatz map.
// For each of the first M odd integers n=1,3,5,...,2M-1 computes
//   sigma_c(n) = min{ j>=1 : K_j >= b_j },  K_j = sum of valuations of the first j accelerated steps,
// i.e. the first j with 2^{K_j} > 3^j.  w_r(n) lies in Omega_r  iff  sigma_c(n) > r.
// Output: counts C(r) = #{n : sigma_c(n) > r}, r = 0..JMAX (CSV on stdout).
// Build: g++ -O3 -march=native -fopenmp -o sieve sieve.cpp      Usage: ./sieve LOG2M
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <omp.h>
#include "bj.h"
typedef unsigned __int128 u128;
int main(int argc,char**argv){
  int lg = argc>1? atoi(argv[1]) : 24;
  uint64_t M = 1ULL<<lg;                       // number of odd integers
  int nt = omp_get_max_threads();
  std::vector<std::vector<uint64_t>> hist(nt, std::vector<uint64_t>(JMAX+2,0));
  #pragma omp parallel
  {
    auto &H = hist[omp_get_thread_num()];
    #pragma omp for schedule(static,1<<16)
    for(int64_t i=0;i<(int64_t)M;i++){
      u128 x = (u128)(2*i+1); int K=0, sg=-1;
      for(int j=1;j<=JMAX;j++){
        x = 3*x+1;
        uint64_t lo=(uint64_t)x; int a;
        if(lo){ a=__builtin_ctzll(lo);} else { a=64; u128 y=x>>64; while(!(y&1)){a++;y>>=1;} }
        x >>= a; K+=a;
        if(K>=BJ[j]){ sg=j; break; }
      }
      if(sg<0) sg=JMAX+1;                      // survived to the cap
      H[sg]++;                                  // sigma_c == sg
    }
  }
  std::vector<uint64_t> tot(JMAX+2,0);
  for(auto&H:hist) for(int s=0;s<=JMAX+1;s++) tot[s]+=H[s];
  // C(r) = #{sigma_c > r}
  printf("logM,r,count_surv\n");
  uint64_t c=M;                                 // r=0: everything survives
  for(int r=0;r<=JMAX;r++){
    if(r>0) c -= tot[r];                        // remove sigma_c == r
    printf("%d,%d,%llu\n",lg,r,(unsigned long long)c);
    if(c==0) break;
  }
  return 0;
}
