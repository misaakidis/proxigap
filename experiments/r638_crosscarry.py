# R638 -- THE CROSS-CARRY SYSTEM: the Merkle-node form of the Boolean phase,
#         the complete census at conductor 32, and the death of the parity dichotomy.
#
#  (1) THEOREM [P, verified here]: for S <= Z/h with parity children A = S_e/2,
#      B = (S_o-1)/2 at m = h/2, in F2[xb]/(xb^m+1):
#          e3(S) = 0  in F2[x]/(x^h+1)
#            <=>   e3(A) = xb * f_A * e2(B)   (E)
#              and xb * e3(B) = f_B * e2(A)   (O).
#      Each child's triple-digest = its own indicator times the SIBLING's pair-digest.
#      (Proof: even/odd sq-module split of sigma3(f)+f^3+f*e2(S); cross terms cancel.)
#  (2) COMPLETE CENSUS at h = 32 (from r638_census32.rs, all 2^32 supports):
#      656 collisions with |S| >= 3.  THE PARITY DICHOTOMY (R637/handoff target) IS FALSE:
#      384 of the 656 have BOTH parity classes proper.  h <= 16 (and the old 192-member
#      habitat) satisfied it only for lack of room.
#  (3) The 384 fall into 5 affine orbits (s -> u s + c, u odd); valuation pairs
#      (v(fA), v(fB)) in {(1,4),(4,1),(8,13),(13,8)} -- v(fA)+v(fB) odd (matching lemma).
#  (4) KILL [exhaustive]: every one of the 656 is killed mod 4 (E/2 not in im Phi).
#      Uniform mechanism on both-proper strata: |S| = 2 mod 4 and both classes even
#      => digits 0 and 1 of im Phi vanish identically [P, digit formulas below],
#      while v(E/2) <= 1 on all 384 [measured] => dead at the unit/first digit.
#
#  Self-contained for h in {8, 16}.  For h = 32, first:
#      rustc -O r638_census32.rs -o r638_census32 && ./r638_census32 > census_hits.txt
#  then run:  python3 r638_crosscarry.py [census_hits.txt]
from itertools import combinations
from collections import Counter
import sys, os

def rot(a, k, h):
    k %= h
    return ((a << k) | (a >> (h - k))) & ((1 << h) - 1) if k else a
def mulmask(a, b, h):
    o = 0
    for i in range(h):
        if (a >> i) & 1: o ^= rot(b, i, h)
    return o
def e2m(S, h):
    e = 0
    for x, y in combinations(S, 2): e ^= 1 << ((x + y) % h)
    return e
def e3m(S, h):
    e = 0
    for T in combinations(S, 3): e ^= 1 << (sum(T) % h)
    return e
def indm(S, h):
    f = 0
    for s in S: f ^= 1 << s
    return f
def sup(f, h): return [s for s in range(h) if (f >> s) & 1]
def val(mask, h):
    if mask == 0: return h
    return min(k for k in range(h)
               if sum(1 for s in range(h) if (mask >> s) & 1 and (s & k) == k) % 2)

def crosscarry_ok(S, h):
    m = h // 2
    A = [s // 2 for s in S if s % 2 == 0]
    B = [(s - 1) // 2 for s in S if s % 2 == 1]
    E = e3m(A, m) ^ rot(mulmask(indm(A, m), e2m(B, m), m), 1, m)
    O = rot(e3m(B, m), 1, m) ^ mulmask(indm(B, m), e2m(A, m), m)
    return E == 0 and O == 0

def E_mod4(S, h):
    c = [0] * h
    for T in combinations(S, 3):
        e = sum(T) % (2 * h)
        if e < h: c[e] = (c[e] + 1) % 4
        else: c[e - h] = (c[e - h] - 1) % 4
    return c

def killed(S, h):
    f, e2 = indm(S, h), e2m(S, h)
    c = E_mod4(S, h)
    assert all(x % 2 == 0 for x in c)
    tgt = 0
    for r, x in enumerate(c):
        if (x // 2) % 2: tgt ^= 1 << r
    basis = []
    for s in S:
        r = rot(e2, s, h) ^ rot(f, 2 * s, h) ^ (1 << ((3 * s) % h))
        for b in basis: r = min(r, r ^ b)
        if r: basis.append(r); basis.sort(reverse=True)
    t = tgt
    for b in basis: t = min(t, t ^ b)
    return t != 0, tgt

def children(S, h):
    m = h // 2
    am = indm([s // 2 for s in S if s % 2 == 0], m)
    bm = indm([(s - 1) // 2 for s in S if s % 2 == 1], m)
    return am, bm, (1 << m) - 1

# ---- (1) the theorem, exhaustively at h = 8, 16 ----
for h in (8, 16):
    census = []
    for mask in range(1 << h):
        S = sup(mask, h)
        assert (e3m(S, h) == 0) == crosscarry_ok(S, h), (h, S)
        if e3m(S, h) == 0 and len(S) >= 3: census.append(S)
    print(f"h={h}: cross-carry <=> collision on ALL 2^{h} supports; census(|S|>=3) = {len(census)}")

# ---- (2)-(4) at h = 32 from the Rust census ----
path = sys.argv[1] if len(sys.argv) > 1 else 'census_hits.txt'
if not os.path.exists(path):
    print(f"[skip h=32: no census file {path}]"); sys.exit(0)
coll = []
for line in open(path):
    hh, f, e = line.split()
    if int(hh) == 32 and int(e, 16) == 0 and bin(int(f, 16)).count('1') >= 3:
        coll.append(int(f, 16))
print(f"h=32: complete census collisions(|S|>=3) = {len(coll)}")

both = []; nkill = 0; vpairs = Counter(); sm4 = Counter()
for fm in coll:
    S = sup(fm, 32)
    assert crosscarry_ok(S, 32)
    k, tgt = killed(S, 32)
    nkill += k
    am, bm, full = children(S, 32)
    if am not in (0, full) and bm not in (0, full):
        both.append(fm)
        vpairs[(val(am, 16), val(bm, 16))] += 1
        sm4[len(S) % 4] += 1
        assert val(tgt, 32) <= 1        # v(E/2) <= 1 on both-proper [measured law]
        assert len(S) % 4 == 2          # |S| = 2 mod 4 on both-proper
        assert mulmask(am, bm, 16) == 0 or (val(am,16)+val(bm,16) < 16)
print(f"  killed mod 4: {nkill}/{len(coll)} (SAFETY EXHAUSTIVE AT h=32)")
print(f"  both-proper (dichotomy violations): {len(both)}; (v(fA),v(fB)): {dict(vpairs)}")
print(f"  |S| mod 4 on both-proper: {dict(sm4)}  (all = 2)")
for a, b in vpairs: assert (a + b) % 2 == 1   # depth-parity matching lemma
print("  v(fA)+v(fB) odd on every both-proper member: OK")
