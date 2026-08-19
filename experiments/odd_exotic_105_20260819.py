"""Settle the odd 3-prime case: do EXOTIC crystals exist at r = 105 = 3*5*7?
Exotic := T in K(mu_r) that does NOT partition into disjoint rotated mu_l cosets ("lines").
Method: build candidates via the proved slice structure (354-A/B) with a-direction of size 3,
verify membership in K by EXACT cyclotomic reduction (independent of the theory), then test
decomposability by exact cover.  Note: a nonempty LINE-FREE member is automatically exotic."""
import sys, random
from itertools import product
sys.setrecursionlimit(100000)
exec(open('experiments/info_crystal_census_20260819.py').read().split("print(f\"{'n':>4}")[0])

R, P, Q, S = 105, 3, 5, 7
idx = {}                                   # (a,b,c) -> j in Z/105  (CRT)
for j in range(R): idx[(j % P, j % Q, j % S)] = j

# lines: cosets of the order-l subgroup, l | 105
LINES = []
for l in (P, Q, S):
    step = R // l
    for j0 in range(step):
        m = 0
        for i in range(l): m |= 1 << ((j0 + i*step) % R)
        LINES.append(m)
LINES = sorted(set(LINES))

def decomposable(mask, memo):
    if mask == 0: return True
    if mask in memo: return memo[mask]
    lb = mask & -mask
    for L in LINES:
        if (L & lb) and (L & mask) == L:
            if decomposable(mask ^ L, memo): memo[mask] = True; return True
    memo[mask] = False
    return False

def line_free(mask):
    return all((L & mask) != L for L in LINES)

# exact membership test in K, independent of the structure theory
PHI = cyclotomic(R); DEG = len(PHI) - 1; POW = powers_mod(R, PHI)
def in_K(mask):
    v = [0]*DEG
    for j in range(R):
        if (mask >> j) & 1:
            pj = POW[j]
            for t in range(DEG): v[t] += pj[t]
    return not any(v)

# additive {-1,0,1} matrices on Q x S, by the corrected 354-B classification
def additive_signed(q, s):
    out = set()
    for f in product((-1,0,1), repeat=q): out.add(tuple(tuple(f[b] for _ in range(s)) for b in range(q)))
    for g in product((-1,0,1), repeat=s): out.add(tuple(tuple(g[c] for c in range(s)) for _ in range(q)))
    for Sm in range(1, (1<<q)-1):
        for Tm in range(1, (1<<s)-1):
            out.add(tuple(tuple(-1 + ((Sm>>b)&1) + ((Tm>>c)&1) for c in range(s)) for b in range(q)))
    return sorted(out)

ADD = additive_signed(Q, S)
TYPE3 = [N for N in ADD if len({N[b][c] for b in range(Q) for c in range(S)}) == 3]
print(f"additive signed {Q}x{S}: {len(ADD)} total, {len(TYPE3)} taking all three values")

random.seed(20260819)
found = []
memo = {}
tried = 0
for trial in range(400000):
    N1 = random.choice(ADD); N2 = random.choice(ADD)
    # A must satisfy A, A+N1, A+N2 all in {0,1}; take the sparsest feasible A
    A = [[0]*S for _ in range(Q)]; ok = True
    for b in range(Q):
        for c in range(S):
            allowed = [x for x in (0,1) if 0 <= x+N1[b][c] <= 1 and 0 <= x+N2[b][c] <= 1]
            if not allowed: ok = False; break
            A[b][c] = allowed[0]
        if not ok: break
    if not ok: continue
    tried += 1
    mask = 0
    for b in range(Q):
        for c in range(S):
            for a, Nm in ((0, None), (1, N1), (2, N2)):
                val = A[b][c] + (0 if Nm is None else Nm[b][c])
                if val: mask |= 1 << idx[(a, b, c)]
    if mask == 0: continue
    if line_free(mask):
        assert in_K(mask), "NOT in K -- theory error!"
        found.append(mask)
        if len(found) >= 3: break

print(f"feasible (N1,N2) samples: {tried};  line-free (hence EXOTIC) found: {len(found)}")
for mask in found[:3]:
    sup = sorted(j for j in range(R) if (mask >> j) & 1)
    memo = {}
    print(f"  size {len(sup):>3}  in K: {in_K(mask)}  line-free: {line_free(mask)}  "
          f"decomposable: {decomposable(mask, memo)}")
    print(f"    support {sup}")

if found:
    best = min(found, key=lambda m: bin(m).count('1'))
    sup = sorted(j for j in range(R) if (best >> j) & 1)
    print()
    print(f"SMALLEST FOUND: size {len(sup)}, support {sup}")
    print(f"  CRT coords (a,b,c): {[(j%P, j%Q, j%S) for j in sup]}")

# ---- extract MINIMAL exotics: since the witnesses are line-free they contain no coset,
#      so EVERY minimal vanishing subset of them is a non-coset minimal exotic. ----
print()
print("MINIMAL EXOTICS at r = 105 (smallest vanishing subsets of the line-free witnesses)")
from collections import defaultdict
def min_vanishing_subsets(sup):
    """all nonempty vanishing subsets of sup, by meet-in-the-middle, exact"""
    h = len(sup)//2; L, Rr = sup[:h], sup[h:]
    left = defaultdict(list)
    for m in range(1 << len(L)):
        v = [0]*DEG; mm, i = m, 0
        while mm:
            if mm & 1:
                pj = POW[L[i]]
                for t in range(DEG): v[t] += pj[t]
            mm >>= 1; i += 1
        left[tuple(v)].append(m)
    out = []
    for m in range(1 << len(Rr)):
        v = [0]*DEG; mm, i = m, 0
        while mm:
            if mm & 1:
                pj = POW[Rr[i]]
                for t in range(DEG): v[t] -= pj[t]
            mm >>= 1; i += 1
        for lm in left.get(tuple(v), []):
            sel = [L[i] for i in range(len(L)) if (lm >> i) & 1] + \
                  [Rr[i] for i in range(len(Rr)) if (m >> i) & 1]
            if sel: out.append(sel)
    return out

best_global = None
for w, mask in enumerate(found):
    sup = sorted(j for j in range(R) if (mask >> j) & 1)
    subs = min_vanishing_subsets(sup)
    sm = min(subs, key=len)
    if best_global is None or len(sm) < len(best_global): best_global = sm
    print(f"  witness {w+1} (size {len(sup)}): {len(subs)} vanishing subsets, smallest has size {len(sm)}")

sel = best_global
m2 = 0
for j in sel: m2 |= 1 << j
memo = {}
print()
print(f"MINIMAL EXOTIC FOUND: size {len(sel)}")
print(f"  support (Z/105): {sel}")
print(f"  CRT (a,b,c) in Z/3 x Z/5 x Z/7: {[(j%P, j%Q, j%S) for j in sel]}")
print(f"  in K (exact cyclotomic check): {in_K(m2)}")
print(f"  line-free: {line_free(m2)}   decomposable: {decomposable(m2, memo)}")
print(f"  minimal (no proper nonempty vanishing subset): "
      f"{len([s for s in min_vanishing_subsets(sel) if len(s) < len(sel)]) == 0}")
