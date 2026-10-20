// pi-adic descent certificate for DFT minors M(R,T) = det[zeta_N^{r x}], N = 2^m <= 32, pi = 1 - zeta_N.
// Node (R,Y) at conductor 2^m returns (lb, ex): ex=1 -> v_pi(M) == lb exactly (lb = INF: M == 0 exactly);
// ex=0 -> v_pi(M) >= lb. Rules (all rigorous):
//  (B) Y balanced mod every 2^j (j<m)  <=> dim_Y = V(Y)/sf(t) odd  =>  v = nu(R)   (M = V(w_R) s_{lambda(Y)}(w_R))
//      R balanced                                               =>  v = nu(Y)   (M = V(w_T) s_{lambda(R)}(w_T))
//      neither                                                  =>  v >= max(nu R, nu Y) + 1
//  (S) decimation x = 2y+eps: M = sum_{R0} +- zeta^{sum R1} M'(R0 mod N/2, Y0) M'(R1 mod N/2, Y1) (Laplace on the even columns);
//      every unit is 1 mod pi, so the pi-leading coefficient of the sum is (#exact minimal terms) mod 2.
// nu(S) = sum_{x<y in S} 2^{v2(y-x)} = v_pi(Vandermonde of zeta^S).  Depth d = number of (S) steps allowed.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define INF 100000000
typedef struct { int lb; int ex; } res;
static int popc(uint32_t x){ return __builtin_popcount(x); }
static int nu(uint32_t S,int m){ int el[32],n=0,s=0; for(int i=0;i<(1<<m);i++) if(S>>i&1) el[n++]=i;
  for(int a=0;a<n;a++) for(int b=a+1;b<n;b++){ int d=el[b]-el[a]; s+=(d&-d);} return s; }
static int balanced(uint32_t S,int m){ int M=1<<m,t=popc(S);
  for(int j=1;j<m;j++){ int P=1<<j,lo=t/P,hi=(t+P-1)/P; for(int c=0;c<P;c++){ int n=0; for(int i=c;i<M;i+=P) n+=(S>>i)&1; if(n<lo||n>hi) return 0; } }
  return 1; }
static res *memo[4]; // m=1..3 dense: index ((R*256+Y)*6+d)
static long nodes;
static res eval(int m,uint32_t R,uint32_t Y,int d){
  int t=popc(Y); if(t<=1) return (res){0,1};
  if(d>m) d=m;
  res *slot=0; if(m<=3){ slot=&memo[m][((size_t)R*256+Y)*6+d]; if(slot->ex>=0) return *slot; }
  nodes++;
  int nR=nu(R,m), nY=nu(Y,m), bR=balanced(R,m), bY=balanced(Y,m); res out;
  if(bY||bR){ int v = bY? nR : nY; if(bY&&bR&&nR!=nY){fprintf(stderr,"inconsistent nu\n");exit(5);} out=(res){v,1}; goto done; }
  int lb0=(nR>nY?nR:nY)+1;
  if(d==0){ out=(res){lb0,0}; goto done; }
  { int half=1<<(m-1); uint32_t Y0=0,Y1=0;
    for(int i=0;i<(1<<m);i++) if(Y>>i&1){ if(i&1) Y1|=1u<<(i>>1); else Y0|=1u<<(i>>1); }
    int t0=popc(Y0), el[32], n=0; for(int i=0;i<(1<<m);i++) if(R>>i&1) el[n++]=i;
    long mn=(long)INF*4; int cnt=0, inex=0, any=0;
    uint64_t comb=(t0==0)?0:((1ull<<t0)-1), lim=1ull<<n;
    while(1){
      uint32_t A=0,B=0; int col=0;
      for(int i=0;i<n;i++){ uint32_t bit=1u<<(el[i]&(half-1)); if(comb>>i&1){ if(A&bit){col=1;break;} A|=bit; } else { if(B&bit){col=1;break;} B|=bit; } }
      if(!col){ res a=eval(m-1,A,Y0,d-1), b=eval(m-1,B,Y1,d-1);
        if(!((a.ex&&a.lb>=INF)||(b.ex&&b.lb>=INF))){ any=1; long v=2L*(a.lb+b.lb); int ex=a.ex&&b.ex;
          if(v<mn){mn=v;cnt=0;inex=0;} if(v==mn){ if(ex) cnt++; else inex=1; } } }
      if(t0==0||comb==lim-1) break;
      { uint64_t c=comb&(~comb+1), r=comb+c; comb=(((r^comb)>>2)/c)|r; } if(comb>=lim) break;
    }
    if(!any){ out=(res){INF,1}; goto done; }
    if(!inex && (cnt&1)){ if(mn<lb0){fprintf(stderr,"exact below bound m=%d\n",m);exit(6);} out=(res){(int)mn,1}; goto done; }
    { long l2=mn+((!inex)?1:0); out=(res){(int)(l2>lb0?l2:lb0),0}; }
  }
done:
  if(slot) *slot=out; return out;
}
int main(int argc,char**argv){
  // usage: pidesc m Rmask   < list of T masks (decimal) ; prints: Tmask lb_0 ex_0 ... lb_m ex_m   (depth d = 0..m)
  int m=atoi(argv[1]); uint32_t R=(uint32_t)strtoul(argv[2],0,10);
  for(int k=1;k<=3;k++){ memo[k]=malloc(sizeof(res)*256*256*6); for(size_t i=0;i<256*256*6;i++) memo[k][i]=(res){0,-1}; }
  int dl[8],nd=0; if(argc>3){ char*p=argv[3]; while(*p){ dl[nd++]=atoi(p); while(*p&&*p!=',')p++; if(*p)p++; } } else { for(int d=0;d<=m;d++) dl[nd++]=d; }
  unsigned long T;
  while(scanf("%lu",&T)==1){
    printf("%lu",T);
    for(int q=0; q<nd; q++){ res r=eval(m,R,(uint32_t)T,dl[q]); printf(" %d %d", r.lb>=INF?-1:r.lb, r.ex); }
    printf("\n");
  }
  fprintf(stderr,"nodes %ld\n",nodes);
  return 0; }
