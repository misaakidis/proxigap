/* NS1003 -- the exhaustive walk behind experiments/ns1003ds_locus32.py.
 *
 *   L_h = { V subset Z/h : e_3(V) = 0 in F_2[y]/(y^h - 1) },  |V| >= 3.
 *
 * Gray-code walk over all 2^h subsets with an O(1) update of (e_1,e_2,e_3):
 * at step i flip class b = ctz(i), which is one XOR-and-rotate per elementary
 * symmetric function.  2^32 is not a Python loop, which is why this is C.
 *
 *   cc -O3 -o L32 ns1003ds_locus32_walk.c
 *   ./L32 32 l32.txt        ->  h=32  |L_h| (size>=3) = 656   density 1.52737e-05%
 *   ./L32 16 l16.txt        ->  h=16  |L_h| (size>=3) = 40
 *
 * Everything the conclusions rest on is re-verified in stdlib Python by the
 * harness; only COMPLETENESS of the census comes from here.
 *
 * The prize is not proved.
 */
/* L_h = { V subset Z/h : e_3(V) = 0 in F_2[y]/(y^h - 1) }.
   Gray-code walk over all 2^h subsets with O(1) update of (e_1,e_2,e_3). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int H;
static uint32_t MASK;
static inline uint32_t rot(uint32_t p, int c){ c%=H; if(!c) return p;
    return ((p<<c)|(p>>(H-c))) & MASK; }

int main(int argc,char**argv){
    H = atoi(argv[1]); MASK = (H==32)?0xFFFFFFFFu:((1u<<H)-1u);
    uint32_t e1=0,e2=0,e3=0, V=0;
    long long found=0, checked=0;
    /* Gray code: at step i (1..2^H-1) flip bit b = ctz(i) */
    unsigned long long total = 1ULL<<H;
    FILE*f=fopen(argc>2?argv[2]:"/dev/null","w");
    for(unsigned long long i=1;i<total;i++){
        int b = __builtin_ctzll(i);
        uint32_t yb = 1u<<b;
        if(V & yb){                      /* REMOVE class b */
            e1 ^= yb;
            e2 ^= rot(e1,b);
            e3 ^= rot(e2,b);
            V ^= yb;
        }else{                           /* ADD class b */
            e3 ^= rot(e2,b);
            e2 ^= rot(e1,b);
            e1 ^= yb;
            V ^= yb;
        }
        checked++;
        if(e3==0 && __builtin_popcount(V)>=3){ found++; fprintf(f,"%u\n",V); }
    }
    fclose(f);
    printf("h=%d  subsets walked %lld   |L_h| (size>=3) = %lld   density %.6g%%\n",
           H, checked, found, 100.0*found/(double)total);
    return 0;
}
