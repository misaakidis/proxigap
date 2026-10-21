/* mod-4 count of bad sets of a monomial line at N=2M, margin a (t=M-a), via folds + signs.
   bad mod 4: all 2x2 minors of the 2 x a window = 0 mod 4.  Usage: line_z4 M a c1 c2 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int M; static uint64_t MASK;
static inline uint64_t rot(uint64_t a,int r){r%=M;if(r<0)r+=M;if(!r)return a;return((a<<r)|(a>>(M-r)))&MASK;}
static inline uint64_t mul(uint64_t a,uint64_t b){uint64_t r=0;while(b){int i=__builtin_ctzll(b);r^=rot(a,i);b&=b-1;}return r;}
typedef struct { uint8_t c[64]; } z4;
static void z4mulmono(z4 *out,const z4 *a,int e){ e%=2*M; if(e<0)e+=2*M; int s=(e>=M); e%=M; z4 r; memset(&r,0,sizeof r);
  for(int i=0;i<M;i++){int k=i+e; int sg=s; if(k>=M){k-=M; sg^=1;} r.c[k]=(uint8_t)((r.c[k]+(sg?4-a->c[i]:a->c[i]))&3);} *out=r; }
static void z4mul(z4 *out,const z4*a,const z4*b){ z4 r; memset(&r,0,sizeof r);
  for(int i=0;i<M;i++) if(a->c[i]) for(int k=0;k<M;k++) if(b->c[k]){int p=i+k; int v=a->c[i]*b->c[k]; if(p>=M){p-=M; v=-v;} r.c[p]=(uint8_t)((r.c[p]+v+16)&3);} *out=r; }
/* gaussian elimination over F_2 on vectors of up to 64*21 bits: store as arrays of uint64 words */
#define W 32
typedef struct { uint64_t w[W]; } bv;
static int nwords;
int main(int argc,char**argv){
  M=atoi(argv[1]); MASK=(M==64)?~0ULL:((1ULL<<M)-1); int a=atoi(argv[2]); int t=M-a; int c1=atoi(argv[3]), c2=atoi(argv[4]);
  int p=t-c1, q=t-c2;
  int nm=0, mi[64][4]; /* minors: e_{A} e_{B} - e_{C} e_{D}  with A=q+s,B=p+s2,C=q+s2,D=p+s  (rows r1=e_{p+s}, r2=e_{q+s}) */
  for(int s=0;s<a;s++) for(int s2=s+1;s2<a;s2++){ mi[nm][0]=p+s; mi[nm][1]=q+s2; mi[nm][2]=p+s2; mi[nm][3]=q+s; nm++; }
  nwords=(nm*M+63)/64;
  uint64_t tot=1; for(int i=0;i<M;i++) tot*=3;
  double count=0; long long surv=0; int fold[64]; uint64_t E[80], f[80]; z4 P[80];
  for(uint64_t it=0;it<tot;it++){
    uint64_t c=it; int sz=0,d=0; for(int i=0;i<M;i++){fold[i]=c%3;c/=3;sz+=fold[i];if(fold[i]==1)d++;}
    if(sz!=t) continue;
    memset(E,0,sizeof E); E[0]=1; int deg=0;
    for(int r=0;r<M;r++){ if(fold[r]==1){for(int k=deg+1;k>=1;k--)E[k]^=rot(E[k-1],r);deg++;}
      else if(fold[r]==2){for(int k=deg+2;k>=2;k--)E[k]^=rot(E[k-2],2*r);deg+=2;} }
    #define G(A_,k) (((k)>=0&&(k)<=t)?A_[k]:0)
    int ok=1; for(int m=0;m<nm&&ok;m++) if(mul(G(E,mi[m][0]),G(E,mi[m][1]))^mul(G(E,mi[m][2]),G(E,mi[m][3]))) ok=0;
    if(!ok) continue;
    surv++;
    /* base point mod 4 */
    memset(P,0,sizeof P); P[0].c[0]=1; deg=0;
    for(int r=0;r<M;r++){ for(int qq=0;qq<fold[r];qq++){ int e=r+qq*M;
        for(int k=deg+1;k>=1;k--){ z4 tmp; z4mulmono(&tmp,&P[k-1],e); for(int i=0;i<M;i++) P[k].c[i]=(P[k].c[i]+tmp.c[i])&3; } deg++; } }
    z4 zero; memset(&zero,0,sizeof zero);
    #define PZ(k) (((k)>=0&&(k)<=t)?&P[k]:&zero)
    bv tau; memset(&tau,0,sizeof tau);
    for(int m=0;m<nm;m++){ z4 x,y; z4mul(&x,PZ(mi[m][0]),PZ(mi[m][1])); z4mul(&y,PZ(mi[m][2]),PZ(mi[m][3]));
      for(int i=0;i<M;i++){ int v=(x.c[i]-y.c[i]+4)&3; if(v&1){fprintf(stderr,"odd\n");return 1;} if(v==2){ int bit=m*M+i; tau.w[bit/64]|=1ULL<<(bit%64);} } }
    /* flip vectors: for single r, minor m changes by 2 g^r [f_{A-1}e_B + e_A f_{B-1} + f_{C-1} e_D + e_C f_{D-1}] mod 4 */
    bv vec[64]; int n=0;
    for(int r=0;r<M;r++) if(fold[r]==1){ uint64_t u=rot(1,r); f[0]=1; for(int k=1;k<=t;k++) f[k]=E[k]^mul(u,f[k-1]);
      bv v; memset(&v,0,sizeof v);
      for(int m=0;m<nm;m++){ int A_=mi[m][0],B_=mi[m][1],C_=mi[m][2],D_=mi[m][3];
        uint64_t x=mul(G(f,A_-1),G(E,B_))^mul(G(E,A_),G(f,B_-1))^mul(G(f,C_-1),G(E,D_))^mul(G(E,C_),G(f,D_-1));
        x=mul(u,x); for(int i=0;i<M;i++) if(x>>i&1){ int bit=m*M+i; v.w[bit/64]|=1ULL<<(bit%64);} }
      vec[n++]=v; }
    if(getenv("DUMP")){ fprintf(stderr,"F"); for(int r=0;r<M;r++) fprintf(stderr,"%d",fold[r]); fprintf(stderr," d=%d",d);
      for(int i=0;i<n;i++){ fprintf(stderr," v"); for(int w=0;w<nwords;w++) fprintf(stderr,"%016llx",(unsigned long long)vec[i].w[w]); }
      fprintf(stderr," tau"); for(int w=0;w<nwords;w++) fprintf(stderr,"%016llx",(unsigned long long)tau.w[w]); fprintf(stderr,"\n"); }
    /* solve sum_{r in B} vec_r = tau */
    int rank=0; int pivbit[64];
    for(int i=0;i<n;i++){ /* reduce vec[i] by previous pivots */
      for(int j=0;j<rank;j++){ int b=pivbit[j]; if(vec[i].w[b/64]>>(b%64)&1) for(int w=0;w<nwords;w++) vec[i].w[w]^=vec[j].w[w]; }
      int b=-1; for(int w=0;w<nwords&&b<0;w++) if(vec[i].w[w]) b=w*64+__builtin_ctzll(vec[i].w[w]);
      if(b>=0){ /* swap into position rank */ bv tmp=vec[rank]; vec[rank]=vec[i]; vec[i]=tmp; pivbit[rank]=b;
        for(int j=0;j<rank;j++) if(vec[j].w[b/64]>>(b%64)&1) for(int w=0;w<nwords;w++) vec[j].w[w]^=vec[rank].w[w];
        rank++; } }
    for(int j=0;j<rank;j++){ int b=pivbit[j]; if(tau.w[b/64]>>(b%64)&1) for(int w=0;w<nwords;w++) tau.w[w]^=vec[j].w[w]; }
    int cons=1; for(int w=0;w<nwords;w++) if(tau.w[w]) cons=0;
    if(cons) count+=(double)(1ULL<<(d-rank));
  }
  printf("M=%d a=%d line (%d,%d): mod-2 surviving folds %lld, mod-4 bad sets %.0f\n",M,a,c1,c2,surv,count);
  return 0; }
