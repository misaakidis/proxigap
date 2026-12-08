#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
#include "consts.h"
static int geq(const u64*a){for(int i=3;i>=0;i--){if(a[i]>P[i])return 1;if(a[i]<P[i])return 0;}return 1;}
static void subp(u64*a){u128 b=0;for(int i=0;i<4;i++){u128 d=(u128)a[i]-P[i]-b;a[i]=(u64)d;b=(d>>64)&1;}}
static void add(u64*r,const u64*a,const u64*b){u128 c=0;for(int i=0;i<4;i++){c+=(u128)a[i]+b[i];r[i]=(u64)c;c>>=64;} if(c||geq(r))subp(r);}
static void sub(u64*r,const u64*a,const u64*b){u128 br=0;u64 t[4];for(int i=0;i<4;i++){u128 d=(u128)a[i]-b[i]-br;t[i]=(u64)d;br=(d>>64)&1;}
  if(br){u128 c=0;for(int i=0;i<4;i++){c+=(u128)t[i]+P[i];t[i]=(u64)c;c>>=64;}} memcpy(r,t,32);}
static void mul(u64*r,const u64*a,const u64*b){u64 t[6]={0};
  for(int i=0;i<4;i++){u128 c=0;for(int j=0;j<4;j++){c+=(u128)a[j]*b[i]+t[j];t[j]=(u64)c;c>>=64;} c+=t[4];t[4]=(u64)c;t[5]=(u64)(c>>64);
    u64 m=t[0]*N0;c=(u128)m*P[0]+t[0];c>>=64;for(int j=1;j<4;j++){c+=(u128)m*P[j]+t[j];t[j-1]=(u64)c;c>>=64;} c+=t[4];t[3]=(u64)c;c>>=64;t[4]=t[5]+(u64)c;t[5]=0;}
  memcpy(r,t,32); if(t[4]||geq(r))subp(r);}
static int iszero(const u64*a){return !(a[0]|a[1]|a[2]|a[3]);}
static void inv(u64*r,const u64*a){ /* Fermat: a^(P-2) */ u64 e[4];memcpy(e,P,32);e[0]-=2; u64 x[4];memcpy(x,ONE,32);
  for(int i=255;i>=0;i--){mul(x,x,x); if((e[i/64]>>(i%64))&1)mul(x,x,a);} memcpy(r,x,32);}
typedef struct{u64 key; uint32_t i,k;} rec;
static int cmp(const void*a,const void*b){u64 x=((rec*)a)->key,y=((rec*)b)->key;return x<y?-1:x>y;}
static int T[20000][3]; static int nt=0;
static int yzero(int i0,int k0,int i1,int k1){ /* exact char-0 test of y = D0 D1* - D0* D1 */
  int e0[6],s0[6],e1[6],s1[6]; for(int j=0;j<3;j++){e0[j]=T[i0][j];s0[j]=1;e0[j+3]=T[k0][j];s0[j+3]=-1;e1[j]=T[i1][j];s1[j]=1;e1[j+3]=T[k1][j];s1[j+3]=-1;}
  int c[N]={0}; for(int a=0;a<6;a++)for(int b=0;b<6;b++){int s=s0[a]*s1[b]; c[((e0[a]-e1[b])%N+N)%N]+=s; c[((e1[b]-e0[a])%N+N)%N]-=s;}
  for(int k=0;k<H;k++) if(c[k]-c[k+H]) return 0; return 1;}
static int dzero(int i,int k){int c[N]={0};for(int j=0;j<3;j++){c[T[i][j]]++;c[T[k][j]]--;} for(int q=0;q<H;q++) if(c[q]-c[q+H]) return 0; return 1;}
static u64 ZI[N][4];
static void pole(int i,int k,u64*beta,int*state){ u64 d[4]={0},ds[4]={0};
  for(int j=0;j<3;j++){add(d,d,Z[T[i][j]]);sub(d,d,Z[T[k][j]]);add(ds,ds,ZI[T[i][j]]);sub(ds,ds,ZI[T[k][j]]);}
  if(iszero(d)){*state=1;return;} if(iszero(ds)){*state=2;return;} u64 di[4];inv(di,d);mul(beta,ds,di);*state=0;}
