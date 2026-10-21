/* Exact bad sets of every monomial line at N=32, margin a (t=16-a), via DFS over t-subsets with e_k evaluated in
   3 (prime, embedding) pairs (prefilter), then exact verification in Z[zeta_32] for survivors.
   For each line record: #bad, #antipodal bad, #bad in coset family F_L (U union of mu_L cosets, |T'| = L - a, L = least pow2 > a),
   #bad outside both.  Usage: bloch32 a */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 32
#define H 16
static int a,t,L;
static const int64_t P[3]={97,193,449};
static int64_t z[3]; static int64_t pw[3][N];
static int64_t E[3][20]; static int T[20];
static int nl; static int lc1[200],lc2[200];
static long long bad[200],anti[200],fam[200],other[200];
static int64_t mulmod(int64_t x,int64_t y,int64_t p){return (x*y)%p;}
/* exact Z[zeta] e-vector */
static void exact_e(int *S,int n,int64_t ex[][H]){
  memset(ex,0,sizeof(int64_t)*20*H); ex[0][0]=1;
  for(int i=0;i<n;i++){ int e=S[i]%N; for(int k=i+1;k>=1;k--){ /* ex[k] += zeta^e * ex[k-1] */
      for(int c=0;c<H;c++){ int64_t v=ex[k-1][c]; if(!v) continue; int pos=c+e; int sg=1; pos%=2*H; if(pos>=H){pos-=H;sg=-1;} ex[k][pos]+=sg*v; } } } }
static int exact_minor_zero(int64_t ex[][H],int i1,int j1,int i2,int j2){ /* e_i1 e_j1 - e_i2 e_j2 == 0 */
  int64_t r[2*H]; memset(r,0,sizeof r);
  #define GET(k) ((k)>=0&&(k)<=t?ex[k]:zero)
  static int64_t zero[H];
  int64_t *A1=GET(i1),*B1=GET(j1),*A2=GET(i2),*B2=GET(j2);
  for(int x=0;x<H;x++){ if(A1[x]) for(int y=0;y<H;y++) r[x+y]+=A1[x]*B1[y]; if(A2[x]) for(int y=0;y<H;y++) r[x+y]-=A2[x]*B2[y]; }
  for(int x=0;x<H;x++) if(r[x]-r[x+H]) return 0; return 1; }
static void leaf(void){
  for(int l=0;l<nl;l++){
    int c1=lc1[l],c2=lc2[l]; int p=t-c1, q=t-c2; int ok=1;
    for(int s=0;s<a&&ok;s++) for(int s2=s+1;s2<a&&ok;s2++){
      int i1=p+s,j1=q+s2,i2=p+s2,j2=q+s;
      for(int m=0;m<3&&ok;m++){ int64_t pp=P[m];
        int64_t x1=(i1>=0&&i1<=t)?E[m][i1]:0, y1=(j1>=0&&j1<=t)?E[m][j1]:0, x2=(i2>=0&&i2<=t)?E[m][i2]:0, y2=(j2>=0&&j2<=t)?E[m][j2]:0;
        if(((x1*y1-x2*y2)%pp+pp)%pp) ok=0; } }
    if(!ok) continue;
    static int64_t ex[20][H]; exact_e(T,t,ex);
    for(int s=0;s<a&&ok;s++) for(int s2=s+1;s2<a&&ok;s2++) if(!exact_minor_zero(ex,p+s,q+s2,p+s2,q+s)) ok=0;
    if(!ok) continue;
    bad[l]++;
    int in[N]={0}; for(int i=0;i<t;i++) in[T[i]]=1;
    int isanti=1; for(int i=0;i<t;i++) if(!in[(T[i]+H)%N]) isanti=0;
    int isfam=0; int d=lc2[l]-lc1[l];
    for(int LL=L; LL<=N && !isfam; LL*=2){ if(d%LL) continue; int step=N/LL, rest=t;
      for(int c=0;c<step;c++){ int full=1; for(int k=0;k<LL;k++) if(!in[c+step*k]) full=0; if(full) rest-=LL; }
      if(rest==LL-a && rest<t) isfam=1; }
    if(isanti) anti[l]++; if(isfam) fam[l]++; if(!isanti&&!isfam) other[l]++;
  } }
static void dfs(int start,int depth){
  if(depth==t){ leaf(); return; }
  for(int x=start;x<=N-(t-depth);x++){
    T[depth]=x; int64_t save[3][20];
    for(int m=0;m<3;m++){ memcpy(save[m],E[m],sizeof(E[m])); int64_t zx=pw[m][x];
      for(int k=depth+1;k>=1;k--) E[m][k]=(E[m][k]+mulmod(zx,E[m][k-1],P[m]))%P[m]; }
    dfs(x+1,depth+1);
    for(int m=0;m<3;m++) memcpy(E[m],save[m],sizeof(E[m]));
  } }
int main(int argc,char**argv){
  a=atoi(argv[1]); t=H-a; L=1; while(L<=a) L*=2;
  for(int m=0;m<3;m++){ int64_t p=P[m]; for(int64_t g=2;g<p;g++){ int64_t x=1; int ord=0; for(int k=1;k<=N;k++){ x=x*g%p; if(x==1){ord=k;break;} } if(ord==N){z[m]=g;break;} }
    pw[m][0]=1; for(int k=1;k<N;k++) pw[m][k]=pw[m][k-1]*z[m]%p; }
  nl=0; if(argc>2){ for(int i=2;i+1<argc;i+=2){ lc1[nl]=atoi(argv[i]); lc2[nl]=atoi(argv[i+1]); nl++; } }
  else for(int c1=0;c1<t+a;c1++) for(int c2=c1+1;c2<t+a;c2++){ lc1[nl]=c1; lc2[nl]=c2; nl++; }
  memset(E,0,sizeof E); for(int m=0;m<3;m++) E[m][0]=1;
  dfs(0,0);
  long long tb=0,ta=0,tf=0,to=0; int nbadlines=0;
  for(int l=0;l<nl;l++){ if(bad[l]){ nbadlines++; printf("a=%d line (%d,%d) d=%d: bad %lld antipodal %lld family %lld other %lld\n",a,lc1[l],lc2[l],lc2[l]-lc1[l],bad[l],anti[l],fam[l],other[l]); }
    tb+=bad[l]; ta+=anti[l]; tf+=fam[l]; to+=other[l]; }
  printf("SUMMARY a=%d L=%d lines with bad sets %d of %d; total bad %lld antipodal %lld family %lld other %lld\n",a,L,nbadlines,nl,tb,ta,tf,to);
  return 0; }
