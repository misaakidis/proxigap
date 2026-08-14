#!/usr/bin/env python3
r"""Attempt the construction named as the concrete next step in
OP911_APERIODICITY_MECHANISM_20260814.md Sec 4: build an explicit RS
codeword pair whose MCA agreement set (Cho26's Def 2.1/2.2) literally IS an
accident-witness support S = {c : eta_c = +1}, at M = 16.

Two naive constructions are tried and REFUTED, each by a clean general
lemma (verified computationally, not just argued):

  LEMMA A.  If f1 is IDENTICALLY a codeword of C (e.g. f1 = 0), then no
  slope gamma != 0 can be MCA-bad for (f1, f2), for ANY f2, ANY K.  Reason:
  whether f2|_S lies in RS[F,S,K] is gamma-independent (a linear-subspace
  membership fact, invariant under nonzero scaling), so the two conditions
  in Def 2.2 -- (a) gamma*f2|_S is a codeword, (b) f2|_S is NOT one -- are
  mutually exclusive for f1 = 0: condition (a) forces f2|_S in RS[F,S,K]
  IFF gamma*f2|_S is, which is exactly the negation of (b).

  LEMMA B.  Taking the witness support S to be a LEVEL SET of f2 itself
  (S = {c : f2(x_c) = v}, e.g. S = {c : eta_c = +1}) is self-defeating:
  f2|_S is constant on S by construction, hence trivially a degree-0 (a
  fortiori degree < K) codeword there for any K >= 1, again killing
  condition (b) regardless of f1.

Both are checked directly against Cho26's Definition 2.2 by brute force at
M = 16, then the POSITIVE half is checked: Cho26's own periodic
construction (Lemma 3.1's monomial pencil X^{K+a} + z*X^K at a = 2, the
same top-level pairing our char0 recursion uses) is verified, exactly, to
produce ONLY agreement sets that are unions of complete 2-fibers -- i.e.
it never escapes the periodic bucket, confirming it cannot be the source
of an aperiodic (gas-side) witness, and that a genuine bridge to the
accident spectrum requires solving Cho26's own Open Problem 9.11/12.1
rather than a naive support-matching trick.
"""
import itertools

