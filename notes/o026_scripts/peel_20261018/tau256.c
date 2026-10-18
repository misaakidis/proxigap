/* collinear triples of E(T) = (e1,e2,e3)(T), T 3-subsets of mu_L in F_p (p odd prime < 2^255, L | p-1, L <= 128), T's pairwise
   disjoint.  T1 runs over 3-sets containing index 0; for each, the directions E(T2)-E(T1) over disjoint T2 are normalised
   projectively and hashed; equal directions = collinear.  Output: one line per (T1, group of >= 2 T2 with one direction),
   "G t1 n i1 i2 ... " with triple indices.  Usage: colmod L p_hex zeta_hex  (zeta a primitive L-th root mod p). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static u64 N[4], NINV, R2[4], ONE[4];
static int geq(const u64 *a, const u64 *b){ for(int i=3;i>=0;i--){ if(a[i]!=b[i]) return a[i]>b[i]; } return 1; }
static void subn(u64 *a, const u64 *b){ u128 br=0; for(int i=0;i<4;i++){ u128 d=(u128)a[i]-b[i]-br; a[i]=(u64)d; br=(d>>64)&1; } }
static void addm(u64 *r, const u64 *a, const u64 *b){ u128 c=0; u64 t[4]; for(int i=0;i<4;i++){ c+=(u128)a[i]+b[i]; t[i]=(u64)c; c>>=64; }
  if(c || geq(t,N)) subn(t,N); memcpy(r,t,32); }
static void subm(u64 *r, const u64 *a, const u64 *b){ u128 br=0; u64 t[4]; for(int i=0;i<4;i++){ u128 d=(u128)a[i]-b[i]-br; t[i]=(u64)d; br=(d>>64)&1; }
  if(br){ u128 c=0; for(int i=0;i<4;i++){ c+=(u128)t[i]+N[i]; t[i]=(u64)c; c>>=64; } } memcpy(r,t,32); }
static void mmul(u64 *r, const u64 *a, const u64 *b){
  u64 t[6]={0};
  for(int i=0;i<4;i++){
    u128 C=0;
    for(int j=0;j<4;j++){ C += (u128)a[j]*b[i] + t[j]; t[j]=(u64)C; C>>=64; }
    C += t[4]; t[4]=(u64)C; t[5]=(u64)(C>>64);
    u64 m = t[0]*NINV;
    C = (u128)m*N[0] + t[0]; C>>=64;
    for(int j=1;j<4;j++){ C += (u128)m*N[j] + t[j]; t[j-1]=(u64)C; C>>=64; }
    C += t[4]; t[3]=(u64)C; C>>=64; t[4]=t[5]+(u64)C;
  }
  if(t[4] || geq(t,N)) subn(t,N);
  memcpy(r,t,32);
}
static int iszero(const u64 *a){ return !(a[0]|a[1]|a[2]|a[3]); }
static void mpow(u64 *r, const u64 *a, const u64 *e){ u64 x[4]; memcpy(x,ONE,32); for(int i=3;i>=0;i--) for(int b=63;b>=0;b--){ mmul(x,x,x); if((e[i]>>b)&1) mmul(x,x,a);} memcpy(r,x,32); }
static u64 EM2[4];
static void minv(u64 *r, const u64 *a){ mpow(r,a,EM2); }
static void parsehex(u64 *x, const char *s){ memset(x,0,32); int n=strlen(s); for(int k=0;k<n;k++){ char c=s[n-1-k]; int v=(c>='0'&&c<='9')?c-'0':(c|32)-'a'+10; x[k/16] |= (u64)v << (4*(k%16)); } }
static void tomont(u64 *r, const u64 *a){ mmul(r,a,R2); }


/* tau fibres at a 255-bit prime (O026 section 165 re-run): tau(c) = e3/e1 over all pair-free 4-twists c of mu_256; c and -c have the
   same tau, so only the canonical one of {c, -c} is kept (fibre sizes in classes).  Pass 1: 64-bit fingerprints of tau; fingerprint
   runs are unions of true fibres plus false collisions, so their sizes bound the true fibres from above.  Pass 2: the runs at the
   256 polygon values (tau in mu_256) and every run of >= TBIG classes are regrouped exactly.  Usage: tau256 p_hex zeta256_hex */
