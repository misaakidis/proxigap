// tau = e3/e1 fibre sizes over pair-free 4-subsets of mu_N in F_p; also I=(e2e3-e1e4)/e1 fibres; prints top fibre sizes and whether tau is in mu_N
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64; static u64 P;
static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);} static inline u64 addm(u64 a,u64 b){u64 c=a+b;return c>=P?c-P:c;} static inline u64 subm(u64 a,u64 b){return a>=b?a-b:a+P-b;}
static u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;} static u64 invm(u64 a){return powm(a,P-2);}
int cmpu(const void*x,const void*y){u64 a=*(u64*)x,b=*(u64*)y;return a<b?-1:a>b;}
int main(int argc,char**argv){int N=atoi(argv[1]);P=strtoull(argv[2],0,10);u64 g=strtoull(argv[3],0,10);int H=N/2;
 u64*mu=malloc(N*8);mu[0]=1;for(int i=1;i<N;i++)mu[i]=mulm(mu[i-1],g);
 size_t cap=(size_t)N*N*N*N/24+16; u64*tau=malloc(cap*8),*I=malloc(cap*8); size_t ns=0;
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){if(b==a+H)continue;for(int c=b+1;c<N;c++){if(c==a+H||c==b+H)continue;for(int d=c+1;d<N;d++){if(d==a+H||d==b+H||d==c+H)continue;
  u64 x[4]={mu[a],mu[b],mu[c],mu[d]};u64 e1=0,e2=0,e3=0,e4=1;for(int i=0;i<4;i++){e1=addm(e1,x[i]);e4=mulm(e4,x[i]);}
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)e2=addm(e2,mulm(x[i],x[j]));
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++)e3=addm(e3,mulm(mulm(x[i],x[j]),x[k]));
  u64 ie=invm(e1); tau[ns]=mulm(e3,ie); I[ns]=mulm(subm(mulm(e2,e3),mulm(e1,e4)),ie); ns++;}}}
 printf("N=%d sets=%zu\n",N,ns);
 for(int which=0;which<2;which++){u64*A=which?I:tau; qsort(A,ns,8,cmpu); size_t top[8]={0}; u64 topv[8]={0}; size_t run=1;
  for(size_t i=1;i<=ns;i++){if(i<ns&&A[i]==A[i-1])run++;else{ for(int t=0;t<8;t++)if(run>top[t]){for(int u=7;u>t;u--){top[u]=top[u-1];topv[u]=topv[u-1];}top[t]=run;topv[t]=A[i-1];break;} run=1;}}
  printf("%s top fibres:",which?"I=(e2e3-e1e4)/e1":"tau=e3/e1"); for(int t=0;t<8;t++){int inmu=0;for(int k=0;k<N;k++)if(mu[k]==topv[t])inmu=1; printf(" %zu%s",top[t],inmu?"(mu)":"");} printf("\n");
  // distribution: count fibres of each size up to 40
  size_t cnt[41]={0}; run=1; for(size_t i=1;i<=ns;i++){if(i<ns&&A[i]==A[i-1])run++;else{cnt[run<40?run:40]++;run=1;}}
  printf("  fibre-size counts:"); for(int s=1;s<=40;s++)if(cnt[s])printf(" %d:%zu",s,cnt[s]); printf("\n");}
 return 0;}
