"""Classify MDS(3) defect triples: common core of size e-2 and residual pairs in one involution (dependent quadratics)."""
import sys, itertools, random
from collections import Counter
sys.argv += []
exec(open('hmds3.py').read().split("def main")[0])
N, D, e, p = map(int, sys.argv[1:5])
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
w = pow(g, (p - 1) // N, p); dom = [pow(w, i, p) for i in range(N)]
rng = random.Random(4); randoms = [rng.sample(range(1, p), N) for _ in range(3)]
Hs = cols(dom, D, p); Hr = [cols(d, D, p) for d in randoms]
subs = list(itertools.combinations(range(N), e))
def det3(r):
    (a,b,c),(d,e_,f),(g_,h,i) = r
    return (a*(e_*i-f*h) - b*(d*i-f*g_) + c*(d*h-e_*g_)) % p
res = Counter(); bad_examples = []
for A, B, C in itertools.combinations(range(len(subs)), 3):
    E1, E2, E3 = subs[A], subs[B], subs[C]
    ds = tri_dim(Hs, E1, E2, E3, p); dg = max(tri_dim(H, E1, E2, E3, p) for H in Hr)
    if ds <= dg: continue
    core = set(E1) & set(E2) & set(E3)
    if len(core) != e - 2:
        res[('core', len(core))] += 1; bad_examples.append((E1, E2, E3)); continue
    rows = []
    for E in (E1, E2, E3):
        a_, b_ = [dom[x] for x in E if x not in core]
        rows.append([1, (-(a_ + b_)) % p, a_ * b_ % p])
    res[('core e-2', 'involution' if det3(rows) == 0 else 'NOT involution')] += 1
print(f"N={N} D={D} e={e}: defect classification {dict(res)}", bad_examples[:3])
