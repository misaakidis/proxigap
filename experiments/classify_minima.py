#!/usr/bin/env python3
r"""THE GENERAL-n CLASSIFICATION OF ACHIEVABLE v_2 MINIMA -- closed form, verified.

Object: S subset F_2^m (support of the fold vector), V(S) := min{ k : #{beta in S : beta
contains k bitwise} is odd }, minimum over the INTEGER value of k.  Theorem V says
v_2(d_1(A)) = V(supp(eps)).  Question: which (s, v) = (|S|, V(S)) are achievable?

CLOSED FORM (Theorem W, derived in the note, tested here):
  A_m(s, v):
    v = 0:  achievable iff s odd (0 <= s <= 2^m).
    v >= 1: necessary s even.  Let a = length of the maximal run of set bits of v anchored
    at the top (bits m-1, m-2, ..., m-a all set; a = 0 if bit m-1 clear), and
    v' = v minus those bits (its top bit is then < m-a-1: strictly unanchored).  Then
      achievable  iff  2^a | s,  and with sigma := s / 2^a  (<= 2^{m-a}):
        v' = 0:  sigma odd;
        v' > 0:  sigma even  and  2^{popcount(v')} <= sigma <= 2^{m-a} - 2^{popcount(v')}.
  COROLLARIES:  min |S| for V = v is exactly 2^{popcount(v)};  anchored top-runs force the
  congruence s ≡ 2^a (mod 2^{a+1}) when v' = 0.

VERIFICATION:
  (W0) m = 4: ALL 2^16 supports, direct V vs closed form -- every (s, v) pair.
  (W1) m = 5: all supports of size <= 4, plus 30000 random supports.
  (W2) the AG identity: V(supp(eps)) = ord_{x=1}(P_A mod 2) -- the intersection
       multiplicity of the subset polynomial with the char-2 fat point -- for all subsets
       j = 3..8 at n = 16 and 2000 random subsets at n = 32.
"""
import itertools
import random
from collections import defaultdict


def V_direct(S, m):
    for k in range(1 << m):
        if sum(1 for b in S if b & k == k) % 2:
            return k
    return None                      # S empty mod 2


def achievable(m, s, v):
    if s < 0 or s > (1 << m):
        return False
    if v == 0:
        return s % 2 == 1
    if s % 2:
        return False
    a = 0
    while a < m and (v >> (m - 1 - a)) & 1:
        a += 1
    vp = v & ((1 << (m - a)) - 1) if a < m else 0
    # remove the anchored top bits explicitly
    top = sum(1 << (m - 1 - i) for i in range(a))
    vp = v - top
    if s % (1 << a):
        return False
    sigma = s >> a
    mp = m - a
    if sigma > (1 << mp):
        return False
    if vp == 0:
        return sigma % 2 == 1
    r = bin(vp).count("1")
    return sigma % 2 == 0 and (1 << r) <= sigma <= (1 << mp) - (1 << r)


