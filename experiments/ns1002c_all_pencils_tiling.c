/* exhaustive search: ALL pencils (both branches). For each pair of disjoint M-subsets
   B1,B2 of mu_n, the pencil is span(V1,V2); x in mu_n lies on the member [-V2(x):V1(x)].
   A tiling <=> that map has exactly N = n/M fibres, each of size M.
   Reports s = ord_0 Fh (affine branch, distinct products) or FIRST (equal products). */
#include <stdio.h>
#include <stdlib.h>
#include <complex.h>
#include <math.h>
#include <string.h>
static int n,M,N;
static double complex zpow[8192];
static void locator(int*S,double complex*V){V[0]=1;for(int i=1;i<=M;i++)V[i]=0;
  for(int k=0;k<M;k++){double complex r=zpow[S[k]];for(int i=k+1;i>=1;i--)V[i]-=r*V[i-1];}}
static double complex peval(double complex*P,int deg,double complex x){
  double complex r=0;for(int i=0;i<=deg;i++)r=r*x+P[i];return r;}
int main(int argc,char**argv){
  n=atoi(argv[1]);M=atoi(argv[2]);N=n/M;
  for(int k=0;k<n;k++)zpow[k]=cexp(2.0*I*M_PI*k/n);
  int B1[64],B2[64],rest[8192];double complex V1[70],V2[70];
  long long pairs=0,found=0,firstbr=0;int smin=99,smax=-1;
  int a[64];for(int i=0;i<M-1;i++)a[i]=i+1;
  double complex slope[8192];int cnt[8192];
  while(1){
    B1[0]=0;for(int i=0;i<M-1;i++)B1[i+1]=a[i];
    int w1=0;for(int i=0;i<M;i++)w1=(w1+B1[i])%n;
    locator(B1,V1);
    char in1[8192];memset(in1,0,n);for(int i=0;i<M;i++)in1[B1[i]]=1;
    int nr=0;for(int x=0;x<n;x++)if(!in1[x])rest[nr++]=x;
    int b[64];for(int i=0;i<M;i++)b[i]=i;
    while(1){
      for(int i=0;i<M;i++)B2[i]=rest[b[i]];
      int w2=0;for(int i=0;i<M;i++)w2=(w2+B2[i])%n;
      pairs++;locator(B2,V2);
      /* map x -> t(x) = -V1(x)/V2(x) in P^1 (member V1 + t V2 vanishes at x when t=-V1/V2) */
      int nb=0,ok=1;
      for(int x=0;x<n&&ok;x++){
        double complex u=peval(V1,M,zpow[x]),v=peval(V2,M,zpow[x]);
        double complex t; int inf=0;
        if(cabs(v)<1e-9){ if(cabs(u)<1e-9){ok=0;break;} inf=1; t=0; } else t=-u/v;
        int hit=-1;
        for(int j=0;j<nb;j++){ if(inf){ if(cimag(slope[j])>1e17){hit=j;break;} }
          else if(cimag(slope[j])<1e17 && cabs(slope[j]-t)<1e-7){hit=j;break;} }
        if(hit<0){ if(nb==N){ok=0;break;} slope[nb]= inf? (0+1e18*I) : t; cnt[nb]=1; nb++; }
        else { if(++cnt[hit]>M){ok=0;break;} }
      }
      if(ok&&nb==N){ for(int j=0;j<N;j++) if(cnt[j]!=M){ok=0;break;}
        if(ok){ found++;
          if(w1==w2) firstbr++;
          else { double complex den=((M%2==0)?1.0:-1.0)*(zpow[w1]-zpow[w2]);
                 double complex Gs[70],Fh[70];
                 for(int i=0;i<=M;i++){Gs[i]=(V1[i]-V2[i])/den;Fh[i]=V1[i]-((M%2==0)?1.0:-1.0)*zpow[w1]*Gs[i];}
                 int s=0;for(int i=M;i>=0;i--){if(cabs(Fh[i])<1e-7)s++;else break;}
                 if(s<smin)smin=s; if(s>smax)smax=s;
                 if(s!=M&&found<50){printf("NONCOSET s=%d B1=",s);for(int i=0;i<M;i++)printf("%d ",B1[i]);
                   printf("B2=");for(int i=0;i<M;i++)printf("%d ",B2[i]);printf("\n");} }
        } }
      int i=M-1;while(i>=0&&b[i]==nr-M+i)i--;
      if(i<0)break;b[i]++;for(int j=i+1;j<M;j++)b[j]=b[j-1]+1;
    }
    int i=M-2;while(i>=0&&a[i]==n-(M-1)+i)i--;
    if(i<0)break;a[i]++;for(int j=i+1;j<M-1;j++)a[j]=a[j-1]+1;
  }
  printf("n=%d M=%d N=%d: pairs=%lld tiling-pairs=%lld  first-branch=%lld  affine s in [%d,%d] (M=%d)\n",
         n,M,N,pairs,found,firstbr,smin,smax,M);
  return 0;}
