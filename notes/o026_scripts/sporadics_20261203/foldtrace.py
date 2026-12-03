# Sporadic involutions (Mobius, not reflection / half-turn) with >= 3 pairs inside mu_L: classes up to rotation and power
# maps, split into inherited (all labels in one coset of mu_{L/2}), descending (commutes with x -> -x: factors through the
# fold x -> x^2), and new.  For new classes at level L, test whether the folded pairs {x^2, y^2} are swapped by one Mobius
# involution at level L/2 (a fold image), or are themselves concurrent chords.
import numpy as np, itertools, sys
def classes(L):
    Z=np.exp(2j*np.pi*np.arange(L)/L); out=set()
    for j1 in range(1,L):
        for k2 in range(1,L):
            if k2==j1: continue
            b,c=Z[j1],Z[k2]; a=1.0+0j
            for t in range(k2+1,L):
                if t in (j1,0): continue
                d=Z[t]; den=a+b-c-d
                if abs(den)<1e-12: continue
                p=(a*b-c*d)/den; q=a*b-p*(a+b)
                im=(p*Z+q)/(Z-p+1e-300); ang=np.angle(im)*L/(2*np.pi)
                hit=(np.abs(np.abs(im)-1)<1e-9)&(np.abs(ang-np.round(ang))<1e-7)&(np.abs(im-Z)>1e-9)
                pairs=frozenset(frozenset((i,int(round(ang[i]))%L)) for i in np.nonzero(hit)[0])
                if len(pairs)<3: continue
                sums={sum(pp)%L for pp in pairs}
                if len(sums)==1 or all(abs(x-y)%L==L//2 for x,y in map(tuple,pairs)): continue
                out.add(canon(pairs,L))
    return out
def canon(pairs,L):
    best=None
    for u in range(1,L,2):
        for b in range(L):
            key=tuple(sorted(tuple(sorted(((u*x+b)%L) for x in pp)) for pp in pairs))
            if best is None or key<best: best=key
    return best
def descends(pairs,L):
    S=set(frozenset(p) for p in pairs); return set(frozenset((x+L//2)%L for x in p) for p in S)==S
res={}
for L in (8,16,32,64):
    C=classes(L); res[L]=C
    inh=[c for c in C if len({x%2 for p in c for x in p})==1]
    des=[c for c in C if c not in inh and descends(c,L)]
    new=[c for c in C if c not in inh and c not in des]
    print(f"L={L}: sporadic involution classes {len(C)}; inherited {len(inh)}, descending {len(des)}, new {len(new)}; new examples {new[:3]}")
