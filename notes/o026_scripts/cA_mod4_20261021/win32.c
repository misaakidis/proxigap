// N=32, |T|=t, window D = e_j e_jp - e_{j-1} e_{jp+1}. exact zeros (mod 61-bit prime, 8 embeddings) vs mod-4 count via fold formula.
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
int T,J,JP,KM;
typedef struct { int v[H]; } Z4;  // element of Z/4[x]/(x^16+1)
static inline void addmon(Z4 *a,int e,int c){ e&=N-1; if(e<H) a->v[e]=(a->v[e]+c)&3; else a->v[e-H]=(a->v[e-H]-c)&3; }
static Z4 zmul(Z4 a,Z4 b){ Z4 r; memset(&r,0,sizeof r); for(int i=0;i<H;i++) if(a.v[i]) for(int k=0;k<H;k++) if(b.v[k]) addmon(&r,i+k,a.v[i]*b.v[k]); return r; }
static Z4 zsub(Z4 a,Z4 b){ for(int i=0;i<H;i++) a.v[i]=(a.v[i]-b.v[i])&3; return a; }
static Z4 zadd(Z4 a,Z4 b){ for(int i=0;i<H;i++) a.v[i]=(a.v[i]+b.v[i])&3; return a; }
static Z4 EP[40];
static void epoly4(const int *ex,int n){ memset(EP,0,sizeof(EP)); EP[0].v[0]=1;
  for(int a=0;a<n;a++){ int e=ex[a]; for(int k=(a+1<KM?a+1:KM);k>=1;k--) for(int i=0;i<H;i++) if(EP[k-1].v[i]) addmon(&EP[k],e+i,EP[k-1].v[i]); } }
static Z4 getE(int k){ Z4 z; memset(&z,0,sizeof z); if(k<0||k>KM) return z; return EP[k]; }
static Z4 window(void){ return zsub(zmul(getE(J),getE(JP)),zmul(getE(J-1),getE(JP+1))); }
static int rankf2(uint32_t *rows,int n){ uint32_t b[40]; int nb=0;
  for(int i=0;i<n;i++){ uint32_t x=rows[i]; for(int k=0;k<nb;k++){ if((x^b[k])<x) x^=b[k]; }
    if(x){ int k=nb++; b[k]=x; while(k>0 && b[k]>b[k-1]){uint32_t t=b[k];b[k]=b[k-1];b[k-1]=t;k--;} } } return nb; }
static uint64_t W[N];
static uint64_t winp(const uint64_t *E){ // D mod P
  uint64_t a=(J>=0&&J<=T)?E[J]:0, b=(JP>=0&&JP<=T)?E[JP]:0, c=(J-1>=0&&J-1<=T)?E[J-1]:0, d=(JP+1>=0&&JP+1<=T)?E[JP+1]:0;
  uint64_t x=mm(a,b), y=mm(c,d); return x>=y?x-y:x+P-y; }
static int verify(const int *ex,int m){ static const int us[7]={3,5,7,9,11,13,15};
  for(int q=0;q<7;q++){ uint64_t E[40]; memset(E,0,sizeof(E)); E[0]=1;
    for(int a=0;a<m;a++){ uint64_t x=W[(us[q]*ex[a])&(N-1)]; for(int k=(a+1<T?a+1:T);k>=1;k--){ E[k]+=mm(x,E[k-1]); if(E[k]>=P)E[k]-=P; } }
    if(winp(E)) return 0; } return 1; }
