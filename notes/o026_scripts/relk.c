// Signed relation counts R_k^± for lam(s)=(y1-s)/(y2-s), s in mu_n (labels = squares of mu_{2n}) in F_p.
// N(j,l) = #{ordered (i_1..i_j),(i'_1..i'_l): prod lam_i = prod lam_i' } ; R_k^± = sum_j C(2k,j) N(j,2k-j).
// usage: relk p g n y1 y2   (y given as decimal residues)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64; static u64 P;
static inline u64 mulm(u64 a,u64 b){return (u64)((u128)a*b%P);} static inline u64 subm(u64 a,u64 b){return a>=b?a-b:a+P-b;}
static u64 powm(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulm(r,a);a=mulm(a,a);e>>=1;}return r;} static u64 invm(u64 a){return powm(a,P-2);}
int cmpu(const void*x,const void*y){u64 a=*(u64*)x,b=*(u64*)y;return a<b?-1:a>b;}
// open-addressing hash multiset: key->count
typedef struct{u64*k;uint32_t*c;u64 mask;} HS;
static void hs_init(HS*h,u64 n){u64 m=1;while(m<2*n)m<<=1;h->mask=m-1;h->k=calloc(m,8);h->c=calloc(m,4);}
static inline u64 hh(u64 x){x^=x>>31;x*=0x9E3779B97F4A7C15ULL;x^=x>>29;return x;}
static void hs_add(HS*h,u64 key){u64 i=hh(key)&h->mask;while(h->k[i]&&h->k[i]!=key)i=(i+1)&h->mask; if(!h->k[i])h->k[i]=key; h->c[i]++;}
static inline uint32_t hs_get(HS*h,u64 key){u64 i=hh(key)&h->mask;while(h->k[i]){if(h->k[i]==key)return h->c[i];i=(i+1)&h->mask;}return 0;}
static u64 sumsq(u64*A,u64 n){qsort(A,n,8,cmpu);u64 s=0,run=1;for(u64 i=1;i<=n;i++){if(i<n&&A[i]==A[i-1])run++;else{s+=run*run;run=1;}}return s;}
int main(int argc,char**argv){P=strtoull(argv[1],0,10);u64 g=strtoull(argv[2],0,10);int n=atoi(argv[3]);u64 y1=strtoull(argv[4],0,10),y2=strtoull(argv[5],0,10);
 u64*lam=malloc(n*8),*ilam=malloc(n*8); u64 s=1; // labels: g has order 2n; labels = g^{2a}
 u64 g2=mulm(g,g); for(int i=0;i<n;i++){lam[i]=mulm(subm(y1,s),invm(subm(y2,s))); ilam[i]=invm(lam[i]); s=mulm(s,g2);}
 // products arrays
 u64 n2=(u64)n*n,n3=n2*n,n4=n3*n;
 u64*P2=malloc(n2*8),*P3=malloc(n3*8),*P4=malloc(n4*8),*I4=malloc(n4*8);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)P2[i*n+j]=mulm(lam[i],lam[j]);
 for(u64 a=0;a<n2;a++)for(int j=0;j<n;j++)P3[a*n+j]=mulm(P2[a],lam[j]);
 for(u64 a=0;a<n3;a++)for(int j=0;j<n;j++){P4[a*n+j]=mulm(P3[a],lam[j]);}
 { u64*I2=malloc(n2*8),*I3=malloc(n3*8); for(int i=0;i<n;i++)for(int j=0;j<n;j++)I2[i*n+j]=mulm(ilam[i],ilam[j]); for(u64 a=0;a<n2;a++)for(int j=0;j<n;j++)I3[a*n+j]=mulm(I2[a],ilam[j]); for(u64 a=0;a<n3;a++)for(int j=0;j<n;j++)I4[a*n+j]=mulm(I3[a],ilam[j]); free(I2);free(I3);}
 HS H1,H2,H3; hs_init(&H1,n);for(int i=0;i<n;i++)hs_add(&H1,lam[i]); hs_init(&H2,n2);for(u64 a=0;a<n2;a++)hs_add(&H2,P2[a]); hs_init(&H3,n3);for(u64 a=0;a<n3;a++)hs_add(&H3,P3[a]);
 u64 N22,N31,N40,N33,N42,N51,N60,N44,N53,N62,N71,N80;
 // 2k=4
 {u64*T=malloc(n2*8);memcpy(T,P2,n2*8);N22=sumsq(T,n2);free(T);}
 N31=0;for(u64 a=0;a<n3;a++)N31+=hs_get(&H1,P3[a]);
 N40=0;for(u64 a=0;a<n2;a++){u64 t=invm(P2[a]);N40+=hs_get(&H2,t);}
 // 2k=6
 {u64*T=malloc(n3*8);memcpy(T,P3,n3*8);N33=sumsq(T,n3);free(T);}
 N42=0;for(u64 a=0;a<n4;a++)N42+=hs_get(&H2,P4[a]);
 N51=0;for(u64 a=0;a<n4;a++)for(int i=0;i<n;i++)N51+=hs_get(&H1,mulm(P4[a],lam[i]));
 N60=0;for(u64 a=0;a<n3;a++){u64 t=invm(P3[a]);N60+=hs_get(&H3,t);}
 // 2k=8
 {u64*T=malloc(n4*8);memcpy(T,P4,n4*8);N44=sumsq(T,n4);free(T);}
 N53=0;for(u64 a=0;a<n4;a++)for(int i=0;i<n;i++)N53+=hs_get(&H3,mulm(P4[a],lam[i]));
 N62=0;for(u64 a=0;a<n3;a++){u64 ia=invm(P3[a]);for(u64 c=0;c<n2;c++)N62+=hs_get(&H3,mulm(P2[c],ia));}
 N71=0;for(u64 a=0;a<n4;a++)for(int i=0;i<n;i++)N71+=hs_get(&H3,mulm(ilam[i],P4[a]))*0; // placeholder (see below)
 // N71: prod of 7 = lam_j  <=>  (prod4)*(prod3) = lam_j <=> prod3 = lam_j * inv(prod4): use I4
 N71=0;for(u64 a=0;a<n4;a++)for(int i=0;i<n;i++)N71+=hs_get(&H3,mulm(lam[i],I4[a]));
 // N80: prod4 * prod4 = 1 <=> prod4 = inv(prod4'): sort P4 and I4 and merge
 qsort(P4,n4,8,cmpu);qsort(I4,n4,8,cmpu);N80=0;{u64 i=0,j=0;while(i<n4&&j<n4){if(P4[i]<I4[j])i++;else if(P4[i]>I4[j])j++;else{u64 v=P4[i],ci=0,cj=0;while(i<n4&&P4[i]==v){ci++;i++;}while(j<n4&&I4[j]==v){cj++;j++;}N80+=ci*cj;}}}
 double triv4=2.0*n2, triv6=6.0*n3, triv8=24.0*n4;
 u64 R2=6*N22+2*4*N31+2*N40, R3=20*N33+2*15*N42+2*6*N51+2*N60, R4=70*N44+2*56*N53+2*28*N62+2*8*N71+2*N80;
 printf("n=%d N22=%llu N31=%llu N40=%llu | N33=%llu N42=%llu N51=%llu N60=%llu | N44=%llu N53=%llu N62=%llu N71=%llu N80=%llu\n",n,(unsigned long long)N22,(unsigned long long)N31,(unsigned long long)N40,(unsigned long long)N33,(unsigned long long)N42,(unsigned long long)N51,(unsigned long long)N60,(unsigned long long)N44,(unsigned long long)N53,(unsigned long long)N62,(unsigned long long)N71,(unsigned long long)N80);
 printf("R2pm=%llu (trivial 6*2n^2=%.0f, ratio %.3f)  R3pm=%llu (trivial 20*6n^3=%.0f, ratio %.3f)  R4pm=%llu (trivial 70*24n^4=%.0f, ratio %.3f)\n",(unsigned long long)R2,6*triv4,R2/(6*triv4),(unsigned long long)R3,20*triv6,R3/(20*triv6),(unsigned long long)R4,70*triv8,R4/(70*triv8));
 return 0;}
