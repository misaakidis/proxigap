#!/usr/bin/env python3
"""NS1005 section 1 -- the hook-content face: is v(e_j(T)) an exact function of the
hooks and contents of the partition lambda_T?

Nothing is banked to the notes or the ledgers. This is the probe, and its verdict is NEGATIVE.

RESULT (read this before re-walking the lane).
  (A) PASSES, 243 records, h = 8..128: s57's ground-state law h - 2^{v_2 j} falls out of pure
      2-adic difference-profile bookkeeping, with NO ring arithmetic.  A shorter proof of s57.
  (C)/(C') PASS, 120/120 each -- and this is what KILLS the lane:
          v_2(dim_GL lambda_S) = sum_u [v_2(r+c) - v_2(hook)]        (Weyl = hook-content at q->1)
          (HC)                 = prof(S) - prof([0,r))               IDENTICALLY.
      So the 2-adic hook-content sum IS the difference of 2-adic difference profiles: the
      hook-content formula is s78's profile formula and s79's imbalance in other coordinates,
      and carries no new information.
  (B) therefore collapses algebraically: substituting (C'), the residual is
          res - pred = v(e_j(T)) - v(e_j([0,r))),
      the excess over the INTERVAL of the same size, whose maxima are 5, 17, 49 at h = 8, 16, 32
      -- attained at v(e_j) = 8, 24, 64 = M(h), i.e. M(h) - h/2 + 1.  Back at s58 exactly.

  WHAT SURVIVES, and is not banked:
    - (A), a difference-profile proof of s57.
    - [M] THE INTERVAL IS THE SHALLOWEST SET at every size and every layer:
      v(e_j(T)) >= v(e_j([0,r))), zero negatives on ~18000 records at h = 8, 16, 32.
      Complementary to s68 (the antipodal coset is the DEEPEST pair).  This restates
      (Theta1) as "the excess over the interval is bounded", max known M(h) - h/2 + 1.

  FENCE: hook lengths and contents add nothing to s78/s79.  Do not re-derive this.

SETTING.  n = 2h, zeta = zeta_n, v normalised v(1 - zeta) = 1, v(2) = h.  For T subset of
Z/n with |T| = r, the campaign's own two facts (NS1003 s78, O026):

    e_j(T) * V(T) = +- det F_n[T, M],   M = {0,...,r} \\ {r-j}   (interval with one gap)
    det F_n[S, M] = a_delta(zeta^M) * s_{lambda_S}(zeta^M)       (Mitchell / TW470 Thm 3)

Reading the SAME minor two ways splits its valuation two ways, so

    (RES)   v(s_{lambda_T}(zeta^M)) = v(e_j(T)) + v(V(T)) - v(a_delta(zeta^M)),

and every term on the right is computable with NO determinant:
    v(V(T))          = sum_{t<t' in T}  2^{v_2(t'-t)}
    v(a_delta(zeta^M)) = sum_{m<m' in M} 2^{v_2(m'-m)}
    v(e_j(T))        by the pi-basis rule (= the escape-digit law, M.escape_digit_law).
That is the measurement.  The QUESTION is whether the residual is the hook-content value

    (HC)    P(lambda, m) = sum_{u in lambda} [ 2^{v_2(m + c(u))} - 2^{v_2(hook(u))} ],

which is what the q-hook-content formula
    s_lambda(1,q,...,q^{m-1}) = q^{n(lambda)} prod_u [m+c(u)]_q / [hook(u)]_q
gives at q = zeta, using v([k]_zeta) = 2^{v_2(k)} - 1 (the -1's cancel, equal counts).

(A) THE SETUP TEST -- non-circular, and it tests the whole frame at once.  For the ground
    state T = [0,h) the partition lambda_T is EMPTY, so s_lambda = 1 and (RES) forces

        v(e_j([0,h))) = v(a_delta(zeta^M)) - v(V([0,h)))   with no unknown left.

    If the frame is right this must reproduce s57's ground-state law h - 2^{v_2 j} exactly,
    from pure difference-profile bookkeeping and no ring arithmetic at all.

(B) THE MEASUREMENT.  Fold-injective T, every layer: the residual of (RES) against (HC).

(C) THE s79 SHADOW.  s79 proved v_2(dim_{GL} lambda_S) = pr(S) - pr([0,r)) = total imbalance,
    from the Weyl formula prod (m+c)/prod hook via Kummer.  (HC) is the same expression with
    v_2(k) replaced by 2^{v_2(k)}.  Tested here as an identity, to confirm the two are one
    formula at two specialisations -- or to kill that reading cheaply.

Runtime: seconds.  The prize is not proved.
"""

