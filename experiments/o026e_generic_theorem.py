"""O026e -- THE GENERIC BORN BOUND IS A THEOREM: even-size halves whose sums both have depth >= 2 are never dark to six digits.

Setting (O026 9): T in Z/2h pair-free, halves A, B in Z/h (pair-free there), R = F2[w]/(w^h), a = e1(A), b = e1(B),
alpha = v(a), beta = v(b) <= h/2 - 1, E2 = e2(A) + y e2(B), gamma(x) = x^2 + sigma3(x)/x, D = h/2 + 3,
   EE = a (gamma(a) + E2),   OO = b (y gamma(b) + E2),   dark to depth D  <=>  EE, OO in (w^D).

LEMMA A [P].  For a = w^alpha v (v a unit):  gamma(a) = v^2 (u^alpha + w^{2 alpha})  mod w^4,  u = 1 + w + w^2.
   (In R/(w^4) = F2[y]/(y^4-1) every unit has v^4 = 1 and sigma3 = sigma_{-1}, so sigma3(v)/v = v^2.)
LEMMA B [P, finite].  gamma(a) = y gamma(b) mod w^4 with alpha, beta >= 1  forces  min(alpha, beta) = 1.
   (Digit 1 forces alpha + beta odd.  For alpha odd >= 3, beta even: digit2 + digit3 of gamma(a) is 1 while that of
    y gamma(b) is 0.  For alpha even >= 2, beta odd >= 3: digit 3 of gamma(a) is 0 while that of y gamma(b) is 1.
    The enumeration below runs the closed formula over alpha, beta in 1..8, complete by u^4 = 1 mod w^4.)
THEOREM.  If |A|, |B| are even and alpha, beta >= 2, then v(e3bar(T)) <= h + 5.
   Proof.  EE, OO in (w^D) give gamma(a) + E2 in (w^{D-alpha}) and y gamma(b) + E2 in (w^{D-beta}); subtracting,
   gamma(a) = y gamma(b) mod w^{D - max(alpha,beta)}, and D - max >= 4 since max <= h/2 - 1 (a nonempty low section is a
   nonzero polynomial of degree < h/2).  Lemma B gives min(alpha, beta) = 1, contradiction.  Hence not both in (w^D), and
   v(e3bar(T)) = min(2 v(EE+OO), 2 v(OO)+1) <= h + 5.                                                            QED
COROLLARY.  The born bound (hence safety(3)) is open only for (I) min(alpha, beta) = 1 and (II) |A|, |B| both odd.
   On the census every mixed member is in the theorem's case except the 256 members of the (14, v(e1)=2) family at
   h = 32 (case I, all with d* = 0); case II does not occur (the even-split law).
RECURSION [T].  In case I with alpha = 1, write A = 2A' u (2A''+1) (|A'|, |A''| odd) and e2(B) = p(y^2) + y q(y^2):
   e3(A) + y a e2(B) = Frob(E_A + y(a'q + a''p)) + y Frob(O_A + a'p + y a''q),  E_A, O_A the pincer of (A', A''),
   so the deep EE-equation is a TWISTED ODD-ODD PINCER one level down with the demand halved (h/2+3 -> h/4+2, h/4+1).

Run: python3 experiments/o026e_generic_theorem.py   (~3 minutes)
"""
import os, sys, random
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, mixed, dstar
from o026b_spine_defect import ek, depth, add, mul, ymul, superset_zeta, gamma, wmul, winv

