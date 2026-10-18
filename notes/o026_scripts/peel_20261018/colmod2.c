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
int main(int argc, char **argv){
  int L = atoi(argv[1]); u64 z[4]; parsehex(N, argv[2]); parsehex(z, argv[3]);
  /* NINV = -N^{-1} mod 2^64 */
  u64 inv=1; for(int i=0;i<7;i++) inv*=2-N[0]*inv; NINV=-inv;
  /* R2 = 2^512 mod N by doubling */
  u64 x[4]={1,0,0,0}; for(int i=0;i<512;i++){ u64 t[4]; addm(t,x,x); memcpy(x,t,32); } memcpy(R2,x,32);
  u64 one[4]={1,0,0,0}; tomont(ONE,one);
  memcpy(EM2,N,32); { u128 br=2; for(int i=0;i<4;i++){ u128 d=(u128)EM2[i]-br; EM2[i]=(u64)d; br=(d>>64)&1; } }
  u64 zm[4]; tomont(zm,z);
  u64 (*X)[4] = malloc(sizeof(u64[4])*L); memcpy(X[0],ONE,32); for(int a=1;a<L;a++) mmul(X[a],X[a-1],zm);
  { u64 t[4]; mmul(t,X[L-1],zm); if(memcmp(t,ONE,32)){ fprintf(stderr,"zeta^L != 1\n"); return 1; } }
  int NT = 0; for(int a=0;a<L;a++) for(int b=a+1;b<L;b++) for(int c=b+1;c<L;c++) if(((a%2==0)+(b%2==0)+(c%2==0))>=2) NT++;
  int (*T)[3] = malloc(sizeof(int[3])*NT); u64 (*E)[3][4] = malloc(sizeof(u64[3][4])*NT); u64 (*mask)[4] = malloc(32*(size_t)NT);
  int k=0;
  for(int a=0;a<L;a++) for(int b=a+1;b<L;b++) for(int c=b+1;c<L;c++){
    if(((a%2==0)+(b%2==0)+(c%2==0))<2) continue;
    T[k][0]=a;T[k][1]=b;T[k][2]=c; u64 s[4],q[4],r[4];
    addm(s,X[a],X[b]); addm(E[k][0],s,X[c]);
    mmul(q,X[a],X[b]); mmul(r,X[a],X[c]); addm(s,q,r); mmul(r,X[b],X[c]); addm(E[k][1],s,r);
    mmul(r,q,X[c]); memcpy(E[k][2],r,32);
    mask[k][0]=mask[k][1]=mask[k][2]=mask[k][3]=0; for(int i=0;i<3;i++){ int v=T[k][i]; mask[k][v>>6] |= 1ULL<<(v&63); }
    k++;
  }
  int nT1=0; for(int i=0;i<NT;i++) if(T[i][0]==0) nT1++;
  #pragma omp parallel
  {
    u64 (*D1)[4]=malloc(32*(size_t)NT), (*PR)[4]=malloc(32*(size_t)NT), (*K2)[4]=malloc(32*(size_t)NT), (*K3)[4]=malloc(32*(size_t)NT);
    int *idx=malloc(sizeof(int)*NT); int HS=1<<21; u64 *hfp=malloc(8*(size_t)HS); int *hix=malloc(4*(size_t)HS); int *hgen=calloc(HS,4); int gen=0;
    int *nxt=malloc(sizeof(int)*NT); int *head=malloc(sizeof(int)*NT); int *cnt=malloc(sizeof(int)*NT);
    char *buf=malloc(1<<20);
    #pragma omp for schedule(dynamic,4)
    for(int t1=0;t1<NT;t1++){
      if(T[t1][0]!=0) continue;
      gen++; int n=0;
      for(int t2=0;t2<NT;t2++){ if((mask[t2][0]&mask[t1][0])||(mask[t2][1]&mask[t1][1])||(mask[t2][2]&mask[t1][2])||(mask[t2][3]&mask[t1][3])) continue; idx[n++]=t2; }
      /* d = E2 - E1 ; choose pivot coordinate: d1 if nonzero else d2 else d3 */
      int *piv=malloc(sizeof(int)*n);
      for(int i=0;i<n;i++){ int t2=idx[i]; u64 d[4]; piv[i]=0;
        for(int c=0;c<3;c++){ subm(d,E[t2][c],E[t1][c]); if(!iszero(d)){ piv[i]=c; memcpy(D1[i],d,32); break; } } }
      /* batch inversion of D1 */
      memcpy(PR[0],D1[0],32); for(int i=1;i<n;i++) mmul(PR[i],PR[i-1],D1[i]);
      u64 iv[4]; minv(iv,PR[n-1]);
      for(int i=n-1;i>=0;i--){ u64 ii[4]; if(i>0){ mmul(ii,iv,PR[i-1]); mmul(iv,iv,D1[i]); } else memcpy(ii,iv,32);
        int t2=idx[i]; u64 d[4]; int c0=piv[i]; int o1=(c0+1)%3, o2=(c0+2)%3; /* keys: other coordinates / pivot, with pivot id */
        subm(d,E[t2][o1],E[t1][o1]); mmul(K2[i],d,ii); subm(d,E[t2][o2],E[t1][o2]); mmul(K3[i],d,ii); }
      for(int i=0;i<n;i++){ head[i]=-1; cnt[i]=0; }
      for(int i=0;i<n;i++){
        u64 fp = K2[i][0]*0x9E3779B97F4A7C15ULL ^ K3[i][0]*0xC2B2AE3D27D4EB4FULL ^ K2[i][3] ^ (K3[i][1]<<1) ^ ((u64)piv[i]*0x632BE59BD9B4E019ULL);
        u64 h = (fp ^ (fp>>29)) & (HS-1);
        int found=-1;
        while(hgen[h]==gen){ int j=hix[h]; if(hfp[h]==fp && piv[j]==piv[i] && !memcmp(K2[j],K2[i],32) && !memcmp(K3[j],K3[i],32)){ found=j; break; } h=(h+1)&(HS-1); }
        if(found<0){ hgen[h]=gen; hfp[h]=fp; hix[h]=i; }
        else { nxt[i]=head[found]; head[found]=i; cnt[found]++; }
      }
      int pos=0;
      for(int i=0;i<n;i++) if(cnt[i]>0){
        pos+=sprintf(buf+pos,"G %d %d %d",t1,cnt[i]+1,idx[i]);
        for(int j=head[i];j>=0;j=nxt[j]) pos+=sprintf(buf+pos," %d",idx[j]);
        pos+=sprintf(buf+pos,"\n");
        if(pos>(1<<20)-4096){ 
          #pragma omp critical
          { fwrite(buf,1,pos,stdout); } pos=0; }
      }
      if(pos){
        #pragma omp critical
        { fwrite(buf,1,pos,stdout); fflush(stdout); } }
      free(piv);
    }
  }
  fprintf(stderr,"done: %d triples, %d T1\n",NT,nT1);
  return 0;
}
