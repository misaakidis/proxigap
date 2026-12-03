# Do the sporadic involution classes at every level lie on finitely many exponent-linear families (torsion cosets of the
# configuration space), all visible at the horizon?  Family test: a class is a point of a family F if after some
# group element it equals F(params, L).  We fit candidate families from data: for each class, normalize so the first
# pair is (0, e); record the remaining exponents as fractions of L (exact rationals) and look for linear relations.
import sys, itertools, pickle
from fractions import Fraction
exec(open('foldtrace.py').read().split("res={}")[0])
data={}
for L in (8,16,32,64):
    data[L]=classes(L)
pickle.dump(data,open('invclasses.pkl','wb'))
fam=lambda d,L: frozenset([frozenset((0,1)),frozenset(((2*d-1)%L,(2*d)%L)),frozenset((d%L,(d+L//2)%L))])
for L in (8,16,32,64):
    members={canon(fam(d,L),L) for d in range(L) if len({x for p in fam(d,L) for x in p})==6}
    C=data[L]; hit=C&members
    print(f"L={L}: classes {len(C)}, on family F(d) = {{0,1}},{{2d-1,2d}},{{d,d+L/2}}: {len(hit)}, family members that are sporadic: {len(members&C)}/{len(members)}")
