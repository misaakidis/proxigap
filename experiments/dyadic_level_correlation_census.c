// Census for section 15 of notes/DYADIC_QUADRATURE_RIGIDITY_20261113.md.
// Level correlation of power-sum conditions on subsets A of mu_N in F_p (N | p-1).
// O_h: p_j(A) = 0 for all odd j <= h (the new conditions: they see only singles, with signs).
// E_h: p_j(A) = 0 for all even j <= h (conditions on the image A^2 one level down).
// Exhaustive over all 2^N subsets by Gray code; counts per size t.
// Build: gcc -O3 -march=native -o levcorr experiments/dyadic_level_correlation_census.c
// Run:   ./levcorr 32 193   (about ten minutes per prime at N = 32; 998244353
//        serves as the characteristic-0 stand-in).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define H 6
int main(int argc,char**argv){
  int N=atoi(argv[1]); long p=atol(argv[2]);
  long g=0; for(long h=2;h<p;h++){ long z=1,b=h,e=(p-1)/N; while(e){ if(e&1)z=z*b%p; b=b*b%p; e>>=1;} long w=1; for(int i=0;i<N/2;i++) w=w*z%p; if(w==p-1){g=z;break;} }
  long pw[64][H+1]; long x=1; for(int i=0;i<N;i++){ long y=1; for(int j=0;j<=H;j++){pw[i][j]=y; y=y*x%p;} x=x*g%p; }
  long s[H+1]={0}; int in[64]={0}; int t=0;
  // flags table: for zero-mask m (bit j-1 set iff p_j==0), O_h and E_h for h=2..H
  static long cO[H+1][65],cE[H+1][65],cOE[H+1][65],cT[65];
  unsigned char tab[1<<H][H+1][2];
  for(int m=0;m<(1<<H);m++) for(int h=2;h<=H;h++){ int o=1,e=1; for(int j=1;j<=h;j++){ int z=(m>>(j-1))&1; if(j&1){ if(!z)o=0;} else { if(!z)e=0; } } tab[m][h][0]=o; tab[m][h][1]=e; }
  uint64_t tot=1ULL<<N;
  for(uint64_t k=0;k<tot;k++){
    if(k){ int i=__builtin_ctzll(k); if(in[i]){ in[i]=0; t--; for(int j=1;j<=H;j++){ s[j]-=pw[i][j]; if(s[j]<0)s[j]+=p; } } else { in[i]=1; t++; for(int j=1;j<=H;j++){ s[j]+=pw[i][j]; if(s[j]>=p)s[j]-=p; } } }
    int m=0; for(int j=1;j<=H;j++) if(!s[j]) m|=1<<(j-1);
    cT[t]++;
    if(m){ for(int h=2;h<=H;h++){ int o=tab[m][h][0], e=tab[m][h][1]; cO[h][t]+=o; cE[h][t]+=e; cOE[h][t]+=o&e; } }
  }
  for(int h=2;h<=H;h++) for(int tt=0;tt<=N;tt++) if(cOE[h][tt]||cO[h][tt]||cE[h][tt])
    printf("N=%d p=%ld h=%d t=%d total=%ld O=%ld E=%ld OE=%ld\n",N,p,h,tt,cT[tt],cO[h][tt],cE[h][tt],cOE[h][tt]);
  return 0;
}
