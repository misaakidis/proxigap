#!/usr/bin/env python3
"""pi-adic Newton polygon for v2(|N(f)|) on Z[zeta_{2^v}]  --  unconditional form of star'.

Identity (this script's subject).  For f a digit vector on Z/n, n=2^v, alpha = sum_e f_e zeta^e,
let S_k := sum_e f_e * C(e,k)  (binomial moments).  Then

    v2(|N(alpha)|) = v_p(alpha) = min_k ( k + phi(n) * v2(S_k) ),        phi(n) = n/2

exact whenever the minimum is attained at a single k (ordinary Newton-polygon caveat).
Mod 2, Lucas gives  C(e,k) odd  <=>  k is a binary submask of e, so for f primitive

    v2(|N(alpha)|) = min { k : sum_{e : k submask of e} f_e  is odd }.

Relation to notes/c1_automatic_norms.md 4.2.3: Lemma L there is the 2-sparse (opp2) case
hr~ = eps(zeta^a - zeta^b), where this reduces to 2^{v2(b-a)} = lowest set bit of a XOR b.
The polygon form needs no Aut-rep 3+3 hypothesis and covers the listed star' counterexamples.

Subcommands: identity | opp2 | counterex | fourfour | residual | all
"""
import sys, itertools
from math import comb
from fractions import Fraction

# ---------- exact norm in Z[x]/(x^{n/2}+1) ----------
def norm(f, n):
    """N(alpha) as an exact integer: det of the multiplication matrix, fraction-free (Bareiss)."""
    d = n // 2
    coeff = [0] * d
    for e, v in f.items():
        e %= n; s = 1
        if e >= d: e -= d; s = -1
        coeff[e] += s * v
    M = [[0] * d for _ in range(d)]
    for j in range(d):
        for i in range(d):
            if coeff[i]:
                k = i + j; s = 1
                if k >= d: k -= d; s = -1
                M[k][j] += s * coeff[i]
    # Bareiss fraction-free elimination on integers
    sign = 1; prev = 1
    for i in range(d - 1):
        if M[i][i] == 0:
            piv = next((r for r in range(i + 1, d) if M[r][i] != 0), None)
            if piv is None: return 0
            M[i], M[piv] = M[piv], M[i]; sign = -sign
        for r in range(i + 1, d):
            for c in range(i + 1, d):
                M[r][c] = (M[r][c] * M[i][i] - M[r][i] * M[i][c]) // prev
            M[r][i] = 0
        prev = M[i][i]
    return sign * M[d - 1][d - 1]

def v2(m):
    if m == 0: return None
    k = 0
    while m % 2 == 0: m //= 2; k += 1
    return k

# ---------- the two forms of the identity ----------
def newton(f, n):
    """min_k ( k + phi(n)*v2(S_k) ); returns (value, #argmin)."""
    phi = n // 2; best = None; arg = 0
    for k in range(0, n + 1):
        S = sum(v * comb(e, k) for e, v in f.items() if e >= k)
        if S == 0: continue
        val = k + phi * v2(S)
        if best is None or val < best: best, arg = val, 1
        elif val == best: arg += 1
    return best, arg

def submask_least(f, n):
    """least k whose binary-superset sum of f is odd (valid for f primitive)."""
    for k in range(n):
        if sum(v for e, v in f.items() if (k & e) == k) % 2: return k
    return None

def truth(f, n):
    N = norm(f, n)
    return None if N == 0 else v2(abs(N))

# ---------- generators ----------
def carrying_3p3(n, limit=None):
    """3+3 Aut-reps with equal power sums j=0,1,2 over Z (genuine carrying pairs)."""
    out = []; sig = {}
    for T in itertools.combinations(range(n), 3):
        sig.setdefault((sum(T), sum(x * x for x in T)), []).append(T)
    for Ts in sig.values():
        if len(Ts) < 2: continue
        for i in range(len(Ts)):
            for j in range(i + 1, len(Ts)):
                f = {}
                for e in Ts[i]: f[e] = f.get(e, 0) + 1
                for e in Ts[j]: f[e] = f.get(e, 0) - 1
                f = {e: v for e, v in f.items() if v}
                if f:
                    out.append(f)
                    if limit and len(out) >= limit: return out
    return out

def aut_4p4(n, limit=400):
    """4+4 Aut-reps (the locus that ESCAPES opp2 per c1_automatic_norms.md 4.2.3)."""
    out = []; sig = {}
    for T in itertools.combinations(range(n), 4):
        sig.setdefault((sum(T), sum(x * x for x in T)), []).append(T)
    for Ts in sig.values():
        if len(Ts) < 2: continue
        for i in range(len(Ts)):
            for j in range(i + 1, len(Ts)):
                f = {}
                for e in Ts[i]: f[e] = f.get(e, 0) + 1
                for e in Ts[j]: f[e] = f.get(e, 0) - 1
                f = {e: v for e, v in f.items() if v}
                if f:
                    out.append(f)
                    if len(out) >= limit: return out
    return out

