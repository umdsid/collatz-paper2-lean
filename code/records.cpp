// Records of the coefficient stopping time sigma_c(n) and of the ratio sigma_c(n)/ln n over odd n < 2^(LOG2M+1).
// Threads: standard C++ threads (no OpenMP needed).  Ties are broken towards the smallest n.
// Build: g++ -O3 -std=c++17 -pthread -o records records.cpp     Usage: ./records LOG2M
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include "bj.h"
typedef unsigned __int128 u128;
static inline int sigc(uint64_t n){
  u128 x=n; int K=0;
  for(int j=1;j<=JMAX;j++){
    x=3*x+1; uint64_t lo=(uint64_t)x; int a;
    if(lo) a=__builtin_ctzll(lo); else { a=64; u128 y=x>>64; while(!(y&1)){a++;y>>=1;} }
    x>>=a; K+=a; if(K>=BJ[j]) return j;
  }
  return JMAX+1;
}
int main(int argc,char**argv){
  int lg=argc>1?atoi(argv[1]):24; uint64_t M=1ULL<<lg;
  unsigned nt=std::thread::hardware_concurrency(); if(nt==0) nt=1;
  std::vector<double> bestr(nt,0); std::vector<uint64_t> bestn(nt,0); std::vector<int> bests(nt,0);
  std::vector<int> maxs(nt,0); std::vector<uint64_t> maxn(nt,0);
  const uint64_t CH=1ULL<<16;
  std::atomic<uint64_t> next(1);                 // i=0 would be n=1
  auto work=[&](unsigned t){
    for(;;){
      uint64_t lo0=next.fetch_add(CH);
      if(lo0>=M) break;
      uint64_t hi0=lo0+CH<M?lo0+CH:M;
      for(uint64_t i=lo0;i<hi0;i++){             // n=2i+1 >= 3
        uint64_t n=2*i+1; int s=sigc(n); double r=s/std::log((double)n);
        if(r>bestr[t] || (r==bestr[t] && n<bestn[t])){bestr[t]=r;bestn[t]=n;bests[t]=s;}
        if(s>maxs[t]  || (s==maxs[t]  && n<maxn[t])){maxs[t]=s;maxn[t]=n;}
      }
    }
  };
  std::vector<std::thread> pool;
  for(unsigned t=0;t<nt;t++) pool.emplace_back(work,t);
  for(auto&th:pool) th.join();
  double br=0; uint64_t bn=0; int bs=0, ms=0; uint64_t mn=0;
  for(unsigned t=0;t<nt;t++){
    if(bestr[t]>br || (bestr[t]==br && bestn[t]<bn && bestn[t]>0)){br=bestr[t];bn=bestn[t];bs=bests[t];}
    if(maxs[t]>ms || (maxs[t]==ms && maxn[t]<mn && maxn[t]>0)){ms=maxs[t];mn=maxn[t];}
  }
  printf("odd n<%llu: max sigma_c/ln n = %.4f at n=%llu (sigma_c=%d);  max sigma_c = %d at n=%llu\n",
         (unsigned long long)(2*M),br,(unsigned long long)bn,bs,ms,(unsigned long long)mn);
}
