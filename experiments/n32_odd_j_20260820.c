/* n=32, rate 1/2, rung 2:  kappa=16, s0=18, m=|T|=14.
   F_j = { T subset mu_32, |T|=14, e_j(T)=0 } in Z[zeta_32] = Z[x]/(x^16+1)  (CORRECT ring: Phi_32 = x^16+1)
   Phi(T) = +/- e_{j+1}(T);  we report |Phi(F_j)| = #distinct values.
   416-A predicts F_j = EMPTY for every EVEN j (m=14=1110_2, every even j<=14 is a submask). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define N 32
#define M 14
#define D 16
static int32_t E[M+2][D];
#define HB 21
#define HS (1u<<HB)
static uint64_t *tab[M+2];
static uint32_t cnt[M+2];
static long long fcnt[M+2];
static long long leaves=0;

static inline void mac(int32_t *dst,const int32_t *src,int t,int sg){
  int r=t&31;
  if(r<D){ for(int i=0;i<D-r;i++) dst[i+r]+=sg*src[i];
           for(int i=D-r;i<D;i++) dst[i-(D-r)]-=sg*src[i]; }
  else   { r-=D;
           for(int i=0;i<D-r;i++) dst[i+r]-=sg*src[i];
           for(int i=D-r;i<D;i++) dst[i-(D-r)]+=sg*src[i]; }
}
static inline uint64_t hsh(const int32_t*v){
  uint64_t h=1469598103934665603ULL;
  for(int i=0;i<D;i++){h^=(uint32_t)v[i];h*=1099511628211ULL;}
  return h?h:1;
}
static void ins(int j,const int32_t*v){
  uint64_t h=hsh(v);uint32_t p=(uint32_t)(h>>(64-HB));
  while(tab[j][p]){ if(tab[j][p]==h)return; p=(p+1)&(HS-1);} 
  tab[j][p]=h;cnt[j]++;
}
static void rec(int dep,int st){
  if(dep==M){
    leaves++;
    if(!(leaves&0x3FFFFFFll)) { fprintf(stderr,"  %lld leaves\n",leaves); }
    for(int j=1;j<M;j++){
      const int32_t*e=E[j];int z=1;
      for(int i=0;i<D;i++) if(e[i]){z=0;break;}
      if(z){ fcnt[j]++; ins(j,E[j+1]); }
    }
    return;
  }
  int hi=N-(M-dep);
  for(int t=st;t<=hi;t++){
    for(int i=dep+1;i>=1;i--) mac(E[i],E[i-1],t,1);
    rec(dep+1,t+1);
    for(int i=1;i<=dep+1;i++) mac(E[i],E[i-1],t,-1);
  }
}
int main(void){
  for(int j=0;j<=M+1;j++) tab[j]=calloc(HS,8);
  E[0][0]=1;
  rec(0,0);
  printf("n=32 kappa=16 s0=18 m=14   crystal C(16,7)=11440   ladder (3^8-1)/2=3280\n");
  printf("leaves=%lld (expect 471435600)\n",leaves);
  printf(" %3s %5s %14s %14s\n","j","par","|F_j|","|Phi(F_j)|");
  for(int j=1;j<M;j++)
    printf(" %3d %5s %14lld %14u\n",j,(j&1)?"odd":"EVEN",fcnt[j],cnt[j]);
  return 0;
}
