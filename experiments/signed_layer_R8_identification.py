#!/usr/bin/env python3
"""
Is the corpus's lambda-twist / "signed layer" the same object as the half-window
ODD-FREQUENCY sector of (R8) (notes/fold_descent_contraction.md)?

Claim under test (coordinator): lambda = rho^{n/2}|_{mu_n} is the quadratic character
of mu_n, its kernel is mu_{n/2} = image of the fold, and odd frequencies j are where
the fold fibre {a,-a} is sign-sensitive; therefore the signed layer IS the odd sector.

Tests:
  T1  is lambda fibre-blind?   lambda(-a) vs lambda(a)
  T2  does lambda factor through the fold a -> a^2 ?
  T3  what does lambda-twisting do to a frequency?   lambda*chi_j = chi_{j+n/2}
  T4  parity of j under lambda-twist (the decisive one)
  T5  are P and Q even in t?  (P,Q formalism blind to the fibre-odd sector)
  T6  can the lambda-twisted observables separate a fold lift from its partner?
  T7  the section sign eps (the actual (R8) twist datum) -- is it a character?
"""
import itertools
import numpy as np


def primes_1_mod_n(n, count=6):
    out, k = [], 1
    while len(out) < count and k < 100000:
        p = k * n + 1
        if p > 2 and all(p % d for d in range(2, int(p**0.5) + 1)):
            out.append(p)
        k += 1
    return out


