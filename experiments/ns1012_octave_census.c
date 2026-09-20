// ns1012_octave_census.c - build: gcc -O2 -march=native -DNN=16 ns1012_octave_census.c -o oct && ./oct   (NN = 8, 16, 32; NN=32 takes ~15 min)
// Exact census of vanishing records e_j(T), 0<j<|T|, T subset of mu_NN containing the point 1, classified by the
// octave decomposition: structural (j not representable), intra-octave (one representation), interference (>=2).
// Exactness: two 31-bit primes = 1 mod 32; a false zero needs both (prob ~ 2^-62 per test).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#ifndef NN
#define NN 16
#endif
typedef uint64_t u64; typedef uint32_t u32;
static const u64 P[2]={2013265921ULL,1811939329ULL};
static u64 pw(u64 a,u64 e,u64 p){u64 r=1;a%=p;while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static u64 root[2][NN]; static u64 c[2][NN+2];
static int lg(int x){int l=0;while((1<<l)<x)l++;return l;}
#define LV 6
static long long cnt[NN+1][3]; static long long setsWith[NN+1][3]; static long long byj[NN+1][NN+1][3];
static long long byoct[LV+1][LV+1];   // interference zeros by (lowest nonempty octave, highest nonempty octave below top)
static long long nsets[NN+1];
int main(){
  for(int i=0;i<2;i++){u64 p=P[i],g=0;for(u64 a=2;;a++){g=pw(a,(p-1)/NN,p);if(pw(g,NN/2,p)==p-1)break;} root[i][0]=1;for(int t=1;t<NN;t++)root[i][t]=root[i][t-1]*g%p;}
  int L=lg(NN);
  u32 mask=1; for(int i=0;i<2;i++){memset(c[i],0,sizeof c[i]);c[i][0]=1;c[i][1]=(P[i]-1)%P[i];} int k=1; // E=1 - z (point 1)
  u64 total=1ULL<<(NN-1);
  for(u64 it=0;it<total;it++){
    if(it){ int b=__builtin_ctzll(it)+1; u32 bit=1u<<b;   // Gray code flips bit b (1..NN-1)
      if(!(mask&bit)){ for(int i=0;i<2;i++){u64 p=P[i],x=root[i][b]; for(int d=k+1;d>=1;d--) c[i][d]=(c[i][d]+p-x*c[i][d-1]%p)%p;} k++; mask|=bit; }
      else { for(int i=0;i<2;i++){u64 p=P[i],x=root[i][b]; for(int d=1;d<=k;d++) c[i][d]=(c[i][d]+x*c[i][d-1])%p;} k--; mask&=~bit; } }
    nsets[k]++;
    int any=0; for(int j=1;j<k;j++) if(c[0][j]==0&&c[1][j]==0){any=1;break;}
    if(!any) continue;
    int q[LV+1]={0}; u32 m=mask; int sz=NN;
    for(int s=0;s<L;s++){ u32 lo=m&((1u<<(sz/2))-1), hi=m>>(sz/2); q[s]=__builtin_popcount(lo^hi); m=lo&hi; sz/=2; }
    q[L]=m&1;
    long long rep[NN+1]; memset(rep,0,sizeof rep); rep[0]=1;
    for(int s=0;s<=L;s++){ if(!q[s])continue; long long nr[NN+1]; memset(nr,0,sizeof nr);
      for(int j=0;j<=NN;j++) if(rep[j]) for(int a=0;a<=q[s]&&j+a*(1<<s)<=NN;a++) nr[j+a*(1<<s)]+=rep[j]; memcpy(rep,nr,sizeof rep);}
    int seen[3]={0,0,0}; int lowest=-1,highest=-1; for(int s=0;s<=L;s++) if(q[s]){ if(lowest<0)lowest=s; highest=s; }
    for(int j=1;j<k;j++) if(c[0][j]==0&&c[1][j]==0){ int ty= rep[j]==0?0:(rep[j]==1?1:2); cnt[k][ty]++; byj[k][j][ty]++; seen[ty]=1; if(ty==2) byoct[lowest][highest]++; }
    for(int ty=0;ty<3;ty++) if(seen[ty]) setsWith[k][ty]++;
  }
  printf("n=%d  (sets containing the point 1; multiply by n/k for all sets)\n k  #sets  zeros: structural intra interference | sets with: structural intra interference\n",NN);
  long long tot[3]={0,0,0};
  for(int k2=1;k2<=NN;k2++){ printf("%2d %10lld  %10lld %8lld %10lld | %9lld %8lld %9lld\n",k2,nsets[k2],cnt[k2][0],cnt[k2][1],cnt[k2][2],setsWith[k2][0],setsWith[k2][1],setsWith[k2][2]); for(int t=0;t<3;t++)tot[t]+=cnt[k2][t]; }
  printf("totals (T containing 1): structural %lld  intra %lld  interference %lld\n",tot[0],tot[1],tot[2]);
  printf("interference zeros by (lowest nonempty octave, highest nonempty octave):\n"); for(int a=0;a<=L;a++)for(int b=a;b<=L;b++) if(byoct[a][b]) printf("  (%d,%d): %lld\n",a,b,byoct[a][b]);
  printf("interference zeros by (k,j):\n"); for(int k2=1;k2<=NN;k2++){int pr=0;for(int j=1;j<k2;j++) if(byj[k2][j][2]){ if(!pr){printf("  k=%d:",k2);pr=1;} printf(" j%d:%lld",j,byj[k2][j][2]);} if(pr)printf("\n");}
  printf("intra zeros by (k,j):\n"); for(int k2=1;k2<=NN;k2++){int pr=0;for(int j=1;j<k2;j++) if(byj[k2][j][1]){ if(!pr){printf("  k=%d:",k2);pr=1;} printf(" j%d:%lld",j,byj[k2][j][1]);} if(pr)printf("\n");}
  return 0; }
