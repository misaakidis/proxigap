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

/* iota count at a 255-bit prime (port of the parallel session's iota_keep.c): for one odd y in mu_256 and every pair-free 4-twist c of
   mu_256, v = iota_c(y) = (B(y) e4 + A(y) e3)/(y B(y)), A = Y^2 + e2 Y + e4, B = -e1 Y - e3; coset key v^128 (cosets of mu_128).
   c and -c give the same v exactly, so only the canonical one of {c, -c} is kept.  Pass 1: 64-bit fingerprints, sorted; pass 2: the
   twists with repeated fingerprints are recomputed with full keys and grouped exactly.  Usage: iota256 p_hex zeta256_hex yexp */
#include <omp.h>
typedef struct { u64 fp; u64 key[4]; int t[4]; } rec;
static int cmprec(const void*a,const void*b){ u64 x=((rec*)a)->fp,y=((rec*)b)->fp; return x<y?-1:x>y; }
static u64 fpof(const u64 *k){ u64 h = k[0]*0x9E3779B97F4A7C15ULL ^ k[1]*0xC2B2AE3D27D4EB4FULL ^ k[2]*0x165667B19E3779F9ULL ^ k[3]; return h ^ (h>>31); }
static int cmpu(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
static int canon(int i,int j,int k,int l){ int a[4]={(i+128)%256,(j+128)%256,(k+128)%256,(l+128)%256};
  for(int x=0;x<4;x++) for(int y=x+1;y<4;y++) if(a[y]<a[x]){int t=a[x];a[x]=a[y];a[y]=t;}
  int b[4]={i,j,k,l}; for(int x=0;x<4;x++){ if(b[x]<a[x]) return 1; if(b[x]>a[x]) return 0; } return 0; }
static u64 X[256][4], Ym[4], YY[4];
/* compute num and den = y*B(y) for twist (i,j,k,l); returns 0 if B(y) = 0 (linear type) */
static int numden(int i,int j,int k,int l,u64 *num,u64 *den){
  u64 s1[4],s2[4],e1[4],e2[4],e3[4],e4[4],ab[4],cd[4],t[4],u[4],Ay[4],By[4];
  addm(s1,X[i],X[j]); addm(s2,X[k],X[l]); addm(e1,s1,s2);
  mmul(ab,X[i],X[j]); mmul(cd,X[k],X[l]); addm(t,ab,cd); mmul(u,s1,s2); addm(e2,t,u);
  mmul(t,ab,s2); mmul(u,cd,s1); addm(e3,t,u); mmul(e4,ab,cd);
  mmul(t,e2,Ym); addm(u,YY,t); addm(Ay,u,e4);
  mmul(t,e1,Ym); addm(u,t,e3); u64 z[4]={0,0,0,0}; subm(By,z,u);
  if(iszero(By)) return 0;
  mmul(t,By,e4); mmul(u,Ay,e3); addm(num,t,u); mmul(den,Ym,By); return 1; }
static void keyof(u64 *key, const u64 *num, const u64 *dinv){ u64 v[4]; mmul(v,num,dinv); for(int s=0;s<7;s++) mmul(v,v,v); memcpy(key,v,32); }
int main(int argc, char **argv){
  u64 z[4]; parsehex(N, argv[1]); parsehex(z, argv[2]); int yexp = atoi(argv[3]);
  u64 inv=1; for(int i=0;i<7;i++) inv*=2-N[0]*inv; NINV=-inv;
  u64 x[4]={1,0,0,0}; for(int i=0;i<512;i++){ u64 t[4]; addm(t,x,x); memcpy(x,t,32); } memcpy(R2,x,32);
  u64 one[4]={1,0,0,0}; tomont(ONE,one);
  memcpy(EM2,N,32); { u128 br=2; for(int i=0;i<4;i++){ u128 d=(u128)EM2[i]-br; EM2[i]=(u64)d; br=(d>>64)&1; } }
  u64 zm[4]; tomont(zm,z); memcpy(X[0],ONE,32); for(int a=1;a<256;a++) mmul(X[a],X[a-1],zm);
  { u64 t[4]; mmul(t,X[255],zm); if(memcmp(t,ONE,32)){ fprintf(stderr,"zeta^256 != 1\n"); return 1; } }
  memcpy(Ym,X[yexp],32); mmul(YY,Ym,Ym);
  u64 total=0, lin=0, zeronum=0, kept=0;
  int nth = omp_get_max_threads();
  u64 **fps = malloc(sizeof(u64*)*nth); u64 *nfp = calloc(nth,8), *cap = calloc(nth,8);
  #pragma omp parallel reduction(+:total,lin,zeronum,kept)
  {
    int me = omp_get_thread_num(); cap[me]=1<<20; fps[me]=malloc(8*cap[me]);
    int B=4096; u64 (*NUM)[4]=malloc(32*B), (*DEN)[4]=malloc(32*B), (*PR)[4]=malloc(32*B);
    #pragma omp for schedule(dynamic,1)
    for(int i=0;i<256;i++){
      int nb=0;
      for(int j=i+1;j<256;j++){ if(j-i==128) continue;
       for(int k=j+1;k<256;k++){ if(k-i==128||k-j==128) continue;
        for(int l=k+1;l<256;l++){ if(l-i==128||l-j==128||l-k==128) continue;
          total++;
          if(!canon(i,j,k,l)) continue;
          u64 num[4],den[4];
          if(!numden(i,j,k,l,num,den)){ lin++; continue; }
          if(iszero(num)){ zeronum++; continue; }
          memcpy(NUM[nb],num,32); memcpy(DEN[nb],den,32); nb++;
          if(nb==B || (l==255 && k==254 && j==253)){ /* flush handled below */ }
          if(nb==B){
            memcpy(PR[0],DEN[0],32); for(int t=1;t<nb;t++) mmul(PR[t],PR[t-1],DEN[t]);
            u64 iv[4]; minv(iv,PR[nb-1]);
            for(int t=nb-1;t>=0;t--){ u64 ii[4]; if(t>0){ mmul(ii,iv,PR[t-1]); mmul(iv,iv,DEN[t]); } else memcpy(ii,iv,32);
              u64 key[4]; keyof(key,NUM[t],ii);
              if(nfp[me]==cap[me]){ cap[me]*=2; fps[me]=realloc(fps[me],8*cap[me]); }
              fps[me][nfp[me]++]=fpof(key); kept++; }
            nb=0; }
      }}}
      if(nb){
        memcpy(PR[0],DEN[0],32); for(int t=1;t<nb;t++) mmul(PR[t],PR[t-1],DEN[t]);
        u64 iv[4]; minv(iv,PR[nb-1]);
        for(int t=nb-1;t>=0;t--){ u64 ii[4]; if(t>0){ mmul(ii,iv,PR[t-1]); mmul(iv,iv,DEN[t]); } else memcpy(ii,iv,32);
          u64 key[4]; keyof(key,NUM[t],ii);
          if(nfp[me]==cap[me]){ cap[me]*=2; fps[me]=realloc(fps[me],8*cap[me]); }
          fps[me][nfp[me]++]=fpof(key); kept++; }
        nb=0; }
    }
  }
  u64 n=0; for(int t=0;t<nth;t++) n+=nfp[t];
  u64 *all=malloc(8*n); u64 o=0; for(int t=0;t<nth;t++){ memcpy(all+o,fps[t],8*nfp[t]); o+=nfp[t]; free(fps[t]); }
  qsort(all,n,8,cmpu);
  /* repeated fingerprints */
  u64 ndup=0; u64 *dup=malloc(8*n/2+8);
  for(u64 t=1;t<n;t++) if(all[t]==all[t-1] && (ndup==0 || dup[ndup-1]!=all[t])) dup[ndup++]=all[t];
  fprintf(stderr,"pass 1: %llu twists, %llu canonical kept, %llu linear, %llu zero numerators, %llu repeated fingerprints\n",
    (unsigned long long)total,(unsigned long long)kept,(unsigned long long)lin,(unsigned long long)zeronum,(unsigned long long)ndup);
  free(all);
  /* pass 2: records for twists with repeated fingerprints */
  rec *R=malloc(sizeof(rec)*(ndup*16+16)); u64 nr=0;
  #pragma omp parallel
  {
    int B=4096; u64 (*NUM)[4]=malloc(32*B), (*DEN)[4]=malloc(32*B), (*PR)[4]=malloc(32*B); int (*TW)[4]=malloc(16*B);
    #pragma omp for schedule(dynamic,1)
    for(int i=0;i<256;i++){
      int nb=0;
      for(int j=i+1;j<=256;j++){ if(j<256 && j-i==128) continue;
       for(int k=(j<256?j+1:256);k<=256;k++){ if(j<256 && k<256 && (k-i==128||k-j==128)) continue;
        for(int l=(k<256?k+1:256);l<=256;l++){
          int last = (j==256);  /* sentinel: flush at the end of this i */
          if(!last){ if(k==256||l==256) continue; if(l-i==128||l-j==128||l-k==128) continue; if(!canon(i,j,k,l)) continue;
            u64 num[4],den[4]; if(!numden(i,j,k,l,num,den) || iszero(num)) continue;
            memcpy(NUM[nb],num,32); memcpy(DEN[nb],den,32); TW[nb][0]=i;TW[nb][1]=j;TW[nb][2]=k;TW[nb][3]=l; nb++; }
          if(nb>0 && (nb==B || last)){
            memcpy(PR[0],DEN[0],32); for(int t=1;t<nb;t++) mmul(PR[t],PR[t-1],DEN[t]);
            u64 iv[4]; minv(iv,PR[nb-1]);
            for(int t=nb-1;t>=0;t--){ u64 ii[4]; if(t>0){ mmul(ii,iv,PR[t-1]); mmul(iv,iv,DEN[t]); } else memcpy(ii,iv,32);
              u64 key[4]; keyof(key,NUM[t],ii); u64 f=fpof(key);
              u64 lo=0,hi=ndup; while(lo<hi){ u64 mid=(lo+hi)/2; if(dup[mid]<f) lo=mid+1; else hi=mid; }
              if(lo<ndup && dup[lo]==f){
                #pragma omp critical
                { R[nr].fp=f; memcpy(R[nr].key,key,32); memcpy(R[nr].t,TW[t],16); nr++; }
              } }
            nb=0; }
          if(last) break;
        } if(j==256) break; } }
    }
  }
  /* group exactly by full key */
  qsort(R,nr,sizeof(rec),cmprec);
  u64 hist[64]={0}; u64 maxrun=1;
  for(u64 a=0;a<nr;){ u64 b=a; while(b<nr && R[b].fp==R[a].fp) b++;
    /* within equal fp, count exact key classes */
    char *done=calloc(b-a,1);
    for(u64 s=a;s<b;s++){ if(done[s-a]) continue; u64 cnt=0; for(u64 t2=s;t2<b;t2++) if(!done[t2-a] && !memcmp(R[t2].key,R[s].key,32)){ done[t2-a]=1; cnt++; }
      if(cnt>1){ hist[cnt<63?cnt:63]++; if(cnt>maxrun) maxrun=cnt; } }
    free(done); a=b; }
  printf("canonical twists %llu (each stands for c and -c); linear (B(y)=0) %llu; classes sharing a mu_128-coset with another class:", (unsigned long long)kept,(unsigned long long)lin);
  for(int r=2;r<64;r++) if(hist[r]) printf(" %d:%llu",r,(unsigned long long)hist[r]);
  printf("; max canonical twists per coset %llu, i.e. %llu twists\n",(unsigned long long)maxrun,(unsigned long long)(2*maxrun));
  return 0;
}
