#!/usr/bin/env python3
"""R694: verification of the R691-R693 reformulation arc.

CONFIRMED
  (1) R693, the elementary form. With T subset Z/2h pair-free (no two elements h
      apart) and M_u = #{triples of T summing to u mod 2h}:
          e_3(U) = sum_{s<h} (M_s - M_{s+h}) zeta^s
      hence e_3(U) = 0 mod 2^k  <=>  M_s = M_{s+h} mod 2^k for all s.
      Exhaustive over all 3^8 pair-free configurations at h = 8; 4000 random at
      h = 16.  Zero discrepancies, for the identity and for k = 1, 2.
  (2) R692 partial: E3~ := e3 mod 2 at conductor 2h splits as A + y^h B with
      A = B (the phase), so E3~ = w^h A.
  (3) R691, at the class level: for classes C = unions of fibres of the fold at
      scale g <= v(1+e2), grouped by <3>-orbits,
          N_C = 0 (mod 4)   and   lambda_C(F) = W_C (mod 2),
      W_C the count of q = 1 (carry-out) triples.  Zero exceptions, h = 8, 16.

REFUTED
  (4) R689's criterion is INCOMPLETE.  At the valid scale g <= beta the class
      certificate fails to fire on 6 of 40 members at h = 16 (all with alpha = 8,
      beta in {2,4}); at the finer scale where it does fire the operator has not
      degenerated, so the certificate is not valid there.  R689's own fence said
      "completeness of the criterion is not proved"; it is now REFUTED.  (R670's
      measured completeness was for the RANK test on the folded columns, a
      strictly stronger instrument than orbit-sums -- the two were conflated.)
  (5) R692 sections 3-4: "F = E3~ / w^h" is FALSE -- it fails on every census
      member at h = 8 and h = 16 (4/4 and 40/40).  Cause: A = M_s mod 2 is a
      FIRST-digit object while F_s = (M_s - M_{s+h})/2 mod 2 is a SECOND-digit
      one; equating them needs N_s = 0 mod 4 POINTWISE, which is false (the
      cell argument of R691 gives it only for CLASSES, where cell counts are
      even).  Consequently the slogan "mod 4 at level kappa = mod 2 at level
      kappa+1" is wrong: doubling the conductor only unwraps the sums, it does
      not expose a second digit.  R691 and R693 are unaffected.
"""
from itertools import combinations, product
import random

def M_counts(T, h):
    H2 = 2*h
    M = [0]*H2
    for a,b,c in combinations(T,3): M[(a+b+c) % H2] += 1
    return M

def e3_signed_direct(T, h):
    """e3 in Z[zeta_2h] coordinates {zeta^s}_{s<h}, computed sign-and-wrap by hand."""
    c = [0]*h
    for a,b,cc in combinations(T,3):
        sgn = 1; pos = []
        for t in (a,b,cc):
            if t >= h: sgn = -sgn; pos.append(t-h)
            else: pos.append(t)
        q, r = divmod(sum(pos), h)
        c[r] += sgn if q % 2 == 0 else -sgn
    return c

# ---------- (1) R693 ----------
def check693(h, configs):
    bad = dict(coeff=0, k1=0, k2=0); n = 0
    for T in configs:
        if len(T) < 3: continue
        n += 1
        M = M_counts(T,h)
        cA = [M[s] - M[s+h] for s in range(h)]
        assert cA == e3_signed_direct(T,h), ("coeff", T)
        if all(x % 2 == 0 for x in cA) != all((M[s]-M[s+h]) % 2 == 0 for s in range(h)): bad['k1'] += 1
        if all(x % 4 == 0 for x in cA) != all((M[s]-M[s+h]) % 4 == 0 for s in range(h)): bad['k2'] += 1
    assert bad == dict(coeff=0,k1=0,k2=0), bad
    return n

h = 8
cfgs = [[s + h*c for s,c in enumerate(ch) if c is not None] for ch in product([None,0,1], repeat=h)]
n8 = check693(8, cfgs)
random.seed(5)
cfgs16 = [[s + 16*random.choice([0,1]) for s in range(16) if random.random() < 0.6] for _ in range(4000)]
n16 = check693(16, cfgs16)
print(f"(1) R693 identity + mod-2/mod-4 equivalences: exact on {n8} (exhaustive, h=8) and {n16} (random, h=16)")

# ---------- census, then (2)(3)(4) ----------
def census(h):
    out=[]
    for mask in range(1<<h):
        S=[t for t in range(h) if (mask>>t)&1]
        if len(S) < 3: continue
        e3=[0]*h
        for a,b,c in combinations(S,3): e3[(a+b+c)%h] ^= 1
        if not any(e3): out.append(S)
    return out
def val_of_bits(vec, h):
    m = 0
    for i,v in enumerate(vec):
        if v & 1: m |= 1 << i
    if m == 0: return h
    a = [(m>>s)&1 for s in range(h)]
    for i in range(h.bit_length()-1):
        for s in range(h):
            if not (s>>i)&1: a[s] ^= a[s | (1<<i)]
    for k in range(h):
        if a[k]: return k
    return h
def orbits3(g):
    seen=set(); out=[]
    for t in range(g):
        if t in seen: continue
        o=[]; x=t
        while x not in o: o.append(x); x=(3*x)%g
        seen |= set(o); out.append(sorted(o))
    return out

for h in (8,16):
    cen = census(h); H2 = 2*h
    fail_FB = 0; bad_N = 0; bad_lam = 0; no_odd = 0
    for S in cen:
        M = M_counts(S,h)
        E = [M[s]-M[s+h] for s in range(h)]
        assert all(x % 2 == 0 for x in E)
        F = [(x//2) % 2 for x in E]
        A = [M[s] % 2 for s in range(h)]; B = [M[s+h] % 2 for s in range(h)]
        assert A == B                                    # (2) phase => halves equal
        if F != B: fail_FB += 1                          # (4) refutation
        e2 = [0]*h
        for a,b in combinations(S,2): e2[(a+b)%h] ^= 1
        beta = val_of_bits([e2[i] ^ (1 if i==0 else 0) for i in range(h)], h)
        g = 2
        while g*2 <= beta and g*2 <= h: g *= 2
        odd_here = False
        for O in orbits3(g):
            cls = [s for s in range(h) if (s % g) in O]
            N_C = sum(M[s]+M[s+h] for s in cls)
            W_C = sum(M[s+h] for s in cls)
            lam = sum(F[s] for s in cls) % 2
            if N_C % 4: bad_N += 1
            if lam != W_C % 2: bad_lam += 1
            if lam: odd_here = True
        if not odd_here: no_odd += 1
    assert bad_N == 0 and bad_lam == 0
    print(f"(2)(3) h={h}: {len(cen)} members -- A = B always; class N_C = 0 mod 4 and "
          f"lambda_C(F) = W_C mod 2 with zero exceptions")
    print(f"(4) h={h}: members with NO odd class at the valid scale: {no_odd}/{len(cen)} (criterion incomplete)")
    print(f"(5) h={h}: 'F = E3~/w^h' FAILS on {fail_FB}/{len(cen)} members (refuted)")
print("ALL ASSERTS PASSED")
