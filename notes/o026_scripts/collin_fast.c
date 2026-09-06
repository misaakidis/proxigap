// collinearity of J(c)=(e1,-e3,e2e3-e1e4) for pair-free 4-subsets c of mu_N in F_p (p<2^62), lines through reps hashed by (u,v) or normalized cross product.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 P;
static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);} static inline u64 addm(u64 a,u64 b){u64 c=a+b; return c>=P?c-P:c;} static inline u64 subm(u64 a,u64 b){return a>=b?a-b:a+P-b;}
static u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;} static u64 invm(u64 a){return powm(a,P-2);}
typedef struct{u64 a,b,c;} J3; // (e1, -e3, e2e3-e1e4)
typedef struct{u64 k0,k1,k2; int idx;} Key;
int cmpk(const void*x,const void*y){const Key*a=x,*b=y; if(a->k0!=b->k0)return a->k0<b->k0?-1:1; if(a->k1!=b->k1)return a->k1<b->k1?-1:1; if(a->k2!=b->k2)return a->k2<b->k2?-1:1; return 0;}
int main(int argc,char**argv){int N=atoi(argv[1]); P=strtoull(argv[2],0,10); u64 g=strtoull(argv[3],0,10); int H=N/2; int maxprint=argc>4?atoi(argv[4]):3;
 u64*mu=malloc(N*sizeof(u64)); mu[0]=1; for(int i=1;i<N;i++)mu[i]=mulm(mu[i-1],g);
 // enumerate pair-free 4-sets
 int cap=1; for(int i=0;i<4;i++)cap*=N; int *sets=malloc((size_t)N*N*N*N/24*4*sizeof(int)+1000); J3*Js=malloc((size_t)N*N*N*N/24*sizeof(J3)+1000); int ns=0;
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++){if(b==a+H)continue; for(int c=b+1;c<N;c++){if(c==a+H||c==b+H)continue; for(int d=c+1;d<N;d++){if(d==a+H||d==b+H||d==c+H)continue;
   u64 x[4]={mu[a],mu[b],mu[c],mu[d]}; u64 e1=0,e2=0,e3=0,e4=1; for(int i=0;i<4;i++){e1=addm(e1,x[i]); e4=mulm(e4,x[i]);}
   for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)e2=addm(e2,mulm(x[i],x[j]));
   for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++)e3=addm(e3,mulm(mulm(x[i],x[j]),x[k]));
   sets[4*ns]=a;sets[4*ns+1]=b;sets[4*ns+2]=c;sets[4*ns+3]=d; Js[ns].a=e1; Js[ns].b=subm(0,e3); Js[ns].c=subm(mulm(e2,e3),mulm(e1,e4)); ns++;}}}
 printf("N=%d p=%llu pair-free 4-sets=%d\n",N,(unsigned long long)P,ns);
 // tau = e3/e1 fibres
 Key*T=malloc(ns*sizeof(Key)); for(int i=0;i<ns;i++){T[i].k0=mulm(subm(0,Js[i].b),invm(Js[i].a)); T[i].k1=0;T[i].k2=0;T[i].idx=i;} qsort(T,ns,sizeof(Key),cmpk);
 int best=0,run=1; for(int i=1;i<=ns;i++){if(i<ns&&T[i].k0==T[i-1].k0)run++;else{if(run>best)best=run;run=1;}} printf("tau=e3/e1 max fibre (sets): %d\n",best);
 // lines through reps (sets containing 0)
 Key*K=malloc(ns*sizeof(Key)); long hist[64]={0}; int gbest=0; int printed=0;
 for(int r=0;r<ns;r++){ if(sets[4*r]!=0)break; J3 A=Js[r]; int nk=0;
   for(int i=0;i<ns;i++){ if(i==r)continue; J3 B=Js[i];
     u64 n0=subm(mulm(A.b,B.c),mulm(A.c,B.b)), n1=subm(mulm(A.c,B.a),mulm(A.a,B.c)), n2=subm(mulm(A.a,B.b),mulm(A.b,B.a));
     if(!n0&&!n1&&!n2)continue; K[nk].k0=n0;K[nk].k1=n1;K[nk].k2=n2;K[nk].idx=i;nk++; }
   /* batch inversion of the pivot coordinate */
   { u64*piv=malloc(nk*8),*pre=malloc(nk*8); u64 acc=1; for(int t=0;t<nk;t++){piv[t]=K[t].k0?K[t].k0:(K[t].k1?K[t].k1:K[t].k2); pre[t]=acc; acc=mulm(acc,piv[t]);} u64 ia=invm(acc); for(int t=nk-1;t>=0;t--){u64 inv=mulm(ia,pre[t]); ia=mulm(ia,piv[t]); K[t].k0=mulm(K[t].k0,inv);K[t].k1=mulm(K[t].k1,inv);K[t].k2=mulm(K[t].k2,inv);} free(piv);free(pre);}
   qsort(K,nk,sizeof(Key),cmpk); int st=0;
   for(int i=1;i<=nk;i++){ if(i<nk&&cmpk(&K[i],&K[st])==0)continue; int m=i-st+1; if(m<64)hist[m]++; if(m>gbest)gbest=m;
     if(m>=10&&m<20&&printed<maxprint){printed++; printf("line (q2!=0) with %d sets through rep %d: (%d %d %d %d)",m,r,sets[4*r],sets[4*r+1],sets[4*r+2],sets[4*r+3]); for(int j=st;j<i&&j<st+12;j++){int t=K[j].idx; printf(" (%d %d %d %d)",sets[4*t],sets[4*t+1],sets[4*t+2],sets[4*t+3]);} printf("\n");}
     st=i; } }
 printf("histogram of sets-per-line (lines through reps, counted once per rep): "); for(int m=0;m<64;m++)if(hist[m])printf("%d:%ld ",m,hist[m]); printf("\nmax sets on a line: %d\n",gbest);
 // separately: max over lines with q2!=0 (genuine quadratic)
 return 0;}
