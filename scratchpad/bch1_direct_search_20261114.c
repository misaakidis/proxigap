/* Exact characteristic-zero search in Z[x]/(x^(N/2)+1).
 * Every tested coefficient is an int64 vector. Energy comparisons use
 * unsigned __int128, with n<=62 so all sums fit. Search is heuristic;
 * zero/nonzero decisions and accepted energy comparisons are exact.
 * Compile: cc -O3 -std=c11 ... -o /tmp/bch1_direct_search
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <inttypes.h>
#include <assert.h>

#define DMAX 64
#define JMAX 33
typedef unsigned __int128 energy;
typedef int64_t Poly[JMAX][DMAX];
static uint64_t state=20261114;
static uint64_t rnd(void){state^=state<<13;state^=state>>7;state^=state<<17;return state;}
static void shiftadd(int64_t *dst,const int64_t *src,int root,int D,int sign){
    for(int i=0;i<D;i++){
        int e=(i+root)%(2*D);
        dst[e%D]+=(e<D?sign:-sign)*src[i];
    }
}
static void records(Poly P,const int *T,int n,int j,int D){
    memset(P,0,sizeof(Poly));P[0][0]=1;
    for(int t=0;t<n;t++)for(int l=(t+1<j?t+1:j);l>=1;l--)
        shiftadd(P[l],P[l-1],T[t],D,1);
}
static energy norm(const int64_t *a,int D,int parity){
    energy v=0;
    for(int i=0;i<D;i++)if(parity<0||i%2==parity){
        __int128 x=a[i];v+=(energy)(x*x);
    }
    return v;
}
static void printenergy(energy x){
    char s[50];int n=0;do{s[n++]=(char)('0'+x%10);x/=10;}while(x);
    while(n)putchar(s[--n]);
}
static void printset(const int *T,int n){
    putchar('[');for(int i=0;i<n;i++)printf("%s%d",i?",":"",T[i]);putchar(']');
}
static void controls(void){
    Poly P;
    int T[]={0,8};records(P,T,2,1,8);assert(norm(P[1],8,-1)==0);
    int U[]={0,4,3,9};records(P,U,4,2,8);
    assert(norm(P[2],8,0)==0&&norm(P[2],8,1)>0);
    puts("{\"test\":\"controls\",\"antipodal_zero\":true,\"one_block_zero\":true}");
}
int main(int argc,char **argv){
    int restarts=argc>1?atoi(argv[1]):300;
    int moves=argc>2?atoi(argv[2]):3000;
    int lex=argc>3?atoi(argv[3]):0;
    controls();
    for(int D=16;D<=64;D*=2){
        uint64_t trials=0,onezero=0,bothzero=0,accepted=0;
        energy best=(energy)-1;int bestT[64],bestn=0,bestj=0;
        int firstT[64],firstn=0,firstj=0;energy rescue=0;
        for(int r=0;r<restarts;r++){
            int n=8+(int)(rnd()%(D-8));if(n>56)n=56;
            int j=(r%2==0)?n/2:4+(int)(rnd()%(n/2-3));
            int T[64],used[64]={0};
            if(lex==2){
                n=D-2;j=n/2;int i=0;
                for(int a=0;a<D;a++)if(a!=0&&a!=4){
                    T[i++]=a+(int)(rnd()%2)*D;used[a]=1;
                }
            }else{
                for(int i=0;i<n;i++){
                    int a;do{a=(int)(rnd()%D);}while(used[a]);used[a]=1;
                    T[i]=a+(int)(rnd()%2)*D;
                }
            }
            Poly P,Q,R;records(P,T,n,j,D);energy old=norm(P[j],D,-1);
            if(lex==2)for(int i=0;i<D;i++)assert(P[j][i]%2==0);
            for(int step=0;step<moves;step++){
                int at=(int)(rnd()%n),root;
                if(lex==2||rnd()%3==0)root=(T[at]+D)%(2*D);
                else{
                    int a;do{a=(int)(rnd()%D);}while(used[a]&&a!=T[at]%D);
                    root=a+(int)(rnd()%2)*D;
                }
                memset(Q,0,sizeof(Poly));Q[0][0]=1;
                for(int l=1;l<=j;l++){
                    memcpy(Q[l],P[l],D*sizeof(int64_t));
                    shiftadd(Q[l],Q[l-1],T[at],D,-1);
                }
                memcpy(R,Q,sizeof(Poly));
                for(int l=1;l<=j;l++)shiftadd(R[l],Q[l-1],root,D,1);
                energy e0=norm(R[j],D,0),e1=norm(R[j],D,1),e=e0+e1;
                if(lex==2)for(int i=0;i<D;i++)assert(R[j][i]%2==0);
                trials++;
                int neven=0;
                for(int i=0;i<n;i++)neven+=((i==at?root:T[i])%2==0);
                // Both children must be nontrivial: no all-even/all-odd shortcuts.
                if(neven>=3&&n-neven>=3&&(e0==0||e1==0)){
                    onezero++;
                    if(!firstn){
                        memcpy(firstT,T,n*sizeof(int));firstT[at]=root;
                        firstn=n;firstj=j;rescue=e;
                    }
                }
                if(e==0){
                    bothzero++;
                    printf("{\"ZERO\":true,\"N\":%d,\"j\":%d,\"T\":",2*D,j);
                    T[at]=root;printset(T,n);puts("}");fflush(stdout);return 2;
                }
                if(e<best){
                    best=e;memcpy(bestT,T,n*sizeof(int));bestT[at]=root;bestn=n;bestj=j;
                }
                energy primary=r%2?e1:e0;
                energy oldprimary=norm(P[j],D,r%2);
                if((!lex&&e<=old)||(lex&&(primary<oldprimary||(primary==oldprimary&&e<=old)))){
                    used[T[at]%D]=0;used[root%D]=1;T[at]=root;
                    memcpy(P,R,sizeof(Poly));old=e;accepted++;
                }
                if(step%511==0){ // Independent reconstruction audits update arithmetic.
                    Poly check;records(check,T,n,j,D);
                    for(int l=0;l<=j;l++)for(int i=0;i<D;i++)assert(check[l][i]==P[l][i]);
                }
            }
        }
        printf("{\"N\":%d,\"lexicographic\":%d,\"proposals\":%" PRIu64 ",\"accepted\":%" PRIu64
               ",\"mixed_one_block_zero\":%" PRIu64 ",\"both_zero\":%" PRIu64
               ",\"minimum_energy\":",2*D,lex,trials,accepted,onezero,bothzero);
        printenergy(best);printf(",\"min_j\":%d,\"min_T\":",bestj);printset(bestT,bestn);
        printf(",\"rescue_j\":%d,\"rescue_T\":",firstj);printset(firstT,firstn);
        printf(",\"rescue_energy\":");printenergy(rescue);puts("}");fflush(stdout);
    }
    return 0;
}
