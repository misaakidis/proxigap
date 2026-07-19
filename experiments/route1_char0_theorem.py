"""Route 1 (a): R_3(C) in exact closed form -- theorem + independent checks.

THEOREM.  Let mu_s subset C be the s-th roots of unity and

    R_3(C)(s) = #{(a,b) in mu_s^3 x mu_s^3 : sum a_i = sum b_i, sum a_i^2 = sum b_i^2}.

Then, with D_3(s) = 6s(s-1)(s-2) + 9s(s-1) + s the diagonal (b a permutation of a),

    R_3(C)(s) = D_3(s) + [3 | s] * (4s^2 - 12s).

In particular R_3(C) = (1 + O(1/s)) D_3, and R_3(C) = D_3 EXACTLY when 3 does not divide s.

PROOF.  Matching p_1 and p_2 is equivalent to matching e_1 and e_2 (Newton).  So a
non-diagonal solution is a pair of DISTINCT multisets A != B in mu_s of size 3 with
e_1(A)=e_1(B)=:u, e_2(A)=e_2(B)=:v, and necessarily e_3(A) != e_3(B).

Because every a_i lies on the unit circle, conj(a) = 1/a, so

    conj(e_1) = sum 1/a_i     = e_2/e_3,
    conj(e_2) = sum 1/(a_ia_j)= e_1/e_3.

Applying each to A and to B and subtracting:

    conj(u) = v/e_3(A) = v/e_3(B)  =>  v * (1/e_3(A) - 1/e_3(B)) = 0  =>  v = 0,
    conj(v) = u/e_3(A) = u/e_3(B)  =>  u = 0.

So e_1 = e_2 = 0 and A is the root set of x^3 - e_3(A), i.e. A = {c, c*om, c*om^2}
with om a primitive cube root of unity and c^3 = e_3(A).  This lies in mu_s iff
om in mu_s, i.e. 3 | s.  Hence:

 * 3 does not divide s  =>  NO non-diagonal solutions, R_3(C) = D_3.
 * 3 | s  =>  the cube-root triples are exactly the A with e_1=e_2=0; e_3(A) ranges
   over the cubes in mu_s (index 3, so s/3 values), one set each, each with 3
   distinct elements hence 6 orderings: 2s ordered triples in total, ALL sharing
   (e_1,e_2)=(0,0).  They contribute (2s)^2 ordered pairs, of which 2s*6 = 12s are
   diagonal.  Excess = 4s^2 - 12s.   QED

This script checks the two independent consequences numerically over F_p at
"generic" p (where R_3(F_p) = R_3(C)):
  CHECK 1: the closed form.
  CHECK 2: the classification -- every non-diagonal solution has e_1=e_2=0 and both
           A and B are cube-root triples.  (This is the proof's content, tested
           directly rather than via the count.)
"""

from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def generic_prime(s, mult=40):
    p = mult * s * s
    while not (p % s == 1 and isprime(p)):
        p += 1
    return p


def D3(s):
    return 6 * s * (s - 1) * (s - 2) + 9 * s * (s - 1) + s


def predicted(s):
    return D3(s) + (4 * s * s - 12 * s if s % 3 == 0 else 0)


def analyse(s):
    """Return (R_3, list of violations of the classification)."""
    p = generic_prime(s)
    g = find_gen(p)
    zeta = pow(g, (p - 1) // s, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    inmu = set(mu)
    om = pow(zeta, s // 3, p) if s % 3 == 0 else None

    # group ordered triples by (p_1, p_2)
    groups = defaultdict(list)
    for a1 in mu:
        for a2 in mu:
            for a3 in mu:
                key = ((a1 + a2 + a3) % p,
                       (a1 * a1 + a2 * a2 + a3 * a3) % p)
                groups[key].append((a1, a2, a3))

    R = sum(len(v) ** 2 for v in groups.values())

    violations = []
    for (P1, P2), tris in groups.items():
        sets = {tuple(sorted(t)) for t in tris}
        if len(sets) == 1:
            continue                      # no non-diagonal pairs in this group
        # non-diagonal solutions exist here: check the proof's classification
        e1, e2 = P1, (P1 * P1 - P2) * pow(2, p - 2, p) % p
        if (e1, e2) != (0, 0):
            violations.append(("e1,e2 nonzero", P1, P2))
            continue
        for S in sets:
            c = S[0]
            if om is None or {c, c * om % p, c * om * om % p} != set(S):
                violations.append(("not a cube-root triple", S))
    return R, violations


if __name__ == "__main__":
    print(f"{'s':>4}{'3|s':>6}{'R_3(C)':>11}{'predicted':>11}{'CHECK1':>8}"
          f"{'violations':>12}{'CHECK2':>8}")
    for s in [6, 7, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 24, 27, 30, 33, 36]:
        R, viol = analyse(s)
        print(f"{s:>4}{str(s % 3 == 0):>6}{R:>11}{predicted(s):>11}"
              f"{'OK' if R == predicted(s) else 'FAIL':>8}"
              f"{len(viol):>12}{'OK' if not viol else 'FAIL':>8}")
