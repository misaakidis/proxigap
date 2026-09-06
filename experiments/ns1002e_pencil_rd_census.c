/* For every pencil through two disjoint M-blocks of mu_n with distinct products,
   report (r, d): r = number of full M-fibres inside mu_n, d = M - ord_0(Fh).
   Tests NS1002 S24: r >= 2a forces a | d for odd a>=3.  */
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
static long long tab[64][64];
int main(int argc,char**argv){
  n=atoi(argv[1]);M=atoi(argv[2]);
  for(int k=0;k<n;k++)zpow[k]=cexp(2.0*I*M_PI*k/n);
  memset(tab,0,sizeof(tab));
  int B1[64],B2[64],rest[8192];double complex V1[70],V2[70],Fh[70],Gs[70];
  double sgn=(M%2==0)?1.0:-1.0;
  int a[64];for(int i=0;i<M-1;i++)a[i]=i+1;
  while(1){
    B1[0]=0;for(int i=0;i<M-1;i++)B1[i+1]=a[i];
    int w1=0;for(int i=0;i<M;i++)w1=(w1+B1[i])%n; locator(B1,V1);
    char in1[8192];memset(in1,0,n);for(int i=0;i<M;i++)in1[B1[i]]=1;
    int nr=0;for(int x=0;x<n;x++)if(!in1[x])rest[nr++]=x;
    int b[64];for(int i=0;i<M;i++)b[i]=i;
    while(1){
      for(int i=0;i<M;i++)B2[i]=rest[b[i]];
      int w2=0;for(int i=0;i<M;i++)w2=(w2+B2[i])%n;
      if(w2!=w1){
        locator(B2,V2);
        double complex den=sgn*(zpow[w1]-zpow[w2]);
        for(int i=0;i<=M;i++){Gs[i]=(V1[i]-V2[i])/den;Fh[i]=V1[i]-sgn*zpow[w1]*Gs[i];}
        int cnt[8192];memset(cnt,0,n*sizeof(int));int ok=1;
        for(int x=0;x<n;x++){
          double complex fv=peval(Fh,M,zpow[x]),ev=peval(Gs,M,zpow[x]);
          if(cabs(ev)<1e-9)continue;
          double complex q=-fv/(sgn*ev);
          if(fabs(cabs(q)-1.0)>1e-7)continue;
          double th=carg(q)*n/(2.0*M_PI),rr=round(th);
          if(fabs(th-rr)>1e-5)continue;
          int kk=((int)rr%n+n)%n;cnt[kk]++;
        }
        int r=0;for(int k=0;k<n;k++)if(cnt[k]==M)r++;
        int s=0;for(int i=M;i>=0;i--){if(cabs(Fh[i])<1e-7)s++;else break;}
        int d=M-s; if(r<64&&d<64) tab[r][d]++;
      }
      int i=M-1;while(i>=0&&b[i]==nr-M+i)i--;
      if(i<0)break;b[i]++;for(int j=i+1;j<M;j++)b[j]=b[j-1]+1;
    }
    int i=M-2;while(i>=0&&a[i]==n-(M-1)+i)i--;
    if(i<0)break;a[i]++;for(int j=i+1;j<M-1;j++)a[j]=a[j-1]+1;
  }
  printf("n=%d M=%d : (r,d) -> count   [S24 predicts a|d whenever 3<=a odd <= r/2]\n",n,M);
  for(int r=0;r<64;r++)for(int d=0;d<64;d++) if(tab[r][d]) printf("   r=%2d d=%2d : %lld\n",r,d,tab[r][d]);
  return 0;}
