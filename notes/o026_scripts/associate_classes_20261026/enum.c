#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#define D 32
#define H 16
#define K (H+1)
static double M[D][H], G[D][K], Gp[K][D];
typedef struct { uint64_t key; uint32_t code; uint32_t flag; } rec;
static rec *R; static size_t nr=0;
static double part[H+1][D]; static int coef[H];
static inline uint64_t mix(uint64_t h, int64_t v){ h ^= (uint64_t)v + 0x9e3779b97f4a7c15ULL + (h<<6) + (h>>2); return h; }
static void leaf(const double *x){
  double L[D], co[K], res[D];
  for(int k=0;k<D;k++) L[k]=log(fabs(x[k]));
  for(int j=0;j<K;j++){ double s=0; for(int k=0;k<D;k++) s+=Gp[j][k]*L[k]; co[j]=s; }
  for(int k=0;k<D;k++){ double s=0; for(int j=0;j<K;j++) s+=G[k][j]*co[j]; res[k]=L[k]-s; }
  double rr[K]; for(int j=0;j<H;j++) rr[j]=1.0; rr[H]=H-0.5;
  double c0=co[0]; uint64_t hsh=1469598103934665603ULL;
  for(int k=0;k<D;k++) hsh=mix(hsh,(int64_t)llround(res[k]*1000.0));
  for(int j=1;j<H;j++){ double v=co[j]-c0*rr[j]; v=v-floor(v); int64_t q=llround(v*1000.0)%1000; hsh=mix(hsh,q); }
  { double v=co[H]-c0*rr[H]; v=v/0.5; v=v-floor(v); int64_t q=llround(v*1000.0)%1000; hsh=mix(hsh,q); }
  double ln=0; for(int k=0;k<D;k++) ln+=L[k]; ln/=log(2.0); double t2=2*ln; int two=fabs(t2-nearbyint(t2))<1e-6;
  uint32_t code=0; for(int j=H-1;j>=0;j--) code=code*3+(uint32_t)(coef[j]+1);
  R[nr].key=hsh; R[nr].code=code; R[nr].flag=two; nr++;
}
static void dfs(int j, int started){
  if(j==H){ if(started) leaf(part[H]); return; }
  for(int v=-1; v<=1; v++){
    if(!started && v==-1) continue;
    coef[j]=v;
    for(int k=0;k<D;k++) part[j+1][k]=part[j][k]+v*M[k][j];
    dfs(j+1, started||v!=0);
  }
  coef[j]=0;
}
static int cmp(const void*a,const void*b){ const rec*x=a,*y=b; return x->key<y->key?-1:x->key>y->key; }
int main(){
  FILE*f=fopen("mat.txt","r"); int d,h; fscanf(f,"%d %d",&d,&h);
  for(int k=0;k<D;k++) for(int j=0;j<H;j++) fscanf(f,"%lf",&M[k][j]);
  for(int k=0;k<D;k++) for(int j=0;j<K;j++) fscanf(f,"%lf",&G[k][j]);
  for(int j=0;j<K;j++) for(int k=0;k<D;k++) fscanf(f,"%lf",&Gp[j][k]);
  fclose(f);
  size_t cap=21600000; R=malloc(cap*sizeof(rec)); memset(part,0,sizeof part);
  dfs(0,0);
  fprintf(stderr,"vectors %zu\n",nr);
  qsort(R,nr,sizeof(rec),cmp);
  long hist[2][64]={{0}}; size_t i=0; FILE*g=fopen("groups.txt","w");
  while(i<nr){ size_t j=i; while(j<nr&&R[j].key==R[i].key) j++; size_t s=j-i; int t=R[i].flag;
    hist[t][s>63?63:s]++;
    if(s>1){ fprintf(g,"%d %zu",t,s); for(size_t q=i;q<j;q++) fprintf(g," %u",R[q].code); fprintf(g,"\n"); }
    i=j; }
  fclose(g);
  for(int t=0;t<2;t++){ printf("two=%d:",t); for(int s=1;s<64;s++) if(hist[t][s]) printf(" %d:%ld",s,hist[t][s]); printf("\n"); }
  return 0;
}
