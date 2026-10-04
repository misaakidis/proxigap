# Exact: v(G''_7) against the star-sum law P + 32 - 2 S_max when the maximal star point is unique and some point sits at rung 4 from it.
import sys
sys.path.insert(0, "/home/marios/source/proxigap/notes/o026_scripts/refl4_20261002")
sys.argv = ['x', sys.argv[1] if len(sys.argv) > 1 else '32']
from lucas_ladder import *
import random
def v2(x): return (x & -x).bit_length() - 1
rng = random.Random(11); ks_all = [k for k in range(1, 2*n, 4)]
hit = miss = 0; shown = 0
for trial in range(400):
    kk = rng.sample(ks_all, 7)
    if len({k % n for k in kk}) < 7: continue
    d = [[0 if i == l else 2**v2(kk[i]-kk[l]) for l in range(7)] for i in range(7)]
    S = [sum(r) for r in d]; P = sum(S)//2
    Smax = max(S); arg = [i for i in range(7) if S[i] == Smax]
    unique = len(arg) == 1
    rung4 = unique and any(d[arg[0]][l] == 4 for l in range(7) if l != arg[0])
    pred = P + 32 - 2*Smax
    v = val(G(kk)) - n
    if unique and rung4:
        if v == pred: hit += 1
        else:
            miss += 1
            if shown < 6: shown += 1; print("MISS", kk, "S=", S, "P=", P, "pred", pred, "v", v)
    elif shown < 10 and trial % 7 == 0:
        shown += 1; print("no-hyp", kk, "S=", S, "P=", P, "unique", unique, "rung4", rung4, "pred", pred, "v", v)
print("n=", n, "hypotheses hold: hits", hit, "misses", miss)
