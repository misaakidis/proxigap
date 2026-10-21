/* structured search at N=64: T = (fixed union of mu_L cosets) u (k free points from the rest); line (c1,c2) at margin a.
   Bad = all 2x2 minors vanish; prefilter in 3 embeddings mod p, verify exactly in Z[zeta_64].
   Usage: bloch64 a c1 c2 L ncos k seed     (ncos random mu_L cosets fixed) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 64
#define H 32
static int a,t,L,c1,c2,kfree,nfixed; static int fixedpts[64]; static int avail[64], navail;
static const int64_t P[3]={193,257,449}; static int64_t pw[3][N]; static int64_t E[3][40]; static int T[40];
static long long nbad=0, nfam=0, noth=0, ntested=0;
static void exact_e(int *S,int n,int64_t ex[][H]){ memset(ex,0,sizeof(int64_t)*40*H); ex[0][0]=1;
  for(int i=0;i<n;i++){ int e=S[i]%N; for(int k=i+1;k>=1;k--) for(int c=0;c<H;c++){ int64_t v=ex[k-1][c]; if(!v) continue; int pos=(c+e)%(2*H); int sg=1; if(pos>=H){pos-=H;sg=-1;} ex[k][pos]+=sg*v; } } }
static int64_t zero[H];
static int exact_minor_zero(int64_t ex[][H],int i1,int j1,int i2,int j2){ int64_t r[2*H]; memset(r,0,sizeof r);
  int64_t *A1=(i1>=0&&i1<=t)?ex[i1]:zero,*B1=(j1>=0&&j1<=t)?ex[j1]:zero,*A2=(i2>=0&&i2<=t)?ex[i2]:zero,*B2=(j2>=0&&j2<=t)?ex[j2]:zero;
  for(int x=0;x<H;x++){ if(A1[x]) for(int y=0;y<H;y++) r[x+y]+=A1[x]*B1[y]; if(A2[x]) for(int y=0;y<H;y++) r[x+y]-=A2[x]*B2[y]; }
  for(int x=0;x<H;x++) if(r[x]-r[x+H]) return 0; return 1; }
static void leaf(void){
  ntested++; int p=t-c1, q=t-c2;
  for(int s=0;s<a;s++) for(int s2=s+1;s2<a;s2++){ int i1=p+s,j1=q+s2,i2=p+s2,j2=q+s;
      for(int m=0;m<3;m++){ int64_t pp=P[m]; int64_t x1=(i1>=0&&i1<=t)?E[m][i1]:0,y1=(j1>=0&&j1<=t)?E[m][j1]:0,x2=(i2>=0&&i2<=t)?E[m][i2]:0,y2=(j2>=0&&j2<=t)?E[m][j2]:0;
        if(((x1*y1-x2*y2)%pp+pp)%pp) return; } }
  static int64_t ex[40][H]; exact_e(T,t,ex);
  for(int s=0;s<a;s++) for(int s2=s+1;s2<a;s2++) if(!exact_minor_zero(ex,p+s,q+s2,p+s2,q+s)) return;
  nbad++;
  int in[N]={0}; for(int i=0;i<t;i++) in[T[i]]=1;
  int isfam=0; int d=c2-c1;
  for(int LL=L; LL<H && !isfam; LL*=2){ if(d%LL) continue; int step=N/LL, rest=t; for(int c=0;c<step;c++){ int full=1; for(int k=0;k<LL;k++) if(!in[c+step*k]) full=0; if(full) rest-=LL; } if(rest==LL-a) isfam=1; }
  int isanti=1; for(int i=0;i<t;i++) if(!in[(T[i]+H)%N]) isanti=0;
  if(isfam||isanti) nfam++; else { noth++; if(noth<=5){ printf("NONFAMILY:"); for(int i=0;i<t;i++) printf(" %d",T[i]); printf("\n"); } }
}
static void dfs(int start,int depth){
  if(depth==t){ leaf(); return; }
  for(int i=start;i<=navail-(t-depth);i++){ int x=avail[i]; T[depth]=x; int64_t save[3][40];
    for(int m=0;m<3;m++){ memcpy(save[m],E[m],sizeof(E[m])); for(int k=depth+1;k>=1;k--) E[m][k]=(E[m][k]+pw[m][x]*E[m][k-1])%P[m]; }
    dfs(i+1,depth+1); for(int m=0;m<3;m++) memcpy(E[m],save[m],sizeof(E[m])); } }
int main(int argc,char**argv){
  a=atoi(argv[1]); c1=atoi(argv[2]); c2=atoi(argv[3]); int Lf=atoi(argv[4]); L=1; while(L<=a) L*=2; int ncos=atoi(argv[5]); kfree=atoi(argv[6]); srand(atoi(argv[7]));
  t=H-a; if(ncos*Lf+kfree!=t){ fprintf(stderr,"size mismatch %d\n",ncos*L+kfree); return 1; }
  for(int m=0;m<3;m++){ int64_t p=P[m],z=0; for(int64_t g=2;g<p;g++){ int64_t x=1,ord=0; for(int k=1;k<=N;k++){ x=x*g%p; if(x==1){ord=k;break;} } if(ord==N){z=g;break;} } pw[m][0]=1; for(int k=1;k<N;k++) pw[m][k]=pw[m][k-1]*z%p; }
  int step=N/Lf; int used[N]={0}; int cos_used[64]={0}; int nf=0;
  for(int i=0;i<ncos;i++){ int c; do{ c=rand()%step; }while(cos_used[c]); cos_used[c]=1; for(int k=0;k<Lf;k++){ used[c+step*k]=1; fixedpts[nf++]=c+step*k; } }
  navail=0; for(int x=0;x<N;x++) if(!used[x]) avail[navail++]=x;
  memset(E,0,sizeof E); for(int m=0;m<3;m++) E[m][0]=1;
  for(int i=0;i<nf;i++){ T[i]=fixedpts[i]; for(int m=0;m<3;m++) for(int k=i+1;k>=1;k--) E[m][k]=(E[m][k]+pw[m][fixedpts[i]]*E[m][k-1])%P[m]; }
  /* dfs over free points: positions nf..t-1 */
  { int depth=nf; /* reuse dfs with offset */
    /* simple: shift T so dfs fills from depth nf */
    dfs(0,depth); }
  printf("N=64 a=%d line (%d,%d) famL=%d fixed mu_Lf cosets %d free %d: tested %lld bad %lld family/antipodal %lld OTHER %lld\n",a,c1,c2,L,ncos,kfree,ntested,nbad,nfam,noth);
  return 0; }
