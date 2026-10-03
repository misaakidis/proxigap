// Reflection-invariant close codewords of the pulled-back pencil (image note s90-91, (Refl)).
// usage: refl n M q g k0 out   (g = element of order n mod q, kappa = g^k0, e = 1, theta = 0)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef uint64_t u64; typedef uint32_t u32;
static u64 q; static int n, M, N, D, mp, npairs, need, ncols, dfix;
#define MAXC 40
static u32 rows[64][MAXC]; static int rep[64];
static u64 pw(u64 a, u64 e){u64 r=1;a%=q;while(e){if(e&1)r=r*a%q;a=a*a%q;e>>=1;}return r;}
static u64 inv(u64 a){return pw(a,q-2);}
typedef struct { u32 b[MAXC][MAXC]; int piv[MAXC]; int rank; } Basis;
static int insert(Basis *B, const u32 *row){
  u32 r[MAXC]; memcpy(r,row,sizeof(u32)*ncols);
  for(int t=0;t<B->rank;t++){u64 f=r[B->piv[t]]; if(f){u64 nf=q-f; for(int c=0;c<ncols;c++) r[c]=(r[c]+nf*B->b[t][c])%q;}}
  int p=-1; for(int c=0;c<ncols;c++) if(r[c]){p=c;break;}
  if(p<0) return 0;
  u64 iv=inv(r[p]); for(int c=0;c<ncols;c++) r[c]=r[c]*iv%q;
  for(int t=0;t<B->rank;t++){u64 f=B->b[t][p]; if(f){u64 nf=q-f; for(int c=0;c<ncols;c++) B->b[t][c]=(B->b[t][c]+nf*r[c])%q;}}
  memcpy(B->b[B->rank],r,sizeof(u32)*ncols); B->piv[B->rank]=p; B->rank++; return 1;
}
typedef struct { FILE *f; u64 hits, multi, nodes; } Ctx;
static void emit(Ctx *cx, u64 mask, const u32 *u, int multi){
  cx->hits++; if(multi) cx->multi++;
  if(cx->hits<=20000000ULL){
    if(u){ fprintf(cx->f,"%llx %d",(unsigned long long)mask,multi); for(int c=0;c<ncols;c++) fprintf(cx->f," %u",u[c]); fprintf(cx->f,"\n"); }
    else fprintf(cx->f,"%llx %d\n",(unsigned long long)mask,multi);
  }
}
static void subsets(Ctx *cx, u64 mask, const int *cand, int nc, int from, int r, const u32 *u){
  if(r==0){emit(cx,mask,u,0);return;}
  for(int i=from;i<=nc-r;i++) subsets(cx,mask|(1ULL<<cand[i]),cand,nc,i+1,r-1,u);
}
static void rec(Ctx *cx, int depth, int start, const Basis *B, u64 mask){
  cx->nodes++;
  if(depth==need){ if(B->rank<ncols) emit(cx,mask,NULL,1); return; }
  if(B->rank==ncols) return;
  if(B->rank==ncols-1){
    char isp[MAXC]; memset(isp,0,sizeof isp); for(int t=0;t<B->rank;t++) isp[B->piv[t]]=1;
    int f=0; while(isp[f]) f++;
    u32 u[MAXC]; memset(u,0,sizeof u); u[f]=1; for(int t=0;t<B->rank;t++) u[B->piv[t]]=(u32)((q-B->b[t][f])%q);
    int cand[64], nc=0;
    for(int i=start;i<npairs;i++){u64 s=0; for(int c=0;c<ncols;c++){s+=(u64)rows[i][c]*u[c]; if((c&7)==7) s%=q;} if(s%q==0) cand[nc++]=i;}
    int r=need-depth; if(nc>=r) subsets(cx,mask,cand,nc,0,r,u);
    return;
  }
  Basis B2;
  for(int i=start;i<=npairs-(need-depth);i++){ memcpy(&B2,B,sizeof(Basis)); insert(&B2,rows[i]); rec(cx,depth+1,i+1,&B2,mask|(1ULL<<i)); }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); M=atoi(argv[2]); q=strtoull(argv[3],0,10); u64 g=strtoull(argv[4],0,10); int k0=atoi(argv[5]);
  N=n/2; D=N-M; int np=n/M; mp=np/2-1; npairs=N; need=N/2+1;
  u64 z[64]; for(int a=0;a<n;a++) z[a]=pw(g,a);
  if(pw(g,n)!=1||pw(g,N)==1){fprintf(stderr,"bad g\n");return 1;}
  u64 x=z[M/2], zj=pw(x,mp), kap=z[k0%n];
  u64 lam=inv(pw(kap,N)*pw(x,mp)%q);
  if(pw(kap,M)!=x*x%q){fprintf(stderr,"kappa^M != x^2\n");return 1;}
  if(lam*lam%q*pw(kap,D)%q!=1){fprintf(stderr,"not an involution\n");return 1;}
  int mid=(lam*pw(kap,D/2)%q==1); dfix=D/2+mid; ncols=dfix+2;
  // word r_gamma = r0 + gamma r1, r0 = chi*sum_i x^i w^{mp-i}, r1 = chi*(w^mp + zeta^j)
  u64 r0[64], r1[64];
  for(int a=0;a<n;a++){u64 w=pw(z[a],M), chi=pw(z[a],N), s=0; for(int i=0;i<=mp;i++) s=(s+pw(x,i)*pw(w,mp-i))%q; r0[a]=chi*s%q; r1[a]=chi*((pw(w,mp)+zj)%q)%q;}
  // check the reflection fixes r0 and r1
  for(int a=0;a<n;a++){int b=((k0-a)%n+n)%n; u64 f=lam*pw(z[a],D)%q; if(f*r0[b]%q!=r0[a]||f*r1[b]%q!=r1[a]){fprintf(stderr,"word not fixed at %d\n",a);return 1;}}
  int np2=0; char seen[64]; memset(seen,0,sizeof seen);
  for(int a=0;a<n;a++){ if(seen[a]) continue; int b=((k0-a)%n+n)%n; if(b==a){fprintf(stderr,"fixed point\n");return 1;} seen[a]=seen[b]=1; rep[np2]=a;
    for(int k=0;k<D/2;k++) rows[np2][k]=(u32)((pw(z[a],k)+lam*pw(kap,k)%q*pw(z[a],D-k))%q);
    if(mid) rows[np2][D/2]=(u32)pw(z[a],D/2);
    rows[np2][dfix]=(u32)((q-r1[a])%q); rows[np2][dfix+1]=(u32)((q-r0[a])%q); np2++; }
  if(np2!=npairs){fprintf(stderr,"pairs\n");return 1;}
  fprintf(stderr,"n=%d M=%d q=%llu k0=%d D=%d dfix=%d ncols=%d need=%d of %d pairs\n",n,M,(unsigned long long)q,k0,D,dfix,ncols,need,npairs);
  if(need<ncols){fprintf(stderr,"square or underdetermined: every set is a hit\n");return 0;}
  // prefixes of length 2
  int pre[2048][2], npre=0; for(int i=0;i<npairs;i++) for(int j2=i+1;j2<npairs;j2++){pre[npre][0]=i;pre[npre][1]=j2;npre++;}
  u64 H=0,Mu=0,Nd=0; int nt=omp_get_max_threads(); Ctx *cxs=calloc(nt,sizeof(Ctx));
  for(int t=0;t<nt;t++){char fn[512]; snprintf(fn,sizeof fn,"%s.%d",argv[6],t); cxs[t].f=fopen(fn,"w");}
  #pragma omp parallel for schedule(dynamic,1)
  for(int p=0;p<npre;p++){ Ctx *cx=&cxs[omp_get_thread_num()]; Basis B; B.rank=0; insert(&B,rows[pre[p][0]]); insert(&B,rows[pre[p][1]]);
    if(npairs-pre[p][1]-1>=need-2) rec(cx,2,pre[p][1]+1,&B,(1ULL<<pre[p][0])|(1ULL<<pre[p][1])); }
  for(int t=0;t<nt;t++){H+=cxs[t].hits;Mu+=cxs[t].multi;Nd+=cxs[t].nodes;fclose(cxs[t].f);}
  printf("hits %llu multi %llu nodes %llu\n",(unsigned long long)H,(unsigned long long)Mu,(unsigned long long)Nd);
  FILE*f=fopen(argv[6],"w"); fprintf(f,"%d %d %llu %llu %d %d %d",n,M,(unsigned long long)q,(unsigned long long)g,k0,dfix,mid); for(int i=0;i<npairs;i++) fprintf(f," %d",rep[i]); fprintf(f,"\n"); fclose(f);
  return 0;
}