from itertools import combinations
from math import comb
import random


def v2(x):
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


# ---------------------------------------------------------------- ring Z[x]/(x^h+1)

def mul(a, b, h):
    r = [0] * (2 * h - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    r[i + j] += ai * bj
    out = r[:h]
    for i in range(h, 2 * h - 1):
        out[i - h] -= r[i]
    return out


def val(a, h):
    """pi-basis valuation: v = min_k (h*v_2(c_k) + k), no ties (escape-digit law)."""
    c = [0] * h
    for i, ai in enumerate(a):
        if ai:
            for k in range(i + 1):
                c[k] += ai * comb(i, k) * (-1 if k % 2 else 1)
    best = None
    for k, ck in enumerate(c):
        if ck:
            t = h * v2(ck) + k
            best = t if best is None else min(best, t)
    return best


def _mono(s, h):
    m = [0] * h
    ss = s % (2 * h)
    sgn = 1
    if ss >= h:
        ss -= h
        sgn = -1
    m[ss] = sgn
    return m


def esym(exps, h):
    e = [[0] * h for _ in range(len(exps) + 1)]
    e[0][0] = 1
    for s in exps:
        mono = _mono(s, h)
        for j in range(len(exps), 0, -1):
            t = mul(e[j - 1], mono, h)
            e[j] = [e[j][i] + t[i] for i in range(h)]
    return e


# ---------------------------------------------------------------- profiles & partitions

def prof(X, n):
    """v(prod_{x<x'}(zeta^{x'} - zeta^x)) = sum 2^{v_2(x'-x)}; the 2-adic difference profile."""
    X = sorted(X)
    s = 0
    for i in range(len(X)):
        for j in range(i + 1, len(X)):
            d = (X[j] - X[i]) % n
            if d == 0:
                return None
            s += 2 ** v2(d)
    return s


def lam(T):
    """lambda_T = (t_r - (r-1), ..., t_2 - 1, t_1), the partition of the row set."""
    T = sorted(T)
    r = len(T)
    return [T[r - 1 - i] - (r - 1 - i) for i in range(r)]


def cells(la):
    """(content, hook) for every cell of the partition la."""
    la = [x for x in la if x > 0]
    if not la:
        return []
    conj = [sum(1 for x in la if x > k) for k in range(la[0])]
    out = []
    for i, li in enumerate(la):          # i, k are 0-based
        for k in range(li):
            out.append((k - i, li - k + conj[k] - i - 1))
    return out


def hc(la, m, n):
    """(HC): sum_u [2^{v_2(m+c)} - 2^{v_2(hook)}]; None if a numerator factor vanishes."""
    tot = 0
    for c, hk in cells(la):
        a = m + c
        if a % n == 0:
            return None                   # [a]_zeta = 0, so s_lambda = 0
        tot += 2 ** v2(a) - 2 ** v2(hk)
    return tot


def hc_q1(la, m):
    """the q -> 1 shadow: sum_u [v_2(m+c) - v_2(hook)] = v_2(dim_GL lambda)."""
    return sum(v2(m + c) - v2(hk) for c, hk in cells(la))


# ---------------------------------------------------------------- the three parts

def part_A():
    print("(A) SETUP TEST -- the ground state, from difference profiles alone (no ring arithmetic)")
    ok = 0
    for h in (8, 16, 32, 64, 128):
        n = 2 * h
        T = list(range(h))
        vV = prof(T, n)
        assert lam(T) == [0] * h, lam(T)          # lambda_T is empty
        for j in range(1, h):
            M = [x for x in range(h + 1) if x != h - j]
            pred = prof(M, n) - vV
            want = h - 2 ** v2(j)
            assert pred == want, ("A", h, j, pred, want)
            ok += 1
        print("    h=%4d : all %3d layers reproduce s57's  h - 2^{v_2 j}  exactly" % (h, h - 1))
    print("    -> %d records, 0 failures. The minor/profile frame is correct." % ok)
    return ok


def part_B():
    print()
    print("(B) MEASUREMENT -- the residual v(s_{lambda_T}(zeta^M)) against (HC)")
    agree = disagree = 0
    examples = []
    dev = {}
    for h in (8, 16, 32):
        n = 2 * h
        random.seed(5)
        sets = []
        # the rigid family and its neighbours, plus random fold-injective sets
        for w in (1, 2):
            for W in combinations(range(h), w):
                sets.append([s for s in range(h) if s not in W])
        for _ in range(12):
            sec = [random.randrange(2) for _ in range(h)]
            sets.append([v + h * sec[v] for v in range(h)])
        for T in sets:
            r = len(T)
            vV = prof(T, n)
            E = esym(T, h)
            la = lam(T)
            for j in range(1, r):
                ve = val(E[j], h)
                if ve is None:
                    continue                       # (K1) would be false; never seen
                M = [x for x in range(r + 1) if x != r - j]
                res = ve + vV - prof(M, n)         # (RES)
                pred = hc(la, r, n)
                if pred is not None and res == pred:
                    agree += 1
                else:
                    disagree += 1
                    d = None if pred is None else res - pred
                    dev[d] = dev.get(d, 0) + 1
                    if len(examples) < 4:
                        examples.append((h, tuple(T[:6]), j, res, pred))
        print("    h=%2d done" % h)
    print("    agree %d, disagree %d" % (agree, disagree))
    if disagree:
        top = sorted(dev.items(), key=lambda kv: -kv[1])[:8]
        print("    deviation res - pred (top): %s" % top)
        for e in examples:
            print("      h=%d T=%s... j=%d  res=%s  hc=%s" % e)
    return agree, disagree


def part_C():
    print()
    print("(C) THE s79 SHADOW -- is v_2(dim_GL lambda_S) the q->1 form of (HC)?")
    ok = bad = 0
    for h in (8, 16, 32):
        n = 2 * h
        random.seed(7)
        for _ in range(40):
            r = random.randrange(3, min(h, 12) + 1)
            S = sorted(random.sample(range(h), r))
            la = lam(S)
            # v_2(dim_GL) by the Weyl formula, directly
            num = sum(v2(S[j] - S[i]) for i in range(r) for j in range(i + 1, r))
            den = sum(v2(j - i) for i in range(r) for j in range(i + 1, r))
            if hc_q1(la, r) == num - den:
                ok += 1
            else:
                bad += 1
    print("    v_2(dim_GL lambda_S) = sum_u [v_2(r+c) - v_2(hook)] : %d ok, %d mismatch" % (ok, bad))
    # and the 2-adic form against the difference profile
    print()
    print("(C') and the 2-adic form: is (HC) the same with v_2(k) -> 2^{v_2(k)}?")
    ok2 = bad2 = 0
    for h in (8, 16, 32):
        n = 2 * h
        random.seed(9)
        for _ in range(40):
            r = random.randrange(3, min(h, 12) + 1)
            S = sorted(random.sample(range(h), r))
            la = lam(S)
            num = prof(S, n)
            den = prof(list(range(r)), n)
            p = hc(la, r, n)
            if p is not None and p == num - den:
                ok2 += 1
            else:
                bad2 += 1
    print("    (HC) = prof(S) - prof([0,r)) : %d ok, %d mismatch" % (ok2, bad2))
    return ok, bad, ok2, bad2


def main():
    part_A()
    a, d = part_B()
    part_C()
    print()
    if d == 0:
        print("VERDICT: (HC) matches the residual on every record tested.")
    else:
        print("VERDICT: (HC) does NOT match the residual in general -- see the deviations above.")
    print("The prize is not proved. Nothing banked.")


if __name__ == "__main__":
    main()
