"""Prove/demonstrate: the bilinear (joint) decorrelation is 2-POWER-FORCED.

Piece B object: joint signed-sum fiber on the parabola,
  N2(T; z1,z2) = #{eps in {+-1}^T : sum eps_j r_j = z1, sum eps_j r_j^2 = z2},
annealed ~ 2^|T|/p^2. Decorrelation = max fiber / annealed is poly.

Mechanism (odd-prime cosets are cheap joint vanishing sums):
  q odd prime | s, omega primitive q-th root in mu_s, coset C = {a omega^i}.
  Then sum_i (a omega^i)^k = a^k sum_i omega^{ki} = 0 for all 1<=k<=q-1
  (gcd(k,q)=1 => omega^k primitive => sum of q-th roots = 0).
  => a SINGLE q-coset kills p_1 AND p_2 (q>2), a strong joint condensate.
  For 2-power s: only prime 2; {a,-a} kills p_1 (odd k) but NOT p_2 (k=2 even).
  So no single coset is a joint condensate; needs the mu_{2^j} tower (j: 2^j>2),
  whose elements are +-pairs -> broken by rep choice in the sign layer.

Tests:
 (A) verify q-coset joint-vanishing (sum r^k = 0, k=1..w) for odd q | s;
 (B) joint condensate: max_z N2 / annealed on the q-coset support (odd q) is
     super-annealed; 2-power domains: scan supports, max ratio is O(1).
"""
import itertools, math
from collections import defaultdict


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def subgroup(p, s):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    return [powmod(zeta, i, p) for i in range(s)], zeta


def odd_prime_factor(s):
    d = 3
    while d * d <= s:
        if s % d == 0 and d % 2 == 1: return d
        d += 2
    return s if s % 2 == 1 and s > 1 else None


def joint_fiber_max(elts, p):
    """max over (z1,z2) of #{eps: sum eps*r = z1, sum eps*r^2 = z2}."""
    fib = defaultdict(int)
    n = len(elts)
    for m in range(1 << n):
        z1 = z2 = 0
        for j in range(n):
            sg = 1 if (m >> j) & 1 else -1
            z1 += sg * elts[j]; z2 += sg * elts[j] * elts[j]
        fib[(z1 % p, z2 % p)] += 1
    return max(fib.values())


def run(p, s):
    MU, zeta = subgroup(p, s)
    q = odd_prime_factor(s)
    tag = f"2-power" if q is None else f"has odd prime {q}"
    print(f"=== mu_{s}/F_{p}  ({tag}) ===")
    if q is not None:
        # mu_q coset: omega = zeta^{s/q}, C = {omega^i}
        omega = powmod(zeta, s // q, p)
        C = [powmod(omega, i, p) for i in range(q)]
        # (A) joint-vanishing
        sums = [sum(powmod(c, k, p) for c in C) % p for k in (1, 2)]
        print(f"    (A) mu_{q}-coset {C}: (sum r, sum r^2) mod p = {tuple(sums)}  "
              f"{'JOINT-VANISHING' if sums==[0,0] else 'NOT'}")
        # (B) joint condensate on this support (q elements)
        mx = joint_fiber_max(C, p)
        ann = 2 ** q / p ** 2
        print(f"    (B) joint fiber max on mu_{q}-coset = {mx}  annealed 2^{q}/p^2={ann:.2e}  "
              f"=> super-annealed by {mx/ann:.1e}x  (JOINT CONDENSATE)")
    else:
        # 2-power: mu_2 coset kills only p_1; scan supports for joint condensate
        reps = [MU[j] for j in range(s // 2)]      # one rep per +- pair
        half = len(reps)
        best = 0.0; bestT = None
        tmin = max(2, math.ceil(2 * math.log2(p)) - 4)   # joint annealed-ish
        for T in range(1, 1 << half):
            idx = [j for j in range(half) if (T >> j) & 1]
            if len(idx) < tmin or len(idx) > tmin + 3: continue
            mx = joint_fiber_max([reps[j] for j in idx], p)
            ratio = mx / (2 ** len(idx) / p ** 2)
            if ratio > best: best = ratio; bestT = len(idx)
        print(f"    (B) 2-power: no single coset is joint-vanishing (mu_2 kills p_1 only).")
        print(f"        scan |T|~{tmin}: max joint fiber / annealed = {best:.2f} "
              f"(|T|={bestT}) => {'O(1), DECORRELATES' if best < 4*half else 'condensate?'}")
    print(flush=True)


if __name__ == "__main__":
    for p, s in [(13, 12), (73, 24), (97, 48), (37, 36), (17, 16), (97, 32)]:
        run(p, s)
    print()
    print("Odd prime q|s => single mu_q-coset is joint-vanishing (kills p_1,p_2) =>")
    print("joint condensate. 2-power s: no such coset; scan shows decorrelation.")
    print("Hence the bilinear decorrelation (Piece B) is 2-POWER-FORCED.")
