/* cA04 helper: the exact mod-4 count of an odd window through the flip operator (notes/CONJECTURE_A_SYMBOLIC_20261021.md, CA9(f)):
   |Z_4| = #antipodal + sum over folds F with Dbar(F)=0 and S1 nonempty of [tau_F in span{l_F(g^r)}] * 2^{dim ker}, with
   l_F(g^r) = g^r W(F\r), W(f) = f_{j-2}f_{j'+1} + f_j f_{j'-1}.  Usage: cA04_z4count M j j'  (N = 2M, t = M-2; all 3^M folds). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a,int r){r%=M;if(r<0)r+=M;if(!r)return a;return((a<<r)|(a>>(M-r)))&MASK;}
static inline uint64_t mul(uint64_t a,uint64_t b){uint64_t r=0;while(b){int i=__builtin_ctzll(b);r^=rot(a,i);b&=b-1;}return r;}
/* Z/4[x]/(x^M+1): arrays of M uint8 */
typedef struct { uint8_t c[64]; } z4;
static void z4mulmono(z4 *out, const z4 *a, int e){ /* out = a * zeta^e, zeta^M = -1 */
  e%=2*M; if(e<0)e+=2*M; int s=(e>=M); e%=M; z4 r; memset(&r,0,sizeof r);
  for(int i=0;i<M;i++){int k=i+e; int sg=s; if(k>=M){k-=M; sg^=1;} r.c[k]=(uint8_t)((r.c[k]+(sg?4-a->c[i]:a->c[i]))&3);} *out=r; }
static void z4mul(z4 *out,const z4*a,const z4*b){ z4 r; memset(&r,0,sizeof r);
  for(int i=0;i<M;i++) if(a->c[i]) for(int k=0;k<M;k++) if(b->c[k]){int p=i+k; int v=a->c[i]*b->c[k]; if(p>=M){p-=M; v=-v;} r.c[p]=(uint8_t)((r.c[p]+v+16)&3);} *out=r; }
static int rank_and_solve(uint64_t *v,int n,uint64_t tau,int *consistent){
  int r=0; for(int bit=0;bit<64&&r<n;bit++){int p=-1;for(int i=r;i<n;i++)if((v[i]>>bit)&1){p=i;break;} if(p<0)continue;
    uint64_t x=v[p];v[p]=v[r];v[r]=x; for(int i=0;i<n;i++) if(i!=r&&((v[i]>>bit)&1)) v[i]^=x; if((tau>>bit)&1) tau^=x; r++; }
  *consistent=(tau==0); return r; }
int main(int argc,char**argv){
  M=atoi(argv[1]); MASK=(M==64)?~0ULL:((1ULL<<M)-1); int t=M-2; int J=atoi(argv[2]),JP=atoi(argv[3]);
  uint64_t tot=1; for(int i=0;i<M;i++) tot*=3;
  long long anti=0; double nonanti=0; long long surv=0; int fold[64];
  uint64_t E[80],f[80],vec[64]; z4 P[80];
  for(uint64_t it=0;it<tot;it++){
    uint64_t c=it; int sz=0,d=0; for(int i=0;i<M;i++){fold[i]=c%3;c/=3;sz+=fold[i];if(fold[i]==1)d++;}
    if(sz!=t) continue;
    if(d==0){anti++;continue;}   /* antipodal sets are zeros of every odd window */
    memset(E,0,sizeof E); E[0]=1; int deg=0;
    for(int r=0;r<M;r++){ if(fold[r]==1){for(int k=deg+1;k>=1;k--)E[k]^=rot(E[k-1],r);deg++;}
      else if(fold[r]==2){for(int k=deg+2;k>=2;k--)E[k]^=rot(E[k-2],2*r);deg+=2;} }
    #define G(A,k) (((k)>=0&&(k)<=t)?A[k]:0)
    if(mul(G(E,J-1),G(E,JP+1))^mul(G(E,J),G(E,JP))) continue;
    surv++;
    /* base point T_+: singles zeta^r, doubles zeta^r and zeta^{r+M}; e_k mod 4 */
    memset(P,0,sizeof P); P[0].c[0]=1; deg=0;
    for(int r=0;r<M;r++){ int reps = fold[r]; for(int q=0;q<reps;q++){ int e = r + q*M;
        for(int k=deg+1;k>=1;k--){ z4 tmp; z4mulmono(&tmp,&P[k-1],e); for(int i=0;i<M;i++) P[k].c[i]=(P[k].c[i]+tmp.c[i])&3; } deg++; } }
    z4 a,b,zero; memset(&zero,0,sizeof zero);
    #define PZ(k) (((k)>=0&&(k)<=t)?&P[k]:&zero)
    z4mul(&a,PZ(J),PZ(JP)); z4mul(&b,PZ(J-1),PZ(JP+1));
    uint64_t tau=0; for(int i=0;i<M;i++){ int v=(a.c[i]-b.c[i]+4)&3; if(v&1){fprintf(stderr,"odd?\n");return 1;} if(v==2) tau|=1ULL<<i; }
    int n=0;
    for(int r=0;r<M;r++) if(fold[r]==1){ uint64_t u=rot(1,r); f[0]=1; for(int k=1;k<=t;k++) f[k]=E[k]^mul(u,f[k-1]);
      vec[n++]=mul(u, mul(G(f,J-2),G(f,JP+1))^mul(G(f,J),G(f,JP-1))); }
    int cons; int rk=rank_and_solve(vec,n,tau,&cons);
    if(cons) nonanti += (double)(1ULL<<(d-rk));
  }
  printf("window (%d,%d) M=%d: antipodal %lld, surviving folds %lld, non-antipodal mod-4 zeros %.0f, total mod-4 %.0f\n",J,JP,M,anti,surv,nonanti,anti+nonanti);
  return 0; }
