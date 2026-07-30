"""R82 part 2 -- the redirect: the polynomial threshold is the NEAR-FLIP ELIMINATION
threshold, a counting statement, not a valuation-descent.  Measure the count of low-ord
(non-flip) band-killers vs p and its elimination threshold vs 1/gamma.
"""
import itertools, collections, math
from fractions import Fraction
exec(open('experiments/r82_wreath_forcing.py').read().split("if __name__")[0])

def nonflip_count(n,q,t,p):
    """#band-killers with ord < phi(n) (i.e. c_fold != 0 mod 2 -- the resistant ones)."""
    ks=killers(n,q,t,p)
    h=n//2
    nf=sum(1 for c in ks if level_ord(c,n)<h)
    return len(ks),nf

if __name__=='__main__':
    print("=== NEAR-FLIP (non-flip killer) ELIMINATION THRESHOLD vs 1/gamma ===",flush=True)
    print("  threshold = least p with ZERO non-flip killers (all survivors are full flips).",flush=True)
    print("  If polynomial in 1/gamma, the construction's target is a COUNTING bound on near-flips.",flush=True)
    print("  n   q  t  1/gamma   elim-p   log2p   (nonflip count trend)",flush=True)
    for (n,q,t) in [(16,1,4),(16,2,4),(16,3,4),(32,2,4),(32,3,4),(64,3,4)]:
        ig=Fraction(n,q)
        p=n+1; thr=None; trend=[]
        while p<50000:
            if is_prime(p) and (p-1)%n==0 and proot(n,p):
                tot,nf=nonflip_count(n,q,t,p)
                if tot>0:
                    trend.append((p,nf))
                    if nf==0 and thr is None: thr=p
                    if thr is not None and len([x for x in trend[-3:] if x[1]==0])>=3: break
            p+=1
        tr=" ".join("%d:%d"%(pp,nf) for pp,nf in trend[:8])
        print("  %2d  %d  %d  %5s   %6s   %5s   %s"
              %(n,q,t,str(ig),thr if thr else "none",
                ("%.2f"%math.log2(thr)) if thr else "nan",tr),flush=True)
