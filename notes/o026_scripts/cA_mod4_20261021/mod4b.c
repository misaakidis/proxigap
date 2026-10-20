// N=32 (H=16): for |T| = t and window e_j:
//   exact  = #{T : e_j(T) = 0 in Z[zeta_32]}  (detected mod a 61-bit prime p = 1 mod 32 at embedding zeta->w, hits re-verified
//            at embeddings w^3, w^5, w^7 (all 4 = generators of Gal mod complex conj. would need 8; a nonzero algebraic integer
//            vanishing at 4 embeddings mod p is a 1/p^4 event)
//   mod4   = #{T : e_j(T) = 0 mod 4 Z[zeta_32]} = sum over folds passing mod 2 of 2^{d-rho} [consistent]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 32
#define H 16
typedef unsigned __int128 u128;
static uint64_t P;
static inline uint64_t mm(uint64_t a,uint64_t b){return (uint64_t)((u128)a*b%P);}
static uint64_t pw(uint64_t a,uint64_t e){uint64_t r=1;while(e){if(e&1)r=mm(r,a);a=mm(a,a);e>>=1;}return r;}
static int isprime(uint64_t p){ uint64_t d=p-1; int s=0; while(!(d&1)){d>>=1;s++;} uint64_t B[7]={2,3,5,7,11,13,17}; uint64_t sv=P; P=p;
  for(int i=0;i<7;i++){ uint64_t x=pw(B[i],d); if(x==1||x==p-1) continue; int c=1; for(int r=1;r<s;r++){x=mm(x,x); if(x==p-1){c=0;break;}} if(c){P=sv;return 0;} } P=sv; return 1; }
int T,J;
static int ep[40][H];
static inline void addmon4(int *v,int e,int c){ e&=N-1; if(e<H) v[e]=(v[e]+c)&3; else v[e-H]=(v[e-H]-c)&3; }
static void epoly4(const int *ex,int n,int jmax){ memset(ep,0,sizeof(ep)); ep[0][0]=1;
  for(int a=0;a<n;a++){ int e=ex[a]; for(int k=(a+1<jmax?a+1:jmax);k>=1;k--) for(int i=0;i<H;i++) if(ep[k-1][i]) addmon4(ep[k],e+i,ep[k-1][i]); } }
static int rankf2(uint32_t *rows,int n){ uint32_t b[40]; int nb=0;
  for(int i=0;i<n;i++){ uint32_t x=rows[i]; for(int k=0;k<nb;k++){ if((x^b[k])<x) x^=b[k]; }
    if(x){ int k=nb++; b[k]=x; while(k>0 && b[k]>b[k-1]){uint32_t t=b[k];b[k]=b[k-1];b[k-1]=t;k--;} } } return nb; }
static uint64_t W[N], Wu[4][N];
static int verify(const int *ex,int m){ // check e_J = 0 at embeddings u=3,5,7 (and 9..15 odd up to conj) mod P
  static const int us[7]={3,5,7,9,11,13,15};
  for(int q=0;q<7;q++){ uint64_t E[40]; memset(E,0,sizeof(E)); E[0]=1;
    for(int a=0;a<m;a++){ uint64_t x=W[(us[q]*ex[a])&(N-1)]; for(int k=(a+1<J?a+1:J);k>=1;k--){ E[k]+=mm(x,E[k-1]); if(E[k]>=P)E[k]-=P; } }
    if(E[J]) return 0; }
  return 1; }
