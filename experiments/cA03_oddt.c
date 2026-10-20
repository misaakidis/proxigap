// odd t: for every window D_{j,j'} (0<=j<=j'<=t), K=C(t,j-1)C(t,j'+1)+C(t,j)C(t,j'), kappa1 as before (mod 2).
// Claim: (K,kappa1) != (0,0)  =>  Dbar(M_F) != 0 for every fold of size t.  Count folds with Dbar = 0 per window.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a,int r){ r%=M; if(r<0) r+=M; if(!r) return a; return ((a<<r)|(a>>(M-r)))&MASK; }
static inline uint64_t mul(uint64_t a,uint64_t b){ uint64_t r=0; while(b){ int i=__builtin_ctzll(b); r^=rot(a,i); b&=b-1; } return r; }
static int b2(int n,int k){ if(k<0||k>n||n<0) return 0; return ((k&~n)==0); }
int main(int argc,char**argv){
  int N=atoi(argv[1]), t=atoi(argv[2]); M=N/2; MASK=(M==64)?~0ULL:((1ULL<<M)-1);
  // precompute E-vectors for all folds of size t (exhaustive, M<=16)
  uint64_t tot=1; for(int i=0;i<M;i++) tot*=3;

  int nw=0, viol=0, crit=0;
  // collect folds
  int fold[64]; long long nf=0;
  // store E vectors compactly: up to t+1 words per fold; number of folds of size t at M=16, t=13: manageable (~ few million)
  uint64_t *store=NULL; long long cap=0;
  for(uint64_t it=0; it<tot; it++){ uint64_t c=it; int sz=0; for(int i=0;i<M;i++){fold[i]=c%3;c/=3;sz+=fold[i];} if(sz!=t) continue;
    if(nf>=cap){ cap=cap?2*cap:1024; store=realloc(store,cap*(t+2)*sizeof(uint64_t)); }
    uint64_t *E=store+nf*(t+2); memset(E,0,(t+2)*sizeof(uint64_t)); E[0]=1; int deg=0;
    for(int r=0;r<M;r++){ if(fold[r]==1){ for(int k=deg+1;k>=1;k--) E[k]^=rot(E[k-1],r); deg++; } else if(fold[r]==2){ for(int k=deg+2;k>=2;k--) E[k]^=rot(E[k-2],2*r); deg+=2; } }
    nf++; }
  for(int j=0;j<=t;j++) for(int jp=j;jp<=t;jp++){
    nw++; int K=(b2(t,j-1)&b2(t,jp+1))^(b2(t,j)&b2(t,jp)); int k1=(b2(t-1,j-2)&b2(t-1,jp+1))^(b2(t-1,j)&b2(t-1,jp-1));
    long long zero=0;
    for(long long f=0; f<nf; f++){ uint64_t *E=store+f*(t+2); uint64_t a=(j>=0)?E[j]:0, b=E[jp], cc=(j-1>=0)?E[j-1]:0, dd=(jp+1<=t)?E[jp+1]:0;
      if((mul(a,b)^mul(cc,dd))==0) zero++; }
    int pred=(K|k1); crit+=pred; if(pred && zero){ viol++; printf("VIOLATION (%d,%d) K=%d k1=%d zero folds %lld\n",j,jp,K,k1,zero); }
  }
  printf("N=%d t=%d: %lld folds, %d windows, criterion (K,kappa1)!=(0,0) on %d, violations %d\n",N,t,nf,nw,crit,viol);
  return 0; }
