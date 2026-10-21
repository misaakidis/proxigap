/* fold-level Dirac relaxation mod 2 at N=2M: for line (c1,c2) at margin a (t=M-a), count non-antipodal folds with
   row1 in A*row2  or  row2 in wA*row1   (row1_s = e_{t-c1+s}, row2_s = e_{t-c2+s}, s<a).  Usage: dirac_fold M a c1 c2 [c1 c2 ...] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a,int r){r%=M;if(r<0)r+=M;if(!r)return a;return((a<<r)|(a>>(M-r)))&MASK;}
static inline uint64_t mul(uint64_t a,uint64_t b){uint64_t r=0;while(b){int i=__builtin_ctzll(b);r^=rot(a,i);b&=b-1;}return r;}
static int inspan(u128 target, u128 *v, int n){ /* gaussian elim, highest bit pivots */
  u128 piv[128]; int has[128]; memset(has,0,sizeof has);
  for(int i=0;i<n;i++){ u128 x=v[i]; while(x){ int h=127-__builtin_clzll((uint64_t)(x>>64)?0:0); /* placeholder */
      int hb; if((uint64_t)(x>>64)) hb=64+63-__builtin_clzll((uint64_t)(x>>64)); else hb=63-__builtin_clzll((uint64_t)x);
      (void)h; if(has[hb]) x^=piv[hb]; else {has[hb]=1;piv[hb]=x;break;} } }
  u128 x=target; while(x){ int hb; if((uint64_t)(x>>64)) hb=64+63-__builtin_clzll((uint64_t)(x>>64)); else hb=63-__builtin_clzll((uint64_t)x);
    if(has[hb]) x^=piv[hb]; else return 0; } return 1; }
int main(int argc,char**argv){
  M=atoi(argv[1]); MASK=(M==64)?~0ULL:((1ULL<<M)-1); int a=atoi(argv[2]); int t=M-a;
  int nl=(argc-3)/2; uint64_t tot=1; for(int i=0;i<M;i++) tot*=3;
  long long *cnt=calloc(nl,sizeof(long long)); int fold[64]; uint64_t E[80];
  uint64_t wpow[64]; wpow[0]=1; for(int i=1;i<M;i++) wpow[i]=mul(wpow[i-1],3); /* w = 1+g */
  for(uint64_t it=0;it<tot;it++){
    uint64_t c=it; int sz=0,d=0; for(int i=0;i<M;i++){fold[i]=c%3;c/=3;sz+=fold[i];if(fold[i]==1)d++;}
    if(sz!=t||d==0) continue;
    memset(E,0,sizeof E); E[0]=1; int deg=0;
    for(int r=0;r<M;r++){ if(fold[r]==1){for(int k=deg+1;k>=1;k--)E[k]^=rot(E[k-1],r);deg++;}
      else if(fold[r]==2){for(int k=deg+2;k>=2;k--)E[k]^=rot(E[k-2],2*r);deg+=2;} }
    for(int l=0;l<nl;l++){
      int c1=atoi(argv[3+2*l]), c2=atoi(argv[4+2*l]);
      uint64_t r1[16],r2[16];
      for(int s=0;s<a;s++){ int k1=t-c1+s,k2=t-c2+s; r1[s]=(k1>=0&&k1<=t)?E[k1]:0; r2[s]=(k2>=0&&k2<=t)?E[k2]:0; }
      u128 T1=0,T2=0; for(int s=0;s<a;s++){T1|=((u128)r1[s])<<(s*M); T2|=((u128)r2[s])<<(s*M);}
      u128 v[64]; int ok=0;
      for(int i=0;i<M;i++){ u128 x=0; for(int s=0;s<a;s++) x|=((u128)mul(rot(1,i),r2[s]))<<(s*M); v[i]=x; }
      if(inspan(T1,v,M)) ok=1;
      if(!ok){ for(int i=1;i<M;i++){ u128 x=0; for(int s=0;s<a;s++) x|=((u128)mul(wpow[i],r1[s]))<<(s*M); v[i-1]=x; }
               if(inspan(T2,v,M-1)) ok=1; }
      if(ok) cnt[l]++;
    }
  }
  for(int l=0;l<nl;l++) printf("a=%d line (%s,%s): non-antipodal folds passing Dirac mod 2: %lld\n",a,argv[3+2*l],argv[4+2*l],cnt[l]);
  return 0; }
