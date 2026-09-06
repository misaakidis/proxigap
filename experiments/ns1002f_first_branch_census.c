/* First branch: pencils through two disjoint M-blocks of mu_n with EQUAL products.
   Report (r, deg Etil) where r = number of full M-fibres in mu_n, E = V2 - V1,
   s' = ord_0 E, deg Etil = deg E - s'.  S22 predicts deg E = M - s', deg Etil = M - 2s',
   and conjectures deg Etil = 0 (dihedral) for large r. */
#include <stdio.h>
#include <stdlib.h>
#include <complex.h>
#include <math.h>
#include <string.h>
static int n,M;
static double complex zpow[8192];
static void locator(int*S,double complex*V){V[0]=1;for(int i=1;i<=M;i++)V[i]=0;
  for(int k=0;k<M;k++){double complex r=zpow[S[k]];for(int i=k+1;i>=1;i--)V[i]-=r*V[i-1];}}
static double complex peval(double complex*P,int deg,double complex x){
  double complex r=0;for(int i=0;i<=deg;i++)r=r*x+P[i];return r;}
static long long tab[80][80];
int main(int argc,char**argv){
  n=atoi(argv[1]);M=atoi(argv[2]);
  for(int k=0;k<n;k++)zpow[k]=cexp(2.0*I*M_PI*k/n);
  memset(tab,0,sizeof(tab));
  int B1[64],B2[64],rest[8192];double complex V1[70],V2[70],E[70];
  double complex slope[8192];int cnt[8192];
  int a[64];for(int i=0;i<M-1;i++)a[i]=i+1;
  while(1){
    B1[0]=0;for(int i=0;i<M-1;i++)B1[i+1]=a[i];
    int w1=0;for(int i=0;i<M;i++)w1=(w1+B1[i])%n;locator(B1,V1);
    char in1[8192];memset(in1,0,n);for(int i=0;i<M;i++)in1[B1[i]]=1;
    int nr=0;for(int x=0;x<n;x++)if(!in1[x])rest[nr++]=x;
    int b[64];for(int i=0;i<M;i++)b[i]=i;
    while(1){
      for(int i=0;i<M;i++)B2[i]=rest[b[i]];
      int w2=0;for(int i=0;i<M;i++)w2=(w2+B2[i])%n;
      if(w2==w1){
        locator(B2,V2);
        for(int i=0;i<=M;i++)E[i]=V2[i]-V1[i];
        int nb=0;
        for(int x=0;x<n;x++){
          double complex u=peval(V1,M,zpow[x]),v=peval(E,M,zpow[x]);
          int inf=0;double complex t=0;
          if(cabs(v)<1e-9){ if(cabs(u)<1e-9) continue; inf=1;} else t=-u/v;
          int hit=-1;
          for(int j=0;j<nb;j++){ if(inf){if(cimag(slope[j])>1e17){hit=j;break;}}
            else if(cimag(slope[j])<1e17&&cabs(slope[j]-t)<1e-7){hit=j;break;} }
          if(hit<0){slope[nb]= inf?(0+1e18*I):t;cnt[nb]=1;nb++;}else cnt[hit]++;
        }
        int r=0;for(int j=0;j<nb;j++)if(cnt[j]==M)r++;
        int dE=M;while(dE>=0&&cabs(E[M-dE])<1e-9)dE--;      /* deg E */
        int sp=0;for(int i=M;i>=0;i--){if(cabs(E[i])<1e-9)sp++;else break;}
        int dEt=dE-sp; if(r<80&&dEt>=0&&dEt<80)tab[r][dEt]++;
      }
      int i=M-1;while(i>=0&&b[i]==nr-M+i)i--;
      if(i<0)break;b[i]++;for(int j=i+1;j<M;j++)b[j]=b[j-1]+1;
    }
    int i=M-2;while(i>=0&&a[i]==n-(M-1)+i)i--;
    if(i<0)break;a[i]++;for(int j=i+1;j<M-1;j++)a[j]=a[j-1]+1;
  }
  printf("FIRST BRANCH n=%d M=%d : (r, deg Etil) -> count\n",n,M);
  for(int r=0;r<80;r++)for(int d=0;d<80;d++)if(tab[r][d])printf("   r=%2d degEtil=%2d : %lld\n",r,d,tab[r][d]);
  return 0;}