def pf(n, p, rng):
    X = [x for x in range(n) if rng.random() < p]
    return [x for x in X if (x + n // 2) % n not in X or x < (x + n // 2) % n]
def kcomp(a, b, n):
    ga, gb = gamma(a, n), gamma(b, n); yw = superset_zeta([0, 1] + [0] * (n - 2), n)
    s = add(ga, wmul(yw, gb, n)); return next((j for j in range(n) if s[j]), n)

if __name__ == "__main__":
    rng = random.Random(0)
    # Lemma A
    ok = tot = 0
    for n in (8, 16, 32):
        masks = range(1, 1 << n) if n <= 16 else [rng.getrandbits(n) for _ in range(20000)]
        for mask in masks:
            A = [i for i in range(n) if mask >> i & 1]
            if not A or any((x + n // 2) % n in A for x in A): continue
            a = ek(A, 1, n); al = depth(a, n); aw = superset_zeta(a, n); v = aw[al:] + [0] * al
            u = [1, 1, 1] + [0] * (n - 3); up = [1] + [0] * (n - 1)
            for _ in range(al): up = wmul(up, u, n)
            w2a = [0] * n
            if 2 * al < n: w2a[2 * al] = 1
            pred = wmul(wmul(v, v, n), add(up, w2a), n) if al > 0 else [0] * n
            tot += 1; ok += (gamma(a, n)[:4] == pred[:4])
    assert ok == tot
    print(f"Lemma A  gamma(a) = v^2 (u^alpha + w^{{2alpha}}) mod w^4: {ok}/{tot}")
    # Lemma B by enumeration of the closed formula
    n = 8
    def gam4(al, v1):
        u = [1, 1, 1, 0, 0, 0, 0, 0]; up = [1, 0, 0, 0, 0, 0, 0, 0]
        for _ in range(al): up = wmul(up, u, n)
        w2a = [0] * n
        if 2 * al < n: w2a[2 * al] = 1
        return wmul([1, 0, v1, 0, 0, 0, 0, 0], add(up, w2a), n)[:4]
    yw = [1, 1, 0, 0, 0, 0, 0, 0]
    exc = [(al, be) for al in range(1, 9) for be in range(1, 9) for v1 in (0, 1) for v1b in (0, 1)
           if gam4(al, v1) == wmul(yw, gam4(be, v1b) + [0] * 4, n)[:4]]
    assert all(min(e) == 1 for e in exc) and exc
    print(f"Lemma B  mod-w^4 compatibility needs min(alpha,beta) = 1: exceptional (alpha,beta) = {sorted(set(exc))}")
    # Theorem, sampled: even-even, alpha,beta >= 2  =>  k <= 3
    for h in (16, 32, 64):
        ks = Counter(); tries = 0
        while tries < 3000:
            A = pf(h, rng.choice([0.2, 0.4, 0.6]), rng); B = pf(h, rng.choice([0.2, 0.4, 0.6]), rng)
            if not A or not B or len(A) % 2 or len(B) % 2: continue
            a, b = ek(A, 1, h), ek(B, 1, h)
            if min(depth(a, h), depth(b, h)) < 2: continue
            ks[kcomp(a, b, h)] += 1; tries += 1
        assert max(ks) <= 3
        print(f"Theorem  h={h}: even-even, alpha,beta>=2: v(gamma(a)+y gamma(b)) spectrum {dict(sorted(ks.items()))}  (max 3)")
    # Corollary on the census
    mem = {16: phase_shadows(16), 32: phase_shadows(32)}
    fam = families64(mem[32]); mem[64] = sorted(set(S for F in fam.values() for S in F))
    cc = Counter()
    for h, M in mem.items():
        for S in M:
            if not mixed(S): continue
            T = list(S); A = sorted((t // 2) % h for t in T if t % 2 == 0); B = sorted(((t - 1) // 2) % h for t in T if t % 2)
            al, be = depth(ek(A, 1, h), h), depth(ek(B, 1, h), h)
            case = 'theorem' if min(al, be) >= 2 else ('case I' if min(al, be) == 1 else 'case II')
            cc[(h, case)] += 1
            if case != 'theorem': assert dstar(S, h)[0] == 0
    print("Corollary  mixed members by case:", dict(sorted(cc.items())), " (case I members all have d* = 0; case II absent)")
    # Recursion identity
    ok = N = 0
    for h in (16, 32):
        m = h // 2
        for _ in range(300):
            A = pf(h, 0.4, rng); B = pf(h, 0.4, rng)
            if not A or not B: continue
            a = ek(A, 1, h); lhs = add(ek(A, 3, h), ymul(mul(a, ek(B, 2, h), h), h))
            even = [lhs[2 * i] for i in range(m)]; odd = [lhs[2 * i + 1] for i in range(m)]
            A1 = sorted((x // 2) % m for x in A if x % 2 == 0); A2 = sorted(((x - 1) // 2) % m for x in A if x % 2)
            e2B = ek(B, 2, h); p = [e2B[2 * i] for i in range(m)]; q = [e2B[2 * i + 1] for i in range(m)]
            a1, a2 = ek(A1, 1, m), ek(A2, 1, m)
            EA = add(ek(A1, 3, m), ymul(mul(a1, ek(A2, 2, m), m), m)); OA = add(mul(ek(A1, 2, m), a2, m), ymul(ek(A2, 3, m), m))
            pe = add(EA, ymul(add(mul(a1, q, m), mul(a2, p, m)), m)); po = add(OA, add(mul(a1, p, m), ymul(mul(a2, q, m), m)))
            N += 1; ok += (even == pe and odd == po)
    assert ok == N
    print(f"Recursion  e3(A) + y a e2(B) = Frob(E_A + y(a'q+a''p)) + y Frob(O_A + a'p + y a''q): {ok}/{N}")
    print("Safety(3) is not proved; the prize is not proved.")