int main(int argc,char**argv){
  T=atoi(argv[1]); J=atoi(argv[2]); JP=atoi(argv[3]); KM=T;
  for(uint64_t p=(1ULL<<61)-1;;p-=2){ if(p%64==1 && isprime(p)){P=p;break;} }
  uint64_t g; for(uint64_t c=2;;c++){ g=pw(c,(P-1)/N); if(pw(g,N/2)==P-1) break; }
  W[0]=1; for(int i=1;i<N;i++) W[i]=mm(W[i-1],g);
  long long exact=0,mod4=0,nf=0; long long ex_d[H+1]={0}, m4_d[H+1]={0};
  uint64_t tot=1; for(int i=0;i<H;i++) tot*=3; int fold[H];
  for(uint64_t code=0;code<tot;code++){
    uint64_t c=code; int sz=0,d=0; for(int i=0;i<H;i++){ fold[i]=c%3; c/=3; sz+=fold[i]; if(fold[i]==1) d++; }
    if(sz!=T) continue; nf++;
    int ex[40],n=0,S1[H],ns=0;
    for(int i=0;i<H;i++) if(fold[i]==1){ S1[ns++]=i; ex[n++]=i; }
    for(int i=0;i<H;i++) if(fold[i]==2){ ex[n++]=i; ex[n++]=i+H; }
    epoly4(ex,n); Z4 D0=window();
    int ok=1; for(int i=0;i<H;i++) if(D0.v[i]&1){ok=0;break;}
    if(ok){
      Z4 Ep[40]; memcpy(Ep,EP,sizeof(EP));
      uint32_t rows[H+1], tg=0; for(int i=0;i<H;i++) if((D0.v[i]>>1)&1) tg|=1u<<i;
      for(int a=0;a<ns;a++){ // c_k^{(r)} = zeta^r e_{k-1}(T+ - x_r);  dD = c_j e_jp + e_j c_jp - c_{j-1} e_{jp+1} - e_{j-1} c_{jp+1}
        int e2[40],m=0; for(int b=0;b<n;b++) if(b!=a) e2[m++]=ex[b];
        epoly4(e2,m); Z4 Em[40]; memcpy(Em,EP,sizeof(EP));
        #define CK(k) ({ Z4 z_; memset(&z_,0,sizeof z_); if((k)-1>=0 && (k)-1<=KM) { for(int i_=0;i_<H;i_++) if(Em[(k)-1].v[i_]) addmon(&z_,S1[a]+i_,Em[(k)-1].v[i_]); } z_; })
        #define EE(k) ({ Z4 z_; memset(&z_,0,sizeof z_); if((k)>=0&&(k)<=KM) z_=Ep[k]; z_; })
        Z4 dD=zsub(zadd(zmul(CK(J),EE(JP)),zmul(EE(J),CK(JP))), zadd(zmul(CK(J-1),EE(JP+1)),zmul(EE(J-1),CK(JP+1))));
        uint32_t r=0; for(int i=0;i<H;i++) if(dD.v[i]&1) r|=1u<<i; rows[a]=r; }
      int rho=rankf2(rows,ns); rows[ns]=tg; if(rankf2(rows,ns+1)==rho){ mod4+=1LL<<(d-rho); m4_d[d]+=1LL<<(d-rho); }
    }
    uint64_t E[40]; memset(E,0,sizeof(E)); E[0]=1; int cur[40]; memcpy(cur,ex,sizeof(int)*n);
    for(int a=0;a<n;a++){ uint64_t x=W[cur[a]&(N-1)]; for(int k=(a+1<T?a+1:T);k>=1;k--){ E[k]+=mm(x,E[k-1]); if(E[k]>=P)E[k]-=P; } }
    for(uint32_t s=0;;s++){
      if(winp(E)==0 && verify(cur,n)){ exact++; ex_d[d]++; }
      if(s+1==(1u<<ns)) break;
      int a=__builtin_ctz(s+1); uint64_t x=W[cur[a]&(N-1)];
      uint64_t F[40]; F[0]=1; for(int k=1;k<=T;k++){ uint64_t t2=mm(x,F[k-1]); F[k]=E[k]>=t2?E[k]-t2:E[k]+P-t2; }
      for(int k=T;k>=1;k--){ uint64_t t2=mm(x,F[k-1]); E[k]=F[k]>=t2?F[k]-t2:F[k]+P-t2; } E[0]=1; cur[a]^=H; }
  }
  printf("N=32 t=%d window (%d,%d): exact %lld, mod4 %lld\n",T,J,JP,exact,mod4);
  for(int d=0;d<=H;d++) if(ex_d[d]||m4_d[d]) printf("   d=%2d exact %9lld mod4 %9lld\n",d,ex_d[d],m4_d[d]);
  return 0; }