# ---------- checks ----------
def check(label, cases, n):
    ok = tie = bad = 0; ex = []
    for f in cases:
        t = truth(f, n)
        if t is None: continue
        val, arg = newton(f, n)
        if val == t: ok += 1
        elif arg > 1: tie += 1
        else:
            bad += 1
            if len(ex) < 4: ex.append((f, t, val, arg))
    print(f"  {label:34s} n={n:3d}  tested {ok+tie+bad:5d}   exact {ok:5d}   tie-slack {tie:3d}   FALSE {bad:3d}")
    for e in ex: print("       counterexample:", e)
    return bad

def cmd_identity():
    print("Newton-polygon identity on genuine 3+3 carrying pairs:")
    bad = 0
    for n in (8, 16, 32, 64):
        bad += check("carrying 3+3 (exhaustive)", carrying_3p3(n, 4000), n)
    print("  Lucas submask criterion, counterexamples over 128x128:",
          sum(1 for e in range(128) for k in range(128)
              if (comb(e, k) % 2 == 1) != ((k & e) == k)))
    return bad

def cmd_opp2():
    print("Lemma L (opp2) is the 2-sparse case:  least-submask == 2^{v2(b-a)} == lowbit(a XOR b)")
    bad = 0
    for n in (16, 32, 64, 128):
        q = n // 4; t = 0
        for a in range(q):
            for b in range(a + 1, q):
                f = {a: 1, b: -1}
                lhs = submask_least(f, n)
                rhs = 2 ** v2(b - a)
                if lhs != rhs: bad += 1; print("     MISMATCH", n, a, b, lhs, rhs)
                t += 1
        print(f"  n={n:3d}  opp2 pairs on n/4 tested {t:5d}   agree {t-bad}")
    return bad

def cmd_counterex():
    """The three star' counterexamples named in c1_automatic_norms.md 4.2.3."""
    print("star' counterexamples (unconditional star' is FALSE there) -- polygon form:")
    bad = 0
    for n in (16, 32, 64):
        cases = {
            "hr={0:2} rational 2-power": {0: 2},
            "same-sign 2-sparse {0:1,n/8:1}": {0: 1, n // 8: 1},
            "4+4 escape {0:1,1:1,2:-1,3:-1}": {0: 1, 1: 1, 2: -1, 3: -1},
            "4+4 escape {0:2,1:-2}": {0: 2, 1: -2},
        }
        for name, f in cases.items():
            t = truth(f, n)
            val, arg = newton(f, n)
            flag = "OK " if val == t else ("tie" if arg > 1 else "FALSE")
            if val != t and arg == 1: bad += 1
            print(f"  n={n:3d}  {name:34s} v2(N)={t}  polygon={val} (#argmin={arg})  {flag}")
    return bad

def cmd_fourfour():
    print("4+4 Aut-reps -- the locus flagged as escaping the 3+3 hypothesis:")
    bad = 0
    for n in (16, 32, 64):
        bad += check("4+4 Aut-reps", aut_4p4(n, 400), n)
    return bad

def cmd_residual():
    """Recover base(m) and R_m(n) for opp2 hr from the identity alone."""
    print("R_2(n) from the identity:  {2^j : 0<=j<=v2(n)-4}  (claimed [THM] in 4.2.3)")
    for n in (16, 32, 64, 128):
        q = n // 4
        vals = set()
        for a in range(q):
            for b in range(a + 1, q):
                d = b - a
                if d == q // 2: continue            # antipodal -> m=3 branch
                vals.add(2 ** v2(d))
        pred = {2 ** j for j in range(0, max(0, v2(n) - 3))}
        print(f"  n={n:4d}  from identity {sorted(vals)}")
        print(f"        R_2 claim   {sorted(pred)}   match={sorted(vals)==sorted(pred)}")
        print(f"        base(2)=n/4={n//4}  base(3)=3n/8={3*n//8}")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    bad = 0
    if cmd in ("identity", "all"):  bad += cmd_identity() or 0; print()
    if cmd in ("opp2", "all"):      bad += cmd_opp2() or 0; print()
    if cmd in ("counterex", "all"): bad += cmd_counterex() or 0; print()
    if cmd in ("fourfour", "all"):  bad += cmd_fourfour() or 0; print()
    if cmd in ("residual", "all"):  cmd_residual()
    print("\nFALSE (non-tie) counterexamples total:", bad)