def main():
    print("=" * 96)
    print("(W0) m = 4: ALL 2^16 SUPPORTS -- direct V vs closed form")
    print("=" * 96)
    m = 4
    menus = defaultdict(set)
    for mask in range(1, 1 << (1 << m)):
        S = [b for b in range(1 << m) if mask >> b & 1]
        v = V_direct(S, m)
        menus[len(S)].add(v)
    fails = []
    for s in range(0, (1 << m) + 1):
        for v in range(0, 1 << m):
            pred = achievable(m, s, v)
            act = v in menus.get(s, set())
            if pred != act:
                fails.append((s, v, pred, act))
    print(f"  (s, v) grid checked: {((1 << m) + 1) * (1 << m)} cells;"
          f" mismatches: {len(fails)}")
    for f in fails[:10]:
        print(f"    MISMATCH s={f[0]} v={f[1]} closed-form={f[2]} direct={f[3]}")
    print("\n  menus (m = 4):")
    for s in sorted(menus):
        print(f"    |S| = {s:>2}:  V in {sorted(menus[s])}")

    print("\n" + "=" * 96)
    print("(W1) m = 5: all |S| <= 4 exhaustive + 30000 random supports")
    print("=" * 96)
    m = 5
    fails = 0
    tested = 0
    seen = defaultdict(set)
    for s in range(1, 5):
        for S in itertools.combinations(range(1 << m), s):
            v = V_direct(list(S), m)
            seen[s].add(v)
            tested += 1
            if not achievable(m, s, v):
                fails += 1
    rng = random.Random(20260813)
    for _ in range(30000):
        s = rng.randrange(1, (1 << m) + 1)
        S = rng.sample(range(1 << m), s)
        v = V_direct(S, m)
        tested += 1
        if not achievable(m, s, v):
            fails += 1
    # converse spot check: every closed-form-achievable (s, v) for s <= 4 was seen
    conv_fails = 0
    for s in range(1, 5):
        for v in range(1 << m):
            if achievable(m, s, v) and v not in seen[s]:
                conv_fails += 1
    print(f"  forward tested {tested}, violations of closed form: {fails}")
    print(f"  converse (s <= 4): closed-form-achievable pairs missed by enumeration:"
          f" {conv_fails}")
    print(f"  min-support corollary check: mu(v) = 2^popcount(v):")
    for v in (1, 3, 5, 7, 6, 12, 15, 21, 31):
        mus = [s for s in range(1, 33) if achievable(m, s, v)]
        pred = 1 << bin(v).count("1")
        print(f"    v={v:>2} (pc={bin(v).count('1')}): min achievable s = "
              f"{min(mus) if mus else None}  vs 2^pc = {pred}   "
              f"{'OK' if mus and min(mus) == pred else 'CHECK'}")

    print("\n" + "=" * 96)
    print("(W2) THE AG IDENTITY:  V(supp(eps)) = ord_(x=1)(P_A mod 2)")
    print("=" * 96)

    def ord_at_1_mod2(A, n):
        """min k with sum_{a in A} C(a, k) odd  =  ord_{x=1} of P_A over F_2 (Hasse derivs,
        C(a,k) odd iff k subset a, by Lucas)."""
        for k in range(n):
            if sum(1 for a in A if a & k == k) % 2:
                return k
        return None

    def fold_law(A, n):
        half = n // 2
        eps = [0] * half
        for a in A:
            if a < half:
                eps[a] += 1
            else:
                eps[a - half] -= 1
        supp = [b for b, e in enumerate(eps) if e % 2]
        if not supp:
            return None                       # crystal (d = 0)
        for k in range(half):
            if sum(1 for b in supp if b & k == k) % 2:
                return k
        return None

    n = 16
    fails = tested = 0
    for j in range(3, 9):
        for A in itertools.combinations(range(n), j):
            fl = fold_law(A, n)
            if fl is None:
                continue
            tested += 1
            if fl != ord_at_1_mod2(A, n):
                fails += 1
    print(f"  n = 16, all subsets j = 3..8:  tested {tested}, mismatches {fails}")
    n = 32
    f32 = t32 = 0
    rng = random.Random(7)
    for _ in range(2000):
        j = rng.randrange(3, 20)
        A = rng.sample(range(n), j)
        fl = fold_law(A, n)
        if fl is None:
            continue
        t32 += 1
        if fl != ord_at_1_mod2(A, n):
            f32 += 1
    print(f"  n = 32, 2000 random subsets:  tested {t32}, mismatches {f32}")
    print("\n  ==> Theorem V in one sentence:  v_2 of the universal discriminant is the")
    print("      INTERSECTION MULTIPLICITY of the subset divisor {P_A = 0} with the fat")
    print("      point that the whole domain mu_n becomes in characteristic 2.")


if __name__ == "__main__":
    main()
