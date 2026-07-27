#!/usr/bin/env python3
"""Where the measured half-power comes from: an EXACT scaling symmetry of the matching sum.

The ladder k = 3..8 measures |F(J;K)| ~ p^{k-1+1/2}, half a power ABOVE the square-root
cancellation p^{k-1} the campaign set as (V)'s checkpoint. This script tests the reason,
and the reason says the checkpoint's threshold was set half a power too low.

THE STRUCTURE.  Fibring the matching variety over the two matched invariants,

    A_J(u,v) := Sum_{a in (F_p^x)^k, Sum a_i = u, Sum a_i^2 = v}  rho^{J}(a),
    F(J;K)    = Sum_{(u,v) in F_p^2}  A_J(u,v) * conj(A_K(u,v)) .                    (1)

Now a -> c*a for c in F_p^x maps the fibre over (u,v) bijectively onto the fibre over
(cu, c^2 v), and multiplies the character by rho^{|J|}(c) with |J| = Sum_i J_i. So

    A_J(cu, c^2 v) = rho^{|J|}(c) * A_J(u,v)                                          (2)

and therefore the summand of (1) satisfies

    A_J conj(A_K) (cu, c^2 v) = rho^{|J| - |K|}(c) * A_J conj(A_K) (u,v)
                              = A_J conj(A_K) (u,v)   whenever |J| = |K| mod d       (3)

-- and |J| = |K| mod d is EXACTLY the selection rule that makes F nonzero in the first
place. So on every pair that contributes at all, the summand of (1) is CONSTANT along the
orbits of (u,v) -> (cu, c^2 v). Those orbits have size p-1, and there are ~p of them.

THE CONSEQUENCE.  One full dimension of the sum carries no cancellation, by symmetry, and
cancellation can only happen among the ~p orbit representatives:

    |F|  ~  (p-1) * p^{1/2} * max|A|  ~  (p-1) * p^{1/2} * p^{(k-2)/2}  =  p^{k-1+1/2}

so the measured law is not a half-power deficit against square-root cancellation -- it IS
square-root cancellation, taken on the quotient of dimension 2k-3 rather than on V itself
(dim 2k-2). The campaign's threshold p^{k-1} forgot the scaling orbit.

WHAT IS TESTED HERE (no exponent is fitted anywhere):
    (2) the scaling identity, to machine precision
    (3) orbit-constancy of the summand exactly when the selection rule holds
        -- and its FAILURE when the rule does not hold, so the test can fail
    (1) F reconstructed from the orbit decomposition, to machine precision
    the normalised ratio |F| / ((p-1) * p^{k-3/2}) across a prime ladder: O(1) and flat
    is the prediction; a trend would refute the explanation

Usage:
    python3 experiments/v_scaling_orbit_law.py --d 3 --k 3 --pmax 400
"""

import argparse
import itertools
import sys

import numpy as np


def isprime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def fibre_sums(p, d, k, mss):
    """A_J(u,v) as a (p,p) array for every multiset J, by direct enumeration of fibres."""
    g = primitive_root(p)
    dlog = np.zeros(p, dtype=np.int64)
    x = 1
    for e in range(p - 1):
        dlog[x] = e
        x = x * g % p
    tup = np.array(list(itertools.product(range(1, p), repeat=k)), dtype=np.int64)
    u = tup.sum(axis=1) % p
    v = (tup * tup).sum(axis=1) % p
    idx = u * p + v
    lg = dlog[tup]                                    # (N, k) discrete logs
    A = {}
    for J in mss:
        e = (lg @ np.array(J, dtype=np.int64)) % d
        w = np.exp(2j * np.pi * e / d)
        acc = np.zeros(p * p, dtype=complex)
        np.add.at(acc, idx, w)
        A[J] = acc.reshape(p, p)
    return A, g


