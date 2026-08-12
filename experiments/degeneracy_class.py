"""Is the ground-state degeneracy accidental or symmetry-protected, and does the
accident spectrum repel?

(1) SQUARENESS AS THE PARITY LABEL.  Every dilation v(x) -> v(x^2) has
    N_{2m} = N_m^2, a perfect square; and multiplying by x (the all-odd-support
    case) changes N by Norm(zeta) = +1.  So ANY orbit containing a lift from the
    rung below has perfect-square |N|.  Non-square |N| therefore PROVES a state
    is new at this rung -- an exact, cheap, parity-like quantum number.

(2) LEVEL STATISTICS.  The r-statistic of consecutive spacings,
    r_n = min(s_n,s_{n+1})/max(s_n,s_{n+1}), needs no unfolding.
    <r> = 0.386 Poisson (no repulsion / integrable)
        = 0.536 GOE,  0.603 GUE (repulsion / chaotic)
    Does the accident energy spectrum repel, as a physical level spectrum would?
"""
import math
from collections import defaultdict

def negmul(a, b, n):
    out = [0]*n
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if not bj: continue
            k = i + j
            if k < n: out[k] += ai*bj
            else:     out[k-n] -= ai*bj
    return out

def tnorm(v):
    cur = list(v); mm = len(cur)
    while mm > 1:
        neg = [(-1)**i*c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2*i] for i in range(mm//2)]; mm //= 2
    return cur[0]

def issquare(n):
    n = abs(n)
    r = math.isqrt(n)
    return r*r == n

def v2(n):
    if n == 0: return -1
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def rstat(levels):
    """mean r over consecutive spacings of a sorted level list"""
    lv = sorted(set(levels))
    s = [lv[i+1]-lv[i] for i in range(len(lv)-1)]
    s = [x for x in s if x > 0]
    rs = [min(s[i], s[i+1])/max(s[i], s[i+1]) for i in range(len(s)-1)]
    return (sum(rs)/len(rs) if rs else float('nan')), len(rs)

M, WMAX = 16, 6
U = 2*M
print("="*74)
print(f"ACCIDENTAL vs PROTECTED DEGENERACY   u={U}, m={M}, weight<={WMAX}")
print("="*74)

# ---- the two ground states, and the squareness proof ----
print("\n1. THE GROUND-STATE PAIR")
Ndil = (2*577)**2          # dilated 577 state
Hnew = 665857
Nnew = 2*Hnew              # the partner
for lab, N in (("dilated 577-state", Ndil), ("partner state   ", Nnew)):
    print(f"   {lab}  N = {N:>10}   perfect square? {str(issquare(N)):>5}   "
          f"v2 = {v2(N)}")
print(f"   difference in norm: {Ndil - Nnew}   (= the doubling recursion)")
print(f"\n   N is a G-INVARIANT (shift, sign and Galois all preserve it).")
print(f"   The two states have DIFFERENT N, so NO symmetry can relate them.")
print(f"   -> the degeneracy is ACCIDENTAL, not symmetry-protected.")
print(f"\n   {Nnew} is not a perfect square, and every lift from rung {U//2}")
print(f"   has square norm, so the partner is PROVABLY new at this rung")
print(f"   (stronger than the earlier all-even-support computation).")

dE = (2.0/M)*math.log(Ndil/Nnew)
print(f"\n   splitting  dE = (2/m) log(N_dil/N_new) = {dE:.3e} nats")
print(f"   predicted general form  dE ~ (2/m)*(2/N)  = {(2.0/M)*2/Nnew:.3e}")

# ---- census: inherited vs new, by squareness ----
print("\n2. INHERITED vs NEW, BY SQUARENESS OF |N|")
sq_E, ns_E = [], []
prime_Emin = {}
nvec = 0
v = [0]*M; v[0] = 1
def rec(pos, w):
    global nvec
    N = tnorm(v)
    if N != 0:
        nvec += 1
        E = (M*math.log(w) - 2*math.log(abs(N)))/M
        if E > 1e-12:                    # drop the trivial flat states
            (sq_E if issquare(N) else ns_E).append(E)
    if pos == M or w == WMAX: return
    for nxt in range(pos, M):
        for s in (1, -1):
            v[nxt] = s
            rec(nxt+1, w+1)
        v[nxt] = 0
rec(1, 1)
print(f"   vectors: {nvec}")
print(f"   |N| a perfect square (can be inherited): {len(sq_E):>7} "
      f"({100*len(sq_E)/nvec:.2f}%)")
print(f"   |N| not a square (PROVABLY new at u={U}): {len(ns_E):>7} "
      f"({100*len(ns_E)/nvec:.2f}%)")
if sq_E and ns_E:
    print(f"   min E among square-norm  : {min(sq_E):.6f}")
    print(f"   min E among nonsquare-norm: {min(ns_E):.6f}")
    print(f"   -> the ground state is {'INHERITED' if min(sq_E) < min(ns_E) else 'NEW'}"
          f", the intruder sits {abs(min(ns_E)-min(sq_E)):.3e} nats above")

# ---- level statistics ----
print("\n3. LEVEL STATISTICS OF THE ACCIDENT SPECTRUM")
print("   reference: <r> = 0.386 Poisson (integrable, no repulsion)")
print("              <r> = 0.536 GOE, 0.603 GUE (chaotic, repulsion)")
for label, levels in (("all vectors, distinct E", sq_E + ns_E),
                      ("square-norm sector     ", sq_E),
                      ("nonsquare-norm sector  ", ns_E)):
    r, n = rstat(levels)
    verdict = ("POISSON-like" if r < 0.45 else
               "GOE-like" if r < 0.57 else "GUE-like")
    print(f"   {label}:  <r> = {r:.4f}  over {n} spacings   -> {verdict}")
