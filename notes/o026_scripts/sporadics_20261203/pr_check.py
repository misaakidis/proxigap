# Interior intersection points of the diagonals of the regular n-gon: count points (other than the centre) where exactly
# k diagonals meet, compare a_3(n)/n with Poonen-Rubinstein's formula specialised to n = 2^k; also count exterior
# concurrency points of >= 3 chord-lines (Frégier points of hyperbolic involutions), excluding parallel classes.
import numpy as np, itertools, math
from collections import Counter
def a3_formula(n):
    two=-math.comb(n//2,2)-(-5*n**3+45*n**2-70*n+24)//24+3*n//2+1
    assert ((-5*n**3+45*n**2-70*n+24)%24==0) and two%2==0
    return two//2
for n in (8,16,32,64):
    P=np.exp(2j*np.pi*np.arange(n)/n)
    inter=Counter(); exter=Counter()
    for a,b,c,d in itertools.combinations(range(n),4):
        for (p,q),(r,s) in (((a,c),(b,d)),((a,b),(c,d)),((a,d),(b,c))):
            z1,z2,z3,z4=P[p],P[q],P[r],P[s]
            # intersection of lines z1z2 and z3z4
            den=(z1-z2).conjugate()*(z3-z4)-(z1-z2)*(z3-z4).conjugate()
            if abs(den)<1e-12: continue   # parallel
            num=(z1.conjugate()*z2-z1*z2.conjugate())*(z3-z4)-(z1-z2)*(z3.conjugate()*z4-z3*z4.conjugate())
            X=num/den
            if abs(X)<1e-9: continue      # centre
            key=(round(X.real,8),round(X.imag,8),frozenset([frozenset((p,q)),frozenset((r,s))]))
            tgt=inter if abs(X)<1-1e-9 else exter
            tgt[(round(X.real,8),round(X.imag,8))]+=1
    def mult(C):   # pairs of chords through a point = C(k,2)
        out=Counter()
        for v in C.values():
            k=int(round((1+math.sqrt(1+8*v))/2)); out[k]+=1
        return out
    mi=mult(inter); me=mult(exter)
    print(f"n={n}: interior points by #chords {dict(sorted(mi.items()))}; a3/n measured {mi[3]/n:g}, formula {a3_formula(n)/n:g};"
          f" exterior concurrency points by #lines {dict(sorted(me.items()))}")
