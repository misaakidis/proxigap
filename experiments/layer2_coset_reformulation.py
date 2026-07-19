"""Layer 2: the coset reformulation of the twist sum.

Establishes, exactly:

    Sum_j e(mj/d) T_j(t)  =  d * W_m(t),     W_m(t) := Sum_{a: rho(a)=e(-m/d)} psi(a + t a^2)

where T_j(t) = Sum_{a in F_p^*} rho^j(a) psi(a + t a^2), rho a character of order d.

Why it matters.  The m=0 case is the already-known collapse
    Sum_j T_j(t) = d * Sum_{a in ker rho} psi(a + t a^2)
which closes the naive "sum over twists" route (the sum degenerates to a subgroup
sum).  The general m says the FULL harmonic family {Sum_j e(mj/d) T_j}_{m} is the
family of COSET sums W_m -- i.e. the twist variable j and the coset variable m are
Fourier-dual.  Layer 2's kappa-uniform mixing therefore is not a statement about
twists at all; it is a statement about averaging over the d cosets of ker rho.

Consequence for the 2kappa-th moment (see notes/layer2_strategy.md Sec 3):

    Sum_m Sum_t |W_m(t)|^{2 kappa}  =  d^{-1} * (1/d^{2 kappa}) * Sum_t Sum_m |Sum_j e(mj/d) T_j(t)|^{2 kappa}

so the sqrt(d) that Layer 2 needs must come from cancellation ACROSS m.
"""

import cmath
import math


def characters(p):
    """Return a primitive root and the discrete log table mod p."""
    for g in range(2, p):
        seen, x = set(), 1
        for _ in range(p - 1):
            x = x * g % p
            seen.add(x)
        if len(seen) == p - 1:
            dlog = [0] * p
            x = 1
            for k in range(p - 1):
                dlog[x] = k
                x = x * g % p
            return g, dlog
    raise ValueError("no primitive root")


def check(p, d):
    assert (p - 1) % d == 0, "d must divide p-1"
    _, dlog = characters(p)
    e = lambda z: cmath.exp(2j * math.pi * z)
    psi = lambda a: e((a % p) / p)
    # rho(a) = e(dlog(a) / d)  -- order exactly d
    rho = lambda a: e(dlog[a] / d)

    worst = 0.0
    coset_sizes = set()
    for t in range(p):
        # T_j(t)
        T = []
        for j in range(d):
            T.append(sum(rho(a) ** j * psi(a + t * a * a) for a in range(1, p)))
        for m in range(d):
            lhs = sum(e(m * j / d) * T[j] for j in range(d))
            # coset C_m = { a : rho(a) = e(-m/d) } = { a : dlog(a) = -m mod d }
            C = [a for a in range(1, p) if dlog[a] % d == (-m) % d]
            coset_sizes.add(len(C))
            rhs = d * sum(psi(a + t * a * a) for a in C)
            worst = max(worst, abs(lhs - rhs))
    return worst, coset_sizes


if __name__ == "__main__":
    print(f"{'p':>5} {'d':>4} {'max |LHS-RHS|':>16} {'coset sizes':>14} {'(p-1)/d':>9}")
    for p, d in [(41, 8), (73, 8), (97, 16), (101, 4), (61, 12)]:
        worst, sizes = check(p, d)
        ok = "OK" if worst < 1e-9 else "FAIL"
        print(f"{p:>5} {d:>4} {worst:>16.3e} {str(sorted(sizes)):>14} {(p-1)//d:>9}  {ok}")
