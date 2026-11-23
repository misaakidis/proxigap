/* Exhaustive line census for RS[F_p, L, k] in syndrome space P^{D-1}(F_p).
 * usage: lines p k e x_1 ... x_N
 * For every projective line not contained in a single e-secant plane Pi_E,
 * count its F_p-points lying in U_e = union_E Pi_E. Prints histogram + max.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int P, N, K, D, E; static int THR=9; static long SEEN=0;
static int X[64];
static int inv_[4096];
static int H[16][64];          /* D x N parity check */
static uint64_t *MASK; static int W; static long OFF[17];
#define M(c) (MASK+(c)*W)

static int md(long a){ a%=P; return a<0?a+P:(int)a; }
static int pw(int a,int e){ long r=1,b=a; while(e){ if(e&1) r=r*b%P; b=b*b%P; e>>=1;} return (int)r; }

/* null space of G (k x N, rows x^i) -> H (D x N) */
static void parity(void){
  int G[16][64]; for(int i=0;i<K;i++) for(int j=0;j<N;j++) G[i][j]=pw(X[j],i);
  int piv[16], r=0, isp[64]={0};
  for(int c=0;c<N && r<K;c++){
    int s=-1; for(int i=r;i<K;i++) if(G[i][c]){s=i;break;}
    if(s<0) continue;
    for(int j=0;j<N;j++){int t=G[r][j];G[r][j]=G[s][j];G[s][j]=t;}
    int iv=inv_[G[r][c]]; for(int j=0;j<N;j++) G[r][j]=(int)((long)G[r][j]*iv%P);
    for(int i=0;i<K;i++) if(i!=r && G[i][c]){ int f=G[i][c]; for(int j=0;j<N;j++) G[i][j]=md(G[i][j]-(long)f*G[r][j]); }
    piv[r]=c; isp[c]=1; r++;
  }
  if(r!=K){fprintf(stderr,"rank\n");exit(1);}
  int d=0;
  for(int f=0;f<N;f++) if(!isp[f]){
    for(int j=0;j<N;j++) H[d][j]=0;
    H[d][f]=1;
    for(int i=0;i<K;i++) H[d][piv[i]]=md(-G[i][f]);
    d++;
  }
}

static long code(const int *v){ int i=0; while(!v[i]) i++; long c=0; for(int j=i+1;j<D;j++) c=c*P+v[j]; return OFF[i]+c; }
static void normalize(int *v){ int i=0; while(i<D && !v[i]) i++; if(i==D) return; int iv=inv_[v[i]]; for(int j=i;j<D;j++) v[j]=(int)((long)v[j]*iv%P); }

int main(int argc,char**argv){
  P=atoi(argv[1]); K=atoi(argv[2]); E=atoi(argv[3]); N=argc-4; D=N-K;
  for(int i=0;i<N;i++) X[i]=atoi(argv[4+i]);
  for(int a=1;a<P;a++) inv_[a]=pw(a,P-2);
  parity();
  long nset=1; for(int i=0;i<E;i++) nset=nset*(N-i)/(i+1);
  W=(int)((nset+63)/64);
  long tot=0; for(int i=0;i<D;i++){ OFF[i]=tot; long q=1; for(int j=i+1;j<D;j++) q*=P; tot+=q; }
  MASK=calloc((size_t)tot*W,sizeof *MASK);
  /* enumerate e-subsets; mark every normalized point of span{H[:,x], x in S} */
  int nsets=0, S[16];
  for(int i=0;i<E;i++) S[i]=i;
  while(1){
    long ncoef=1; for(int i=0;i<E;i++) ncoef*=P;
    int c[16];
    for(long t=1;t<ncoef;t++){
      long u=t; for(int i=0;i<E;i++){c[i]=u%P;u/=P;}
      int v[16]={0};
      for(int i=0;i<E;i++) if(c[i]) for(int r=0;r<D;r++) v[r]=(int)((v[r]+(long)c[i]*H[r][S[i]])%P);
      normalize(v);
      M(code(v))[nsets>>6] |= 1ULL<<(nsets&63);
    }
    nsets++;
    int i=E-1; while(i>=0 && S[i]==N-E+i) i--; if(i<0) break;
    S[i]++; for(int j=i+1;j<E;j++) S[j]=S[j-1]+1;
  }
  /* enumerate lines as RREF 2-planes */
  long hist[4200]={0}; long nlines=0, nca=0; int mx=0;
  int a[16], b[16];
  for(int i=0;i<D-1;i++) for(int j=i+1;j<D;j++){
    int slots_r[32], slots_c[32], ns=0;
    for(int c=i+1;c<D;c++) if(c!=j){slots_r[ns]=0;slots_c[ns]=c;ns++;}
    for(int c=j+1;c<D;c++){slots_r[ns]=1;slots_c[ns]=c;ns++;}
    long cnt=1; for(int s=0;s<ns;s++) cnt*=P;
    for(long t=0;t<cnt;t++){
      memset(a,0,sizeof a); memset(b,0,sizeof b); a[i]=1; b[j]=1;
      long u=t; for(int s=0;s<ns;s++){ int val=u%P; u/=P; if(slots_r[s]==0) a[slots_c[s]]=val; else b[slots_c[s]]=val; }
      /* a, b are already normalized (leading 1) */
      uint64_t *ma=M(code(a)), *mb=M(code(b));
      nlines++;
      int ca=0, na=0, nb=0;
      for(int w=0;w<W;w++){ if(ma[w]&mb[w]) ca=1; if(ma[w]) na=1; if(mb[w]) nb=1; }
      if(ca){ nca++; continue; }
      int bad=na+nb;
      for(int z=1;z<P;z++){ int v[16]; for(int r=0;r<D;r++) v[r]=(int)((a[r]+(long)z*b[r])%P); normalize(v); uint64_t *m=M(code(v)); for(int w=0;w<W;w++) if(m[w]){bad++;break;} }
      hist[bad]++; if(bad>mx) mx=bad;
      int dump = (bad>=THR) || (bad>=3 && bad<=5 && ((++SEEN)%20000)==0);
      if(dump){
        printf("LINE bad=%d a=",bad); for(int r=0;r<D;r++) printf("%d,",a[r]); printf(" b=");
        for(int r=0;r<D;r++) printf("%d,",b[r]); printf(" pts=");
        for(int zz=-1; zz<P; zz++){ int v[16];
          if(zz<0){ for(int r=0;r<D;r++) v[r]=b[r]; } else { for(int r=0;r<D;r++) v[r]=(int)((a[r]+(long)zz*b[r])%P); normalize(v);} 
          uint64_t *m=M(code(v)); int any=0; for(int w=0;w<W;w++) if(m[w]) any=1;
          if(!any) continue;
          printf("%d:",zz);
          for(int w=0;w<W;w++) for(int t=0;t<64;t++) if((m[w]>>t)&1ULL) printf("%d.",w*64+t);
          printf(";");
        }
        printf("\n");
      }
    }
  }
  printf("p=%d N=%d k=%d D=%d e=%d a=%d lines=%ld ca=%ld max=%d hist:",P,N,K,D,E,D-E,nlines,nca,mx);
  for(int t=0;t<=mx;t++) if(hist[t]) printf(" %d:%ld",t,hist[t]);
  printf("\n");
  return 0;
}
