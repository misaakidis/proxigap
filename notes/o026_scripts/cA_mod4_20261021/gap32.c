/* Gap lemma test at N=32: all subsets T of mu_32 with |T| <= TMAX; interior runs (positions 1..t-1) of r consecutive vanishing
   e_k (exact).  Classify: explained iff T = (mu_L-invariant) u (<= L - r points) for some power of 2 L > r. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 32
#define H 16
static int TMAX; static const int64_t P[3]={97,193,449}; static int64_t pw[3][N]; static int64_t E[3][20]; static int T[20];
static long long cnt[20][3]; static int shown=0;
static int64_t ex[20][H];
static void exact_e(int n){ memset(ex,0,sizeof ex); ex[0][0]=1;
  for(int i=0;i<n;i++){ int e=T[i]; for(int k=i+1;k>=1;k--) for(int c=0;c<H;c++){ int64_t v=ex[k-1][c]; if(!v) continue; int pos=(c+e)%(2*H); int sg=1; if(pos>=H){pos-=H;sg=-1;} ex[k][pos]+=sg*v; } } }
static int explained(int n,int r,int start){ int in[N]={0}; for(int i=0;i<n;i++) in[T[i]]=1;
  for(int L=2; L<=N; L*=2){ if(L<=r) continue; int step=N/L, rest=n; for(int c=0;c<step;c++){ int full=1; for(int k=0;k<L;k++) if(!in[c+step*k]) full=0; if(full) rest-=L; }
    if(rest==n) continue;  /* need a nonempty invariant part */
    int ok=1; for(int k=start;k<start+r;k++){ int res=k%L; if(!(res>rest)) ok=0; } if(ok) return 1; } return 0; }
static void node(int n){
  if(n<3) return;
  int zp[20]; for(int k=0;k<=n;k++){ zp[k]=1; for(int m=0;m<3;m++) if(E[m][k]%P[m]) zp[k]=0; }
  int k=1; int exact_done=0;
  while(k<=n-1){ if(!zp[k]){k++;continue;} int j=k; while(j+1<=n-1&&zp[j+1]) j++; int r=j-k+1;
    if(r>=2){ if(!exact_done){ exact_e(n); exact_done=1; }
      /* exact run length */
      int kk=k; while(kk<=j){ int z=1; for(int c=0;c<H;c++) if(ex[kk][c]) z=0; if(!z) break; kk++; }
      int rr=0; int s=k; /* recompute maximal exact runs inside [k,j] */
      for(int q=k;q<=j+1;q++){ int z=0; if(q<=j){ z=1; for(int c=0;c<H;c++) if(ex[q][c]) z=0; }
        if(z) { if(rr==0) s=q; rr++; } else { if(rr>=2){ int e=explained(n,rr,s); int an=1; { int in2[N]={0}; for(int i=0;i<n;i++) in2[T[i]]=1; for(int i=0;i<n;i++) if(!in2[(T[i]+H)%N]) an=0; } int cat=e?1:(an?2:0); cnt[rr][cat]++; if(cat==0 && rr>=3 && shown<10){ shown++; printf("UNEXPLAINED run %d at %d, T =",rr,s); for(int i=0;i<n;i++) printf(" %d",T[i]); printf("\n"); } } rr=0; } }
    }
    k=j+1; } }
static void dfs(int start,int depth){
  node(depth);
  if(depth==TMAX) return;
  for(int x=start;x<N;x++){ T[depth]=x; int64_t save[3][20];
    for(int m=0;m<3;m++){ memcpy(save[m],E[m],sizeof(E[m])); for(int k=depth+1;k>=1;k--) E[m][k]=(E[m][k]+pw[m][x]*E[m][k-1])%P[m]; }
    dfs(x+1,depth+1); for(int m=0;m<3;m++) memcpy(E[m],save[m],sizeof(E[m])); } }
int main(int argc,char**argv){ TMAX=atoi(argv[1]);
  for(int m=0;m<3;m++){ int64_t p=P[m],z=0; for(int64_t g=2;g<p;g++){ int64_t x=1,ord=0; for(int k=1;k<=N;k++){ x=x*g%p; if(x==1){ord=k;break;} } if(ord==N){z=g;break;} } pw[m][0]=1; for(int k=1;k<N;k++) pw[m][k]=pw[m][k-1]*z%p; }
  memset(E,0,sizeof E); for(int m=0;m<3;m++) E[m][0]=1;
  /* by rotation symmetry fix 0 in T (every nonempty T has a rotation containing 0); counts are then per orbit-representative choice */
  T[0]=0; for(int m=0;m<3;m++) E[m][1]=1;
  dfs(1,1);
  for(int r=2;r<20;r++) if(cnt[r][0]||cnt[r][1]||cnt[r][2]) printf("run length %d: coset-explained %lld, antipodal %lld, other %lld\n",r,cnt[r][1],cnt[r][2],cnt[r][0]);
  return 0; }
