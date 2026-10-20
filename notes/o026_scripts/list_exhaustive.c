// Exhaustive list of a syndrome s over all t-subsets of mu_n: T passes iff F_i = sum_j lambda_j s_{i+j} = 0, i=1..a,
// where lambda = coefficients of prod_{x in T}(X - x).  Update on adding x: F'_i = F_{i+1} - x F_i.
// usage: listex n L t < (omega, s_1..s_L) ; prints passing subsets as bitmasks (n <= 64)
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#define P 998244353ULL
static int n,L,t; static uint64_t pts[64]; static uint64_t F[64][64]; static long long found=0, leaves=0;
static void dfs(int start,int d,uint64_t mask){
    if(d==t){ leaves++; int len=L-t; for(int i=0;i<len;i++) if(F[d][i]) return; found++; printf("%llx\n",(unsigned long long)mask); return; }
    int len=L-d;
    for(int j=start;j<=n-(t-d);j++){
        uint64_t x=pts[j];
        for(int i=0;i<len-1;i++){ uint64_t v=F[d][i+1]+P-(x*F[d][i])%P; F[d+1][i]=v>=P?v-P:v; }
        dfs(j+1,d+1,mask|(1ULL<<j));
    }
}
int main(int argc,char**argv){
    n=atoi(argv[1]); L=atoi(argv[2]); t=atoi(argv[3]);
    unsigned long long w; scanf("%llu",&w); pts[0]=1; for(int i=1;i<n;i++) pts[i]=pts[i-1]*w%P;
    for(int i=0;i<L;i++){ unsigned long long v; scanf("%llu",&v); F[0][i]=v; }
    dfs(0,0,0);
    fprintf(stderr,"leaves %lld found %lld\n",leaves,found);
    return 0;
}
