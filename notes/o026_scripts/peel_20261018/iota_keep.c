// For one odd y in mu_256 (a Y-value), every pair-free 4-twist c of mu_256 (X-values): the twist involution image
// v = iota_c(y) = (B(y) e4 + A(y) e3) / (y B(y)),  A = Y^2 + e2 Y + e4,  B = -e1 Y - e3.
// Histogram of the coset key v^128 (cosets of mu_128): N_w = # twists with iota_c(y) in w mu_128.  Also counts v in mu_256.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 P;
static inline u64 mm(u64 a, u64 b){ return (u64)((u128)a*b % P); }
static inline u64 ad(u64 a, u64 b){ u64 c=a+b; return c>=P?c-P:c; }
static inline u64 sb(u64 a, u64 b){ return a>=b?a-b:a+P-b; }
static u64 pw(u64 a, u64 e){ u64 r=1; while(e){ if(e&1) r=mm(r,a); a=mm(a,a); e>>=1;} return r; }
static int cmp(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
int main(int argc, char**argv){
  P = strtoull(argv[1],0,10); int yexp = atoi(argv[2]);
  u64 g=2; while(pw(g,(P-1)/2)==1) g++;
  u64 z = pw(g,(P-1)/256), X[256]; X[0]=1; for(int i=1;i<256;i++) X[i]=mm(X[i-1],z);
  u64 y = X[yexp];
  u64 *keys = malloc(sizeof(u64)*180000000ULL); u64 n=0, inmu=0, lin=0, zero=0;
  // set of mu_256 for membership: v^256 == 1
  for(int i=0;i<256;i++) for(int j=i+1;j<256;j++){ if(j-i==128) continue;
   for(int k=j+1;k<256;k++){ if(k-i==128||k-j==128) continue;
    for(int l=k+1;l<256;l++){ if(l-i==128||l-j==128||l-k==128) continue;
      u64 a=X[i],b=X[j],c=X[k],d=X[l];
      u64 e1=ad(ad(a,b),ad(c,d));
      u64 ab=mm(a,b), cd=mm(c,d);
      u64 e2=ad(ad(ab,cd), mm(ad(a,b),ad(c,d)));
      u64 e3=ad(mm(ab,ad(c,d)), mm(cd,ad(a,b)));
      u64 e4=mm(ab,cd);
      u64 Ay=ad(ad(mm(y,y),mm(e2,y)),e4);
      u64 By=sb(0, ad(mm(e1,y),e3));
      if(By==0){ lin++; continue; }
      u64 num=ad(mm(By,e4),mm(Ay,e3));
      if(num==0){ zero++; continue; }
      u64 v=mm(num, pw(mm(y,By),P-2));
      u64 key=pw(v,128);
      if(mm(key,key)==1) inmu++;
      keys[n++]=key;
  }}}
  qsort(keys,n,sizeof(u64),cmp);
  u64 best=0, run=1, second=0; u64 hist[64]={0};
  for(u64 t=1;t<=n;t++){ if(t<n && keys[t]==keys[t-1]) run++; else { if(run>best){second=best;best=run;} else if(run>second) second=run; hist[run<63?run:63]++; run=1; } }
  printf("p=%llu y=z^%d twists %llu linear(B(y)=0) %llu v=0 %llu  v in mu_256: %llu\n",(unsigned long long)P,yexp,(unsigned long long)n,(unsigned long long)lin,(unsigned long long)zero,(unsigned long long)inmu);
  printf("max twists per mu_128-coset: %llu, second %llu\nhistogram of coset sizes:", (unsigned long long)best,(unsigned long long)second);
  for(int r=1;r<64;r++) if(hist[r]) printf(" %d:%llu",r,(unsigned long long)hist[r]); printf("\n");
  return 0;
}