def setup(p, n):
    """gamma = generator of F_p^*, g = gamma^d = generator of mu_n, d=(p-1)/n."""
    d = (p - 1) // n
    for a in range(2, p):
        if all(pow(a, (p - 1) // q, p) != 1
               for q in set(_factor(p - 1))):
            gamma = a
            break
    g = pow(gamma, d, p)
    return gamma, g, d


def _factor(m):
    f, x = [], m
    q = 2
    while q * q <= x:
        while x % q == 0:
            f.append(q); x //= q
        q += 1
    if x > 1:
        f.append(x)
    return f


def mu(p, g, n):
    return [pow(g, i, p) for i in range(n)]


# lambda = quadratic character of mu_n : lambda(g^i) = (-1)^i
def lam(p, g, n, a):
    # discrete log of a base g in mu_n
    x, i = 1, 0
    while x != a:
        x = x * g % p; i += 1
    return (-1) ** i


def T1_T2_T3_T4(ns=(8, 16, 32), npr=2):
    print("=== T1/T2  is lambda fibre-blind, i.e. does it factor through the fold? ===")
    for n in ns:
        for p in primes_1_mod_n(n, npr):
            _, g, _ = setup(p, n)
            M = mu(p, g, n)
            fibre_blind = all(lam(p, g, n, a) == lam(p, g, n, (-a) % p) for a in M)
            # factors through a -> a^2 ?
            bysq = {}
            factors = True
            for a in M:
                s = a * a % p
                v = lam(p, g, n, a)
                if s in bysq and bysq[s] != v:
                    factors = False
                bysq[s] = v
            print(f"  n={n:3d} p={p:5d}:  lambda(-a)==lambda(a) for all a: {fibre_blind};"
                  f"  lambda factors through a->a^2: {factors}")
    print("  => lambda is CONSTANT on fold fibres {a,-a}: it cannot encode the fibre split.")
    print("     (reason: -1 = g^{n/2}, lambda(-1) = (-1)^{n/2} = +1 whenever 4 | n.)")

    print("\n=== T3/T4  what lambda-twisting does to a frequency ===")
    for n in ns:
        p = primes_1_mod_n(n, 2)[1]
        _, g, _ = setup(p, n)
        M = mu(p, g, n)
        ok = True
        for j in range(n):
            lhs = [lam(p, g, n, a) * pow(a, j, p) % p for a in M]
            rhs = [pow(a, (j + n // 2) % n, p) for a in M]
            if lhs != rhs:
                ok = False
        print(f"  n={n:3d} p={p:5d}:  lambda*chi_j == chi_{{j+n/2}} for all j: {ok};"
              f"   n/2 = {n//2} is {'EVEN' if (n//2) % 2 == 0 else 'ODD'}")
    print("  => lambda-twist is the frequency SHIFT j -> j + n/2.  For v >= 2, n/2 is even,")
    print("     so the twist PRESERVES the parity of j.  But fibre-sensitivity IS the parity")
    print("     of j (chi_j(-1) = (-1)^j).  lambda-twist is therefore transverse to the fold.")


def T5(ns=(8, 16), npr=2):
    """P(t,u) = sum_{a in mu_n} e_p(ta+ua^2),  Q = same with lambda(a) weight."""
    print("\n=== T5  are P and Q even in t?  (blindness of the (P,Q) formalism) ===")
    for n in ns:
        for p in primes_1_mod_n(n, npr):
            _, g, _ = setup(p, n)
            M = mu(p, g, n)
            lv = {a: lam(p, g, n, a) for a in M}
            w = np.exp(2j * np.pi / p)
            maxP = maxQ = 0.0
            for t in range(min(p, 60)):
                for u in range(min(p, 12)):
                    P = sum(w ** ((t * a + u * a * a) % p) for a in M)
                    Pm = sum(w ** ((-t * a + u * a * a) % p) for a in M)
                    Q = sum(lv[a] * w ** ((t * a + u * a * a) % p) for a in M)
                    Qm = sum(lv[a] * w ** ((-t * a + u * a * a) % p) for a in M)
                    maxP = max(maxP, abs(P - Pm)); maxQ = max(maxQ, abs(Q - Qm))
            print(f"  n={n:3d} p={p:5d}:  max|P(t,u)-P(-t,u)| = {maxP:.2e},"
                  f"   max|Q(t,u)-Q(-t,u)| = {maxQ:.2e}")
    print("  => BOTH P and Q are exactly even in t.  The substitution a -> -a (the fold")
    print("     fibre involution) acts trivially on the entire (P,Q) array, so no")
    print("     lambda-twisted observable built from P,Q can see the fibre split.")


def T6(n=16, npr=3):
    """
    Take A and its fold-partner B (swap one element a -> -a).
    Compare: untwisted power sums, lambda-twisted power sums, odd power sums.
    """
    print("\n=== T6  can lambda-twisted observables separate a lift from its partner? ===")
    print("   (B = A with one element a replaced by -a: same fold image A^2 = B^2)")
    for p in primes_1_mod_n(n, npr):
        _, g, _ = setup(p, n)
        M = mu(p, g, n)
        A = M[:6]
        a0 = A[0]
        B = [(-a0) % p] + A[1:]
        assert sorted(x * x % p for x in A) == sorted(x * x % p for x in B)
        lv = {a: lam(p, g, n, a) for a in M}
        difs_plain, difs_lam = [], []
        for j in range(1, 9):
            dp = (sum(pow(a, j, p) for a in A) - sum(pow(b, j, p) for b in B)) % p
            dl = (sum(lv[a] * pow(a, j, p) for a in A)
                  - sum(lv[b] * pow(b, j, p) for b in B)) % p
            difs_plain.append(dp); difs_lam.append(dl)
        print(f"  p={p:5d}")
        print(f"    plain  p_j(A)-p_j(B), j=1..8 : {difs_plain}")
        print(f"    lambda-twisted            : {difs_lam}")
    print("  => both vanish on EVEN j and are nonzero on ODD j, identically.")
    print("     lambda-twisting produces NO new separating observable: on a fixed subset")
    print("     it is only a relabelling of frequencies.  The separation is carried by the")
    print("     parity of j alone -- i.e. by the (R8) odd sector, which lambda does not touch.")


def T7(ns=(8, 16, 32)):
    """The actual (R8) twist datum: the section sign eps(a) = a / rep(a^2)."""
    print("\n=== T7  is the (R8) section sign eps a character? ===")
    for n in ns:
        p = primes_1_mod_n(n, 2)[1]
        _, g, _ = setup(p, n)
        h = n // 2
        rep = {pow(g, 2 * i, p): pow(g, i, p) for i in range(h)}
        eps = {}
        for i in range(n):
            a = pow(g, i, p)
            eps[a] = 1 if (a == rep[a * a % p]) else -1
        # multiplicativity test
        bad = 0
        M = mu(p, g, n)
        for a in M:
            for b in M:
                if eps[a * b % p] != eps[a] * eps[b]:
                    bad += 1
        # does eps see the fibre?
        sees = all(eps[a] == -eps[(-a) % p] for a in M)
        print(f"  n={n:3d} p={p:5d}:  eps multiplicative: {bad == 0} "
              f"({bad}/{n*n} violations);   eps(-a) == -eps(a): {sees}")
    print("  => eps is NOT a character (it is the half-window section sign), and it is")
    print("     exactly the datum that DOES see the fibre.  No character of mu_n can equal")
    print("     it, because a character with chi(-1)=-1 has odd index and is not lambda.")


if __name__ == "__main__":
    T1_T2_T3_T4(); T5(); T6(); T7()