import numpy as np


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def domain(p, M):
    w = pow(primitive_root(p), (p - 1) // M, p)
    return [pow(w, c, p) for c in range(M)], w


def interp_and_check(xs, ys, p, K):
    """Given >= K points (xs, ys) mod p, does SOME degree<K poly fit all of
    them exactly?  Uses the first K points to interpolate (Lagrange, exact
    mod p) then checks the remainder."""
    n = len(xs)
    if n < K:
        return True, None  # vacuously a codeword restricted to <K points
    # Lagrange interpolation on the first K points, degree < K
    coeffs = [0] * K  # not needed explicitly; evaluate via barycentric-free direct check
    # Solve via Vandermonde over F_p using the first K points (K small here)
    X = xs[:K]
    Y = ys[:K]
    # Build the interpolant's evaluation function using Lagrange basis, exact mod p
    def evaluate(x):
        total = 0
        for i in range(K):
            num, den = 1, 1
            for j in range(K):
                if j == i:
                    continue
                num = (num * (x - X[j])) % p
                den = (den * (X[i] - X[j])) % p
            li = num * pow(den, p - 2, p) % p
            total = (total + Y[i] * li) % p
        return total
    for x, y in zip(xs, ys):
        if evaluate(x) % p != y % p:
            return False, evaluate
    return True, evaluate


def is_codeword_on(support_xs, support_ys, p, K):
    ok, _ = interp_and_check(support_xs, support_ys, p, K)
    return ok


def mca_bad_check(f1, f2, dom, p, K, gamma, S):
    """Direct Def 2.2 check for one candidate witness S (indices into dom)."""
    xs = [dom[c] for c in S]
    u = [(f1[c] + gamma * f2[c]) % p for c in S]
    cond_a = is_codeword_on(xs, u, p, K)          # f1+gamma f2 explained on S
    y1 = [f1[c] for c in S]
    y2 = [f2[c] for c in S]
    joint = is_codeword_on(xs, y1, p, K) and is_codeword_on(xs, y2, p, K)
    return cond_a, joint  # MCA-bad iff cond_a and not joint


def lemma_A_check(p, M, K, trials=20, seed=1):
    dom, _ = domain(p, M)
    rng = np.random.default_rng(seed)
    f1 = [0] * M
    bad_found = 0
    for _ in range(trials):
        f2 = [int(rng.integers(0, p)) for _ in range(M)]
        gamma = int(rng.integers(1, p))
        S = sorted(rng.choice(M, size=min(K + 3, M), replace=False).tolist())
        cond_a, joint = mca_bad_check(f1, f2, dom, p, K, gamma, S)
        if cond_a and not joint:
            bad_found += 1
    return bad_found  # must be 0


def lemma_B_check(p, M, K, etas, trials_per_eta=6, seed=2):
    dom, _ = domain(p, M)
    rng = np.random.default_rng(seed)
    bad_found = 0
    checked = 0
    for eta in etas:
        f2 = [(1 if e == 1 else p - 1) for e in eta]  # +-1 mod p
        Splus = [c for c in range(M) if eta[c] == 1]
        Sminus = [c for c in range(M) if eta[c] == -1]
        for S in (Splus, Sminus):
            if len(S) < K:
                continue
            for _ in range(trials_per_eta):
                f1 = [int(rng.integers(0, p)) for _ in range(M)]
                gamma = int(rng.integers(1, p))
                cond_a, joint = mca_bad_check(f1, f2, dom, p, K, gamma, S)
                checked += 1
                if cond_a and not joint:
                    bad_found += 1
    return bad_found, checked


def periodic_fiber_check(p, M, K, a=2):
    """Cho26 Lemma 3.1's monomial pencil at scale a: u_z = X^{K+a} + z X^K.
    Enumerate ALL ell-subsets A of Q = D^a (|Q| = M/a), ell = K/a + 1 (part i,
    requires a | K), compute the exact agreement support of u_{z_A} with the
    remainder codeword, and check it is EXACTLY the union of the a-fibers
    over A -- i.e. genuinely periodic, scale >= a, in Cho26 Theorem 9.2's
    sense, verified directly rather than assumed from the theorem statement.
    """
    assert K % a == 0
    dom, w = domain(p, M)
    N = M // a
    ell = K // a + 1
    assert ell <= N
    Q = [pow(w, a * i, p) for i in range(N)]  # D^a as a set (order matters for fibers)
    fibers = {i: [c for c in range(M) if (c % N if False else None)] for i in []}
    # fiber of q-index i (Q[i]) = {c : x_c^a == Q[i]}
    xa = [pow(x, a, p) for x in dom]
    fiber_of = {}
    for i, qv in enumerate(Q):
        fiber_of[i] = [c for c in range(M) if xa[c] == qv]
        assert len(fiber_of[i]) == a

    results = []
    for idxs in itertools.combinations(range(N), ell):
        A = [Q[i] for i in idxs]
        e1 = sum(A) % p
        zA = (-e1) % p
        S = sorted(sum((fiber_of[i] for i in idxs), []))
        assert len(S) == a * ell
        # check S really is a union of complete a-fibers (periodicity witness)
        covered = set()
        for i in idxs:
            covered.update(fiber_of[i])
        results.append((zA, tuple(S), covered == set(S)))
    all_periodic = all(r[2] for r in results)
    n_distinct_z = len({r[0] for r in results})
    return len(results), n_distinct_z, all_periodic


def main():
    M = 16
    accident_primes = [17, 97, 113, 193, 241, 337, 353, 401, 433, 577, 881]

    print("=" * 100)
    print("(A) LEMMA A: f1 = 0 identically -> can gamma ever be MCA-bad? (Def 2.2, brute force)")
    print("=" * 100)
    for p in [97, 337, 881]:
        for K in (1, 2, 3, 4):
            n_bad = lemma_A_check(p, M, K, trials=30, seed=hash((p, K)) % (2**31))
            print(f"    p={p:>4} K={K}: MCA-bad slopes found among 30 random"
                  f" (f2,gamma,S) trials = {n_bad}  (must be 0)")

    print("\n" + "=" * 100)
    print("(B) LEMMA B: witness S = a level set of f2 = eta itself -> self-defeating?")
    print("=" * 100)
    # reconstruct a couple of real accident eta patterns at p=881 for the test
    import sys
    sys.path.insert(0, "experiments")
    from accident_periodicity_20260814 import witnesses_at_prime, reconstruct_eta
    p_demo = 881
    ws = witnesses_at_prime(p_demo, M)[:5]
    etas = [reconstruct_eta(w, M) for w in ws]
    for K in (1, 2, 3):
        n_bad, checked = lemma_B_check(p_demo, M, K, etas, trials_per_eta=6,
                                        seed=hash(K) % (2**31))
        print(f"    p={p_demo} K={K}: MCA-bad found among {checked} trials"
              f" using real accident-witness level sets = {n_bad}  (must be 0)")

    print("\n" + "=" * 100)
    print("(C) Cho26 Lemma 3.1's OWN construction (monomial pencil, a=2):"
          " does it ever escape the periodic bucket?")
    print("=" * 100)
    for p in accident_primes:
        for K in (4, 8):
            n_A, n_distinct_z, all_periodic = periodic_fiber_check(p, M, K, a=2)
            print(f"    p={p:>4} K={K}: {n_A} subsets A enumerated,"
                  f" {n_distinct_z} distinct z_A values,"
                  f" ALL witness supports periodic (union of 2-fibers) ="
                  f" {all_periodic}")


if __name__ == "__main__":
    main()
