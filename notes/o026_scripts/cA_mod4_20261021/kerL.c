/* For each odd window (j,j') at N=2M, t=M-2: enumerate all folds; for surviving folds (Dbar=0, d>0) compute
   rank of {l_F(g^r) = g^r W(F\r)}_{r in S1}, W(f) = f_{j-2}f_{j'+1} + f_j f_{j'-1}; print histogram of (d, d-rank)
   and the upper bound sum 2^{d-rank} (mod-4 count <= this, plus antipodal C(M,t/2)). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a,int r){r%=M;if(r<0)r+=M;if(!r)return a;return((a<<r)|(a>>(M-r)))&MASK;}
static inline uint64_t mul(uint64_t a,uint64_t b){uint64_t r=0;while(b){int i=__builtin_ctzll(b);r^=rot(a,i);b&=b-1;}return r;}
static int rank64(uint64_t *v,int n){int r=0;for(int bit=0;bit<64&&r<n;bit++){int p=-1;for(int i=r;i<n;i++)if((v[i]>>bit)&1){p=i;break;}if(p<0)continue;uint64_t x=v[p];v[p]=v[r];v[r]=x;for(int i=0;i<n;i++)if(i!=r&&((v[i]>>bit)&1))v[i]^=x;r++;}return r;}
int main(int argc,char**argv){
  M=atoi(argv[1]); MASK=(M==64)?~0ULL:((1ULL<<M)-1); int t=M-2; int J=atoi(argv[2]), JP=atoi(argv[3]);
  uint64_t tot=1; for(int i=0;i<M;i++) tot*=3;
  long long hist[64][64]; memset(hist,0,sizeof hist); double bound=0; long long surv=0;
  int fold[64]; uint64_t E[80], f[80], vec[64];
  for(uint64_t it=0;it<tot;it++){
    uint64_t c=it; int sz=0,d=0; for(int i=0;i<M;i++){fold[i]=c%3;c/=3;sz+=fold[i];if(fold[i]==1)d++;}
    if(sz!=t||d==0) continue;
    memset(E,0,sizeof E); E[0]=1; int deg=0;
    for(int r=0;r<M;r++){ if(fold[r]==1){for(int k=deg+1;k>=1;k--)E[k]^=rot(E[k-1],r);deg++;}
      else if(fold[r]==2){for(int k=deg+2;k>=2;k--)E[k]^=rot(E[k-2],2*r);deg+=2;} }
    #define G(A,k) (((k)>=0&&(k)<=t)?A[k]:0)
    uint64_t D=mul(G(E,J-1),G(E,JP+1))^mul(G(E,J),G(E,JP));
    if(D) continue;
    surv++; int n=0;
    for(int r=0;r<M;r++) if(fold[r]==1){
      uint64_t u=rot(1,r); f[0]=1; for(int k=1;k<=t;k++) f[k]=E[k]^mul(u,f[k-1]);
      uint64_t W=mul(G(f,J-2),G(f,JP+1))^mul(G(f,J),G(f,JP-1));
      vec[n++]=mul(u,W);
    }
    int rk=rank64(vec,n); hist[d][d-rk]++; bound+= (double)(1ULL<<(d-rk));
  }
  printf("window (%d,%d) M=%d surviving non-antipodal folds %lld, sum 2^{d-rank} = %.0f\n",J,JP,M,surv,bound);
  for(int d=0;d<64;d++) for(int k=0;k<64;k++) if(hist[d][k]) printf("  d=%d ker=%d : %lld\n",d,k,hist[d][k]);
  return 0;
}