int main(){
  for(int k=0;k<N;k++) memcpy(ZI[k],Z[(N-k)%N],32);
  for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){int c=((-a-b)%N+N)%N; if(c>b){T[nt][0]=a;T[nt][1]=b;T[nt][2]=c;nt++;}}
  fprintf(stderr,"triples %d\n",nt);
  size_t cap=(size_t)nt*nt/2+16; rec*R=malloc(cap*sizeof(rec)); size_t m=0; long degen_acc=0, char0_nopole=0;
  static u64 D[20000][4],DS[20000][4],PR[20000][4]; static int K[20000];
  for(int i=0;i<nt;i++){ int cnt=0;
    for(int k=i+1;k<nt;k++){ int *A=T[i],*B=T[k]; int ov=0; for(int x=0;x<3;x++)for(int y=0;y<3;y++)ov|=A[x]==B[y]; if(ov)continue;
      u64 d[4]={0},ds[4]={0}; for(int j=0;j<3;j++){add(d,d,Z[A[j]]);sub(d,d,Z[B[j]]);add(ds,ds,ZI[A[j]]);sub(ds,ds,ZI[B[j]]);}
      if(dzero(i,k)){char0_nopole++;continue;}
      if(iszero(d)||iszero(ds)){degen_acc++;continue;}   /* Delta != 0 in char 0 but 0 mod r: accident */
      memcpy(D[cnt],d,32);memcpy(DS[cnt],ds,32);K[cnt]=k;cnt++;}
    if(!cnt)continue;
    memcpy(PR[0],D[0],32); for(int j=1;j<cnt;j++)mul(PR[j],PR[j-1],D[j]);
    u64 iv[4];inv(iv,PR[cnt-1]);
    for(int j=cnt-1;j>=0;j--){u64 dj[4]; if(j){mul(dj,iv,PR[j-1]);mul(iv,iv,D[j]);}else memcpy(dj,iv,32);
      u64 b[4];mul(b,DS[j],dj); R[m].key=b[0]^(b[1]*0x9e3779b97f4a7c15ULL)^(b[2]<<17)^b[3]; R[m].i=i;R[m].k=K[j];m++;}
    if(i%1000==0)fprintf(stderr,"i=%d m=%zu\n",i,m);}
  fprintf(stderr,"poles %zu, char0 no-pole %ld, degenerate accidents %ld; sorting\n",m,char0_nopole,degen_acc);
  qsort(R,m,sizeof(rec),cmp);
  long groups=0,maxrun=0,char0pairs=0,accidents=0,keyfalse=0; long hist[64]={0};
  for(size_t a=0;a<m;){size_t b=a;while(b<m&&R[b].key==R[a].key)b++; long run=b-a; if(run>maxrun)maxrun=run; if(run<64)hist[run]++;
    if(run>1){groups++; for(size_t x=a;x<b;x++)for(size_t y=x+1;y<b;y++){
      u64 b1[4],b2[4];int s1,s2; pole(R[x].i,R[x].k,b1,&s1); pole(R[y].i,R[y].k,b2,&s2);
      if(memcmp(b1,b2,32)){keyfalse++;continue;}
      if(yzero(R[x].i,R[x].k,R[y].i,R[y].k))char0pairs++; else {accidents++; if(accidents<10)printf("ACCIDENT (%d,%d,%d|%d,%d,%d) (%d,%d,%d|%d,%d,%d)\n",
        T[R[x].i][0],T[R[x].i][1],T[R[x].i][2],T[R[x].k][0],T[R[x].k][1],T[R[x].k][2],T[R[y].i][0],T[R[y].i][1],T[R[y].i][2],T[R[y].k][0],T[R[y].k][1],T[R[y].k][2]);}}}
    a=b;}
  printf("swaps-with-pole %zu  char0-no-pole %ld  degenerate-accidents %ld\n",m,char0_nopole,degen_acc);
  printf("collision groups %ld  max run %ld  char0 coincident pairs %ld  ACCIDENT pairs %ld  key-false %ld\n",groups,maxrun,char0pairs,accidents,keyfalse);
  printf("run histogram:");for(int j=1;j<64;j++)if(hist[j])printf(" %d:%ld",j,hist[j]);printf("\n");
  return 0;}
