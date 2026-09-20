// ns1013_overfull_census.c - build: gcc -O2 -march=native -DNN=16 ns1013_overfull_census.c -o over && ./over   (NN = 8, 16, 32)
// Overfull census: for every T (containing the point 1) and every window (head d: e_d != 0; zeros on (d,D), D-d >= 2),
// walk the sharp descent (d,D) -> ((d-q_s)/2, ceil(D/2)) while q_s + d_s < D_s; record the first overfull octave (or
// "none": the head is exhausted and the window is structural by the theorem), cross-tabulated with whether the window
// contains an interference zero (>= 2 octave representations). Exact: two 31-bit primes.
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
#define LV 7
static long long tab[LV+1][2], margin[LV+1][NN+2], tabD[LV+1][NN+2][2]; // [first overfull octave or LV=none][has interference]
static long long theoremViol=0, setsOver[2];
int main(){
  int L=0; while((1<<L)<NN)L++;
  for(int i=0;i<2;i++){u64 p=P[i],g=0;for(u64 a=2;;a++){g=pw(a,(p-1)/NN,p);if(pw(g,NN/2,p)==p-1)break;} root[i][0]=1;for(int t=1;t<NN;t++)root[i][t]=root[i][t-1]*g%p;}
  u32 mask=1; for(int i=0;i<2;i++){memset(c[i],0,sizeof c[i]);c[i][0]=1;c[i][1]=P[i]-1;} int k=1;
  u64 total=1ULL<<(NN-1);
  for(u64 it=0;it<total;it++){
    if(it){ int b=__builtin_ctzll(it)+1; u32 bit=1u<<b;
      if(!(mask&bit)){ for(int i=0;i<2;i++){u64 p=P[i],x=root[i][b]; for(int d=k+1;d>=1;d--) c[i][d]=(c[i][d]+p-x*c[i][d-1]%p)%p;} k++; mask|=bit; }
      else { for(int i=0;i<2;i++){u64 p=P[i],x=root[i][b]; for(int d=1;d<=k;d++) c[i][d]=(c[i][d]+x*c[i][d-1])%p;} k--; mask&=~bit; } }
    int any=0; for(int j=1;j<k;j++) if(c[0][j]==0&&c[1][j]==0){any=1;break;}
    if(!any) continue;
    int q[LV+1]={0}; u32 m=mask; int sz=NN;
    for(int s=0;s<L;s++){ u32 lo=m&((1u<<(sz/2))-1), hi=m>>(sz/2); q[s]=__builtin_popcount(lo^hi); m=lo&hi; sz/=2; } q[L]=m&1;
    long long rep[NN+1]; memset(rep,0,sizeof rep); rep[0]=1;
    for(int s=0;s<=L;s++){ if(!q[s])continue; long long nr[NN+1]; memset(nr,0,sizeof nr);
      for(int j=0;j<=NN;j++) if(rep[j]) for(int a=0;a<=q[s]&&j+a*(1<<s)<=NN;a++) nr[j+a*(1<<s)]+=rep[j]; memcpy(rep,nr,sizeof rep);}
    int so[2]={0,0};
    for(int d=0;d<k-1;d++){ if(c[0][d]==0&&c[1][d]==0) continue; int D=d+1; while(D<k&&c[0][D]==0&&c[1][D]==0)D++; if(D-d<2){continue;}
      int nI=0; for(int j=d+1;j<D;j++) if(rep[j]>=2) nI=1;
      int ds=d,Ds=D,s=0,first=LV;
      while(1){ if(ds==0){ first=LV; break; } if(s>L){first=LV;break;}
        if(q[s]+ds<Ds){ if(q[s]>ds||((ds-q[s])&1)) { theoremViol++; first=s; break; } ds=(ds-q[s])/2; Ds=(Ds+1)/2; s++; }
        else { first=s; int mg=q[s]+ds-Ds; if(mg>NN)mg=NN; margin[s][mg]++; break; } }
      tab[first][nI]++; tabD[first][D-d-1][nI]++; if(first<LV) so[nI]=1; d=D-1; }
    if(so[0]) setsOver[0]++; if(so[1]) setsOver[1]++;
  }
  printf("n=%d  windows by first overfull octave x (purely structural | contains interference)   [T containing 1]\n",NN);
  for(int s=0;s<=LV;s++) if(tab[s][0]||tab[s][1]) printf("  %s%d: structural %lld   interference %lld\n", s==LV?"never overfull (theorem applies), code ":"overfull first at octave ", s==LV?0:s, tab[s][0],tab[s][1]);
  printf("violations of the descent theorem's conclusions (u<=d, parity): %lld\n",theoremViol);
  printf("overfull margin q_s+d_s-D_s at the first overfull octave:\n"); for(int s=0;s<LV;s++){int pr=0;for(int g=0;g<=NN;g++) if(margin[s][g]){ if(!pr){printf("  octave %d:",s);pr=1;} printf(" +%d:%lld",g,margin[s][g]);} if(pr)printf("\n");}
  printf("windows by number of zeros (D-d-1): [never overfull: struct/interf] [overfull: struct/interf]\n");
  for(int z=1;z<=NN;z++){ long long a0=tabD[LV][z][0],a1=tabD[LV][z][1],b0=0,b1=0; for(int s=0;s<LV;s++){b0+=tabD[s][z][0];b1+=tabD[s][z][1];} if(a0||a1||b0||b1) printf("  zeros=%d: never %lld/%lld   overfull %lld/%lld\n",z,a0,a1,b0,b1);}
  printf("sets with an overfull window: purely-structural %lld, with interference %lld\n",setsOver[0],setsOver[1]);
  return 0; }