int main(int argc,char**argv){
  T=atoi(argv[1]); J=atoi(argv[2]);
  for(uint64_t p=(1ULL<<61)-1;;p-=2){ if(p%64==1 && isprime(p)){P=p;break;} }
  uint64_t g; for(uint64_t c=2;;c++){ g=pw(c,(P-1)/N); if(pw(g,N/2)==P-1) break; }
  W[0]=1; for(int i=1;i<N;i++) W[i]=mm(W[i-1],g);
  long long exact=0,mod4=0,nf=0,pass2=0; long long exact_by_d[H+1]={0}, mod4_by_d[H+1]={0};
  uint64_t tot=1; for(int i=0;i<H;i++) tot*=3;
  int fold[H];
  for(uint64_t code=0;code<tot;code++){
    uint64_t c=code; int sz=0,d=0; for(int i=0;i<H;i++){ fold[i]=c%3; c/=3; sz+= fold[i]; if(fold[i]==1) d++; }
    if(sz!=T) continue; nf++;
    int ex[40],n=0,S1[H],ns=0;
    for(int i=0;i<H;i++) if(fold[i]==1){ S1[ns++]=i; ex[n++]=i; }
    for(int i=0;i<H;i++) if(fold[i]==2){ ex[n++]=i; ex[n++]=i+H; }
    // ---- mod 4 count
    epoly4(ex,n,J);
    int ok=1; for(int i=0;i<H;i++) if(ep[J][i]&1){ok=0;break;}
    if(ok){ pass2++;
      uint32_t rows[H+1], tg=0; for(int i=0;i<H;i++) if((ep[J][i]>>1)&1) tg|=1u<<i;
      static int sv[40][H]; memcpy(sv,ep,sizeof(sv));
      for(int a=0;a<ns;a++){ int e2[40],m=0; for(int b=0;b<n;b++) if(b!=a) e2[m++]=ex[b];
        epoly4(e2,m,J-1); int v[H]; memset(v,0,sizeof(v)); for(int i=0;i<H;i++) if(ep[J-1][i]) addmon4(v,S1[a]+i,ep[J-1][i]);
        uint32_t r=0; for(int i=0;i<H;i++) if(v[i]&1) r|=1u<<i; rows[a]=r; }
      memcpy(ep,sv,sizeof(sv));
      int rho=rankf2(rows,ns); rows[ns]=tg; if(rankf2(rows,ns+1)==rho){ mod4+=1LL<<(d-rho); mod4_by_d[d]+=1LL<<(d-rho); }
    }
    // ---- exact count: Gray code over signs, E(y) mod P at zeta->w
    uint64_t E[40]; memset(E,0,sizeof(E)); E[0]=1;
    int cur[40]; memcpy(cur,ex,sizeof(int)*n);
    for(int a=0;a<n;a++){ uint64_t x=W[cur[a]&(N-1)]; for(int k=(a+1<J?a+1:J);k>=1;k--){ E[k]+=mm(x,E[k-1]); if(E[k]>=P)E[k]-=P; } }
    for(uint32_t s=0;;s++){
      if(E[J]==0 && verify(cur,n)){ exact++; exact_by_d[d]++; }
      if(s+1==(1u<<ns)) break;
      int a=__builtin_ctz(s+1);            // flip single a: x -> -x
      uint64_t x=W[cur[a]&(N-1)];
      // divide by (1 + x y): E'_k = E_k - x E'_{k-1}
      uint64_t F[40]; F[0]=1; for(int k=1;k<=J;k++){ uint64_t t=mm(x,F[k-1]); F[k]=E[k]>=t?E[k]-t:E[k]+P-t; }
      // multiply by (1 - x y): E_k = F_k - x F_{k-1}
      for(int k=J;k>=1;k--){ uint64_t t=mm(x,F[k-1]); E[k]=F[k]>=t?F[k]-t:F[k]+P-t; } E[0]=1;
      cur[a]^=H;
    }
  }
  printf("N=32 t=%d j=%d: folds %lld, pass mod 2 %lld, exact %lld, mod4 %lld\n",T,J,nf,pass2,exact,mod4);
  printf(" by d (singles): d exact mod4\n"); for(int d=0;d<=H;d++) if(exact_by_d[d]||mod4_by_d[d]) printf("  %2d %10lld %10lld\n",d,exact_by_d[d],mod4_by_d[d]);
  return 0; }