#include <omp.h>
typedef struct { u64 fp; u64 key[4]; } rec2;
static int cmpu(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
static int cmprec2(const void*a,const void*b){ const rec2*x=a,*y=b; if(x->fp!=y->fp) return x->fp<y->fp?-1:1; return memcmp(x->key,y->key,32); }
static u64 fpof(const u64 *k){ u64 h = k[0]*0x9E3779B97F4A7C15ULL ^ k[1]*0xC2B2AE3D27D4EB4FULL ^ k[2]*0x165667B19E3779F9ULL ^ k[3]; return h ^ (h>>31); }
static int canon(int i,int j,int k,int l){ int a[4]={(i+128)%256,(j+128)%256,(k+128)%256,(l+128)%256};
  for(int x=0;x<4;x++) for(int y=x+1;y<4;y++) if(a[y]<a[x]){int t=a[x];a[x]=a[y];a[y]=t;}
  int b[4]={i,j,k,l}; for(int x=0;x<4;x++){ if(b[x]<a[x]) return 1; if(b[x]>a[x]) return 0; } return 0; }
static u64 X[256][4];
static void e13(int i,int j,int k,int l,u64 *e1,u64 *e3){ u64 s1[4],s2[4],ab[4],cd[4],t[4],u[4];
  addm(s1,X[i],X[j]); addm(s2,X[k],X[l]); addm(e1,s1,s2); mmul(ab,X[i],X[j]); mmul(cd,X[k],X[l]); mmul(t,ab,s2); mmul(u,cd,s1); addm(e3,t,u); }
#define TBIG 21
int main(int argc, char **argv){
  u64 z[4]; parsehex(N, argv[1]); parsehex(z, argv[2]);
  u64 inv=1; for(int i=0;i<7;i++) inv*=2-N[0]*inv; NINV=-inv;
  u64 x[4]={1,0,0,0}; for(int i=0;i<512;i++){ u64 t[4]; addm(t,x,x); memcpy(x,t,32); } memcpy(R2,x,32);
  u64 one[4]={1,0,0,0}; tomont(ONE,one);
  memcpy(EM2,N,32); { u128 br=2; for(int i=0;i<4;i++){ u128 d=(u128)EM2[i]-br; EM2[i]=(u64)d; br=(d>>64)&1; } }
  u64 zm[4]; tomont(zm,z); memcpy(X[0],ONE,32); for(int a=1;a<256;a++) mmul(X[a],X[a-1],zm);
  u64 polyfp[256]; for(int a=0;a<256;a++) polyfp[a]=fpof(X[a]);
  int nth = omp_get_max_threads();
  u64 **fps = malloc(sizeof(u64*)*nth); u64 *nfp = calloc(nth,8), *cap = calloc(nth,8);
  u64 total=0, kept=0, e1zero=0;
  #pragma omp parallel reduction(+:total,kept,e1zero)
  {
    int me = omp_get_thread_num(); cap[me]=1<<20; fps[me]=malloc(8*cap[me]);
    int B=4096; u64 (*E1)[4]=malloc(32*B), (*E3)[4]=malloc(32*B), (*PR)[4]=malloc(32*B);
    #pragma omp for schedule(dynamic,1)
    for(int i=0;i<256;i++){
      int nb=0;
      for(int j=i+1;j<=256;j++){ if(j<256 && j-i==128) continue;
       for(int k=(j<256?j+1:256);k<=256;k++){ if(j<256 && k<256 && (k-i==128||k-j==128)) continue;
        for(int l=(k<256?k+1:256);l<=256;l++){
          int last=(j==256);
          if(!last){ if(k==256||l==256) continue; if(l-i==128||l-j==128||l-k==128) continue; total++; if(!canon(i,j,k,l)) continue;
            u64 e1[4],e3[4]; e13(i,j,k,l,e1,e3); if(iszero(e1)){ e1zero++; continue; }
            memcpy(E1[nb],e1,32); memcpy(E3[nb],e3,32); nb++; }
          if(nb>0 && (nb==B || last)){
            memcpy(PR[0],E1[0],32); for(int t=1;t<nb;t++) mmul(PR[t],PR[t-1],E1[t]);
            u64 iv[4]; minv(iv,PR[nb-1]);
            for(int t=nb-1;t>=0;t--){ u64 ii[4]; if(t>0){ mmul(ii,iv,PR[t-1]); mmul(iv,iv,E1[t]); } else memcpy(ii,iv,32);
              u64 key[4]; mmul(key,E3[t],ii);
              if(nfp[me]==cap[me]){ cap[me]*=2; fps[me]=realloc(fps[me],8*cap[me]); }
              fps[me][nfp[me]++]=fpof(key); kept++; }
            nb=0; }
          if(last) break;
        } if(j==256) break; } }
    }
  }
  u64 n=0; for(int t=0;t<nth;t++) n+=nfp[t];
  u64 *all=malloc(8*n); u64 o=0; for(int t=0;t<nth;t++){ memcpy(all+o,fps[t],8*nfp[t]); o+=nfp[t]; free(fps[t]); }
  qsort(all,n,8,cmpu);
  u64 hist[64]={0}; u64 maxrun=0; u64 nver=0; u64 *ver=malloc(8*(n/TBIG+512)); u64 polyruns=0;
  for(u64 a=0;a<n;){ u64 b=a; while(b<n && all[b]==all[a]) b++; u64 run=b-a;
    int ispoly=0; for(int q=0;q<256;q++) if(polyfp[q]==all[a]) ispoly=1;
    if(ispoly){ ver[nver++]=all[a]; polyruns++; }
    else { hist[run<63?run:63]++; if(run>maxrun) maxrun=run; if(run>=TBIG) ver[nver++]=all[a]; }
    a=b; }
  qsort(ver,nver,8,cmpu);
  fprintf(stderr,"pass 1: %llu twists, %llu canonical kept, %llu with e1 = 0, %llu polygon runs, max non-polygon run %llu classes\n",
    (unsigned long long)total,(unsigned long long)kept,(unsigned long long)e1zero,(unsigned long long)polyruns,(unsigned long long)maxrun);
  free(all);
  /* pass 2: exact regrouping of the runs in ver */
  u64 rcap=1<<22, nr=0; rec2 *R=malloc(sizeof(rec2)*rcap);
  #pragma omp parallel
  {
    int B=4096; u64 (*E1)[4]=malloc(32*B), (*E3)[4]=malloc(32*B), (*PR)[4]=malloc(32*B);
    #pragma omp for schedule(dynamic,1)
    for(int i=0;i<256;i++){
      int nb=0;
      for(int j=i+1;j<=256;j++){ if(j<256 && j-i==128) continue;
       for(int k=(j<256?j+1:256);k<=256;k++){ if(j<256 && k<256 && (k-i==128||k-j==128)) continue;
        for(int l=(k<256?k+1:256);l<=256;l++){
          int last=(j==256);
          if(!last){ if(k==256||l==256) continue; if(l-i==128||l-j==128||l-k==128) continue; if(!canon(i,j,k,l)) continue;
            u64 e1[4],e3[4]; e13(i,j,k,l,e1,e3); if(iszero(e1)) continue;
            memcpy(E1[nb],e1,32); memcpy(E3[nb],e3,32); nb++; }
          if(nb>0 && (nb==B || last)){
            memcpy(PR[0],E1[0],32); for(int t=1;t<nb;t++) mmul(PR[t],PR[t-1],E1[t]);
            u64 iv[4]; minv(iv,PR[nb-1]);
            for(int t=nb-1;t>=0;t--){ u64 ii[4]; if(t>0){ mmul(ii,iv,PR[t-1]); mmul(iv,iv,E1[t]); } else memcpy(ii,iv,32);
              u64 key[4]; mmul(key,E3[t],ii); u64 f=fpof(key);
              u64 lo=0,hi=nver; while(lo<hi){ u64 mid=(lo+hi)/2; if(ver[mid]<f) lo=mid+1; else hi=mid; }
              if(lo<nver && ver[lo]==f){
                #pragma omp critical
                { if(nr==rcap){ rcap*=2; R=realloc(R,sizeof(rec2)*rcap); } R[nr].fp=f; memcpy(R[nr].key,key,32); nr++; }
              } }
            nb=0; }
          if(last) break;
        } if(j==256) break; } }
    }
  }
  qsort(R,nr,sizeof(rec2),cmprec2);
  u64 polysz[256]; int npoly=0; u64 bigmax=0;
  for(u64 a=0;a<nr;){ u64 b=a; while(b<nr && R[b].fp==R[a].fp && !memcmp(R[b].key,R[a].key,32)) b++;
    int isp=-1; for(int q=0;q<256;q++) if(!memcmp(R[a].key,X[q],32)) isp=q;
    if(isp>=0){ if(npoly<256) polysz[npoly++]=b-a; } else if(b-a>bigmax) bigmax=b-a;
    a=b; }
  u64 pmin=~0ULL,pmax=0; for(int q=0;q<npoly;q++){ if(polysz[q]<pmin) pmin=polysz[q]; if(polysz[q]>pmax) pmax=polysz[q]; }
  printf("tau = e3/e1 over %llu canonical classes (each = {c, -c}), %llu with e1 = 0: polygon values %d with exact fibres %llu..%llu classes; "
         "non-polygon fingerprint runs (upper bounds) histogram:", (unsigned long long)kept,(unsigned long long)e1zero,npoly,(unsigned long long)pmin,(unsigned long long)pmax);
  for(int r=1;r<64;r++) if(hist[r]) printf(" %d:%llu",r,(unsigned long long)hist[r]);
  printf("; max non-polygon run %llu classes (exact max among runs >= %d: %llu)\n",(unsigned long long)maxrun,TBIG,(unsigned long long)bigmax);
  return 0;
}
