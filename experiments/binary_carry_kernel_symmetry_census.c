// Census for section 31 of notes/BINARY_CARRY_PROOF_DIRECTION_20261112.md.
// Zeros of the Fourier minors M(T,B) = det(zeta^(tb)), zeta of order N = 2^m,
// over all pairs of s-subsets T, B of Z/N that contain 0.
//
// Zero test: determinant modulo four split primes of about 31 bits, one
// embedding each.  This is exact: a nonzero minor has norm at most
// s^(sN/4) < the product of the four primes for N=16, s<=8 and N=32, s<=5.
//
// Reports the zeros failing Gale-Ryser at some level (GRfail), failing the
// class-size condition (CSfail), and with a kernel-symmetry obstruction after
// reduction to the primitive conductor (S).  With a third argument, writes
// the Gale-Ryser-feasible zeros to that file, one per line (T, B, S flag),
// for experiments/binary_carry_kernel_symmetry_audit.py --dump N FILE.
//
// Build and run (minutes at N=16 s<=8 and N=32 s<=4):
//   gcc -O2 -o census experiments/binary_carry_kernel_symmetry_census.c
//   ./census 16 6 zeros_16_6.txt
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64; typedef unsigned int u32;
static int N,m,d,s;
#define NP 4
static u32 P[NP]; static u32 pw[NP][64];
static u64 mulmod(u64 a,u64 b,u64 p){return a*b%p;}
static u64 powmod(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static int isprime(u64 n){if(n<2)return 0;for(u64 q=2;q*q<=n;q++)if(n%q==0)return 0;return 1;}
static void setup(void){
  u64 p=((1ULL<<31)/N)*N+1; int c=0;
  while(c<NP){ p-=N; if(!isprime(p))continue;
    u64 g=0; for(u64 h=2;h<200;h++){g=powmod(h,(p-1)/N,p); if(powmod(g,N/2,p)==p-1)break; g=0;}
    if(!g)continue; P[c]=p; u64 x=1; for(int i=0;i<N;i++){pw[c][i]=x;x=x*g%p;} c++; }
}
static int detzero(const int*T,const int*B,int n,int Nc){ // conductor Nc divides N: use zeta^(N/Nc)
  int st=N/Nc;
  for(int c=0;c<NP;c++){ u64 p=P[c]; u64 A[8][8];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=pw[c][((T[i]*B[j])%Nc)*st];
    int zero=0;
    for(int k=0;k<n&&!zero;k++){ int piv=-1; for(int i=k;i<n;i++)if(A[i][k]){piv=i;break;}
      if(piv<0){zero=1;break;}
      if(piv!=k)for(int j=0;j<n;j++){u64 t=A[k][j];A[k][j]=A[piv][j];A[piv][j]=t;}
      u64 inv=powmod(A[k][k],p-2,p);
      for(int i=k+1;i<n;i++){ if(!A[i][k])continue; u64 f=A[i][k]*inv%p;
        for(int j=k;j<n;j++){A[i][j]=(A[i][j]+ (p-f)*A[k][j])%p;} } }
    if(!zero)return 0; }
  return 1;
}
static int sgn(const int*a,int n){int inv=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>a[j])inv++;return inv&1?-1:1;}
static int cmpd(const void*a,const void*b){return *(int*)b-*(int*)a;}
static int cmpa(const void*a,const void*b){return *(int*)a-*(int*)b;}
// Gale-Ryser infeasible at some level r?  also first-level class-size (CS)
static void hall(const int*T,const int*B,int*grfail,int*csfail){
  *grfail=0;*csfail=0;
  for(int r=0;r<=m;r++){ int R=1<<(m-r),C=1<<r; int rs[64]={0},cs[64]={0};
    for(int i=0;i<s;i++){rs[T[i]%R]++;cs[B[i]%C]++;}
    int nr=0,nc=0,mr=0,mc=0; for(int i=0;i<R;i++){if(rs[i])nr++; if(rs[i]>mr)mr=rs[i];}
    for(int i=0;i<C;i++){if(cs[i])nc++; if(cs[i]>mc)mc=cs[i];}
    if(mr>nc||mc>nr)*csfail=1;
    qsort(cs,C,sizeof(int),cmpd); int acc=0;
    for(int k=1;k<=C;k++){ acc+=cs[k-1]; int rhs=0; for(int i=0;i<R;i++)rhs+= rs[i]<k?rs[i]:k; if(acc>rhs){*grfail=1;break;} }
  }
}
static int inset(const int*X,int n,int v){for(int i=0;i<n;i++)if(X[i]==v)return 1;return 0;}
// symmetry obstruction at conductor Nc (T,B distinct mod Nc)
static int symobs(const int*T,const int*B,int n,int Nc){
  int dc=Nc/2; long sT=0,sB=0; for(int i=0;i<n;i++){sT+=T[i];sB+=B[i];}
  int img[8],img2[8];
  for(int u=1;u<Nc;u+=2){ int ui=1; for(int k=1;k<Nc;k+=2) if((u*k)%Nc==1){ui=k;break;}
    for(int a=0;a<Nc;a++){ int ok=1; for(int i=0;i<n;i++){img[i]=(u*T[i]+a)%Nc; if(!inset(T,n,img[i])){ok=0;break;}}
      if(!ok)continue; int eT=sgn(img,n);
      for(int c=0;c<Nc;c++){ ok=1; for(int i=0;i<n;i++){img2[i]=(ui*B[i]+c)%Nc; if(!inset(B,n,img2[i])){ok=0;break;}}
        if(!ok)continue; int e=eT*sgn(img2,n);
        long ph=((long)a*c*n+(long)u*c*sT+(long)a*ui*sB)%Nc;
        if((e==1&&ph!=0)||(e==-1&&ph!=dc))return 1; } } }
  return 0;
}
static int v2(int x){int v=0;while(!(x&1)){x>>=1;v++;}return v;}
// returns 1 if S fires after primitive reduction; *coll=1 if rows/cols collide after reduction
static int symprim(const int*T,const int*B,int*coll){
  int t0=T[0],b0=B[0]; int al=m,be=m; int Tn[8],Bn[8];
  for(int i=0;i<s;i++){Tn[i]=(T[i]-t0+N)%N;Bn[i]=(B[i]-b0+N)%N; if(Tn[i]){int v=v2(Tn[i]);if(v<al)al=v;} if(Bn[i]){int v=v2(Bn[i]);if(v<be)be=v;}}
  *coll=0; if(al+be>=m){*coll=1;return 0;}
  int Nc=N>>(al+be);
  for(int i=0;i<s;i++){Tn[i]=(Tn[i]>>al)%Nc;Bn[i]=(Bn[i]>>be)%Nc;}
  for(int i=0;i<s;i++)for(int j=i+1;j<s;j++)if(Tn[i]==Tn[j]||Bn[i]==Bn[j]){*coll=1;return 0;}
  qsort(Tn,s,sizeof(int),cmpa); qsort(Bn,s,sizeof(int),cmpa);
  return symobs(Tn,Bn,s,Nc);
}
int main(int argc,char**argv){
  N=atoi(argv[1]); s=atoi(argv[2]); m=0; while((1<<m)<N)m++; d=N/2; setup();
  // enumerate subsets containing 0
  int ns=0; int (*S)[8]=malloc(sizeof(int[8])*50000000); int c[8]; c[0]=0; for(int i=1;i<s;i++)c[i]=i;
  for(;;){ memcpy(S[ns++],c,sizeof(int)*8); int i=s-1; while(i>=1&&c[i]==N-s+i)i--; if(i<1)break; c[i]++; for(int j=i+1;j<s;j++)c[j]=c[j-1]+1; }
  FILE*fo=argc>3?fopen(argv[3],"w"):NULL; long tot=0,z=0,zgr=0,zcs=0,zS=0,zHS=0,zun=0,badS=0,badH=0,zlive=0,zliveS=0; int shown=0;
  for(int i=0;i<ns;i++)for(int j=0;j<ns;j++){ tot++;
    int gr,cs,coll; hall(S[i],S[j],&gr,&cs);
    int zero=detzero(S[i],S[j],s,N);
    if(!zero){ if(gr)badH++; if(!gr){ if(symprim(S[i],S[j],&coll))badS++; } continue; }
    z++; if(gr)zgr++; if(cs)zcs++;
    int S_=symprim(S[i],S[j],&coll); if(coll&&!gr){fprintf(stderr,"collision not GR\n");}
    if(S_)zS++; if(S_&&gr)zHS++;
    if(!gr){zlive++; if(S_)zliveS++; if(fo){for(int k=0;k<s;k++)fprintf(fo,"%d ",S[i][k]);for(int k=0;k<s;k++)fprintf(fo,"%d ",S[j][k]);fprintf(fo,"%d\n",S_);}}
    if(!gr&&!S_){zun++; if(shown<12){shown++; printf("  unexplained T=");for(int k=0;k<s;k++)printf("%d ",S[i][k]);printf(" B=");for(int k=0;k<s;k++)printf("%d ",S[j][k]);printf("\n");}}
  }
  if(fo)fclose(fo);
  printf("N=%d s=%d total=%ld zeros=%ld GRfail=%ld CSfail=%ld S=%ld GR&S=%ld GRok_zeros=%ld of_which_S=%ld unexplained=%ld | nonzero_with_GRfail=%ld nonzero_with_S=%ld\n",N,s,tot,z,zgr,zcs,zS,zHS,zlive,zliveS,zun,badH,badS);
  return 0;
}