def orbits(p):
    """Orbits of (u,v) -> (c u, c^2 v) on F_p^2, as arrays of flat indices."""
    seen = np.zeros(p * p, dtype=bool)
    out = []
    for u in range(p):
        for v in range(p):
            i = u * p + v
            if seen[i]:
                continue
            orb = []
            for c in range(1, p):
                j = (c * u % p) * p + (c * c % p * v % p)
                if not seen[j]:
                    seen[j] = True
                    orb.append(j)
            if not seen[i]:
                seen[i] = True
                orb.append(i)
            out.append(np.array(sorted(set(orb)), dtype=np.int64))
    return out


def run(d, k, ps):
    print("=" * 98)
    print(f"Scaling-orbit law, d = {d}, k = {k}.   Prediction: |F| = (p-1) * O(p^(k-3/2))")
    print("=" * 98)
    mss = list(itertools.combinations_with_replacement(range(d), k))
    print(f"{'p':>6} {'#orb':>6} {'scaling id':>12} {'orbit-const':>12} "
          f"{'recon err':>11} {'max |F|/((p-1)p^' + f'{k-1.5}' + ')':>26} {'median':>10}")
    for p in ps:
        A, g = fibre_sums(p, d, k, mss)
        # (2) the scaling identity, on a few random c
        err2 = 0.0
        U, V = np.meshgrid(np.arange(p), np.arange(p), indexing="ij")
        for c in (g, pow(g, 3, p), p - 1):
            for J in mss[: min(len(mss), 6)]:
                lhs = A[J][(c * U) % p, (c * c % p * V) % p]
                rho = np.exp(2j * np.pi * (sum(J) * ((np.log(1) * 0) + 0)) / d)  # placeholder
                # rho^{|J|}(c): c = g^t so rho^{|J|}(c) = e(2 pi i |J| t / d)
                t = 0
                x = 1
                while x != c:
                    x = x * g % p
                    t += 1
                rho = np.exp(2j * np.pi * sum(J) * t / d)
                err2 = max(err2, float(np.abs(lhs - rho * A[J]).max()))
        orbs = orbits(p)
        # (3) orbit constancy of the summand, and (1) reconstruction
        errc, errr, vals = 0.0, 0.0, []
        offviol = 0.0
        for J in mss:
            for K in mss:
                S = (A[J] * A[K].conj()).ravel()
                dev = max(float(np.abs(S[o] - S[o][0]).max()) for o in orbs)
                if (sum(J) - sum(K)) % d == 0:
                    errc = max(errc, dev)
                    tot = sum(complex(S[o][0]) * len(o) for o in orbs)
                    errr = max(errr, abs(tot - S.sum()))
                    if J != K:
                        vals.append(abs(tot))
                else:
                    offviol = max(offviol, dev)      # must be LARGE: the test can fail
        nrm = [x / ((p - 1) * p ** (k - 1.5)) for x in vals]
        print(f"{p:>6} {len(orbs):>6} {err2:>12.2e} {errc:>12.2e} {errr:>11.2e} "
              f"{max(nrm):>26.4f} {np.median(nrm):>10.4f}")
        sys.stdout.flush()
        if p == ps[0]:
            print(f"       [control] orbit-constancy deviation OFF the selection rule: "
                  f"{offviol:.4g}  (must be large, else the test is vacuous)")
    print()
    print("scaling id / orbit-const / recon err at machine precision  =>  the summand of")
    print("F = Sum_{u,v} A_J conj(A_K) is constant on the ~p orbits of (u,v)->(cu,c^2 v),")
    print("so a full factor p-1 comes out with NO cancellation and the honest square-root")
    print("target is (p-1) * p^{(2k-3)/2} = p^{k-1+1/2}, not p^{k-1}.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d", type=int, default=3)
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--pmax", type=int, default=400)
    args = ap.parse_args()
    ps, nxt = [], 20
    for p in range(11, args.pmax):
        if isprime(p) and (p - 1) % args.d == 0 and p >= nxt:
            ps.append(p)
            nxt = int(p * 1.4)
    run(args.d, args.k, ps)


if __name__ == "__main__":
    main()
