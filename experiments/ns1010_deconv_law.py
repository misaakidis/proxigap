#!/usr/bin/env python3
"""ns1010 — a falsification check of the gapped-product law (Deconv'), at toy size.

THE LAW UNDER TEST (A22(d), [C]):
    A(0) != 0, deg A = q, B = Lambda_T split over mu_n, T of size t.
    If A*B has a gap of L consecutive zero coefficients, then there is a power of
    two M >= L+1 with
                        L + def_M(T) + q <= M - 1,
    where def_M(T) = min number of points by which T differs from a mu_M-periodic
    set = sum over mu_M-cosets c of min(|T cap c|, M - |T cap c|).

This script does NOT prove the law.  It is a private falsification check in the
regime the plan allows (n <= 64, exact, seconds): for every T it computes the
EXACT maximal gap achievable by any filter of degree <= q with A(0) != 0, and
tests the inequality.  Nothing here is banked as a proof step.

Method (exact, no search over filters).  Lambda_T(z) = prod_{x in T} (1 - x z).
For a window of L consecutive degrees [s, s+L) the condition "[z^j](A*Lambda_T)=0
for j in the window" is an L x (q+1) linear system in the coefficients of A whose
matrix is the Toeplitz block  W[j][i] = lambda_{j-i}.  A non-zero solution with
A(0) != 0 exists iff the system restricted to a0 = 1 is solvable, i.e. iff
rank(W) = rank(W | -W[:,0]) with the first column moved to the right-hand side.
Everything is over F_p with p = 1 mod n, and the run is repeated at a second
prime so that a rank drop peculiar to one prime cannot be mistaken for a gap.
"""

import itertools, sys

def roots_of_unity(p, n):
    """the n-th roots of unity in F_p, as a list; p must be 1 mod n"""
    assert (p - 1) % n == 0
    for g in range(2, p):
        if pow(g, (p - 1) // 2, p) == p - 1:       # a non-residue is a generator
            w = pow(g, (p - 1) // n, p)
            if pow(w, n // 2, p) == p - 1:         # w has exact order n
                return [pow(w, k, p) for k in range(n)], w
    raise RuntimeError("no primitive root found")

def locator(T, p):
    """coefficients of prod_{x in T} (1 - x z), low degree first"""
    L = [1]
    for x in T:
        n = len(L)
        L = [ ((L[i] if i < n else 0) - (x * L[i-1] if i else 0)) % p for i in range(n + 1) ]
    return L

def solve_affine(rows, rhs, ncol, p):
    """solve rows * a = rhs over F_p.  Returns (solvable, particular, kernel_basis)."""
    m = [r[:] + [b] for r, b in zip(rows, rhs)]
    piv_col = []
    r = 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [v * inv % p for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]
                m[i] = [(m[i][j] - f * m[r][j]) % p for j in range(ncol + 1)]
        piv_col.append(c)
        r += 1
        if r == len(m):
            break
    if any(all(row[c] == 0 for c in range(ncol)) and row[ncol] for row in m):
        return False, None, None
    part = [0] * ncol
    for i, c in enumerate(piv_col):
        part[c] = m[i][ncol]
    free = [c for c in range(ncol) if c not in piv_col]
    basis = []
    for f in free:
        v = [0] * ncol
        v[f] = 1
        for i, c in enumerate(piv_col):
            v[c] = (-m[i][f]) % p
        basis.append(v)
    return True, part, basis

def max_gap(lam, q, p, n):
    """The largest L such that some A with deg A EXACTLY q and A(0) = 1 makes L
       consecutive coefficients of A*Lambda vanish in an INTERIOR window.

       Interiority (reviewer R9, finding 4): the window must satisfy 1 <= s and
       s + L <= t + q, so that it excludes both the non-zero constant term
       A_0*lam_0 and the non-zero top coefficient A_q*lam_t.  Without it a window
       placed past deg(A*Lambda) reports a spurious gap of length q for every T
       ("the polynomial ended"), which is not a gap in a product at all."""
    t = len(lam) - 1
    deg = t + q                       # exact degree of A*Lambda once A_q != 0
    best, bests = 0, None
    for s in range(1, deg + 1):
        L = best + 1
        while s + L <= deg:           # strict interiority: degree `deg` is outside
            rows, rhs = [], []
            for j in range(s, s + L):
                row = [lam[j - i] if 0 <= j - i <= t else 0 for i in range(1, q + 1)]
                rows.append(row)
                rhs.append((-(lam[j] if 0 <= j <= t else 0)) % p)
            if q == 0:                # A = 1; deg A = 0 = q, no freedom
                ok = all(v == 0 for v in rhs)
            else:
                solvable, part, basis = solve_affine(rows, rhs, q, p)
                # need a solution with A_q != 0, so that deg A = q exactly
                ok = solvable and (part[q - 1] != 0 or any(b[q - 1] for b in basis))
            if not ok:
                break
            best, bests = L, s
            L += 1
    return best, bests

def defect(T, n, M):
    """min |T D U| over mu_M-periodic U:  sum over cosets of min(s, M-s)"""
    cnt = {}
    for k in T:
        cnt[k % (n // M)] = cnt.get(k % (n // M), 0) + 1     # cosets of mu_M <-> k mod n/M
    return sum(min(s, M - s) for s in cnt.values())

def law_holds(L, T, q, n, form):
    """form 'A22'   : exists a power of two M >= L+1   with L + def_M(T) + q <= M-1
       form 'excess': exists a power of two M >= L-q+1 with (L-q) + def_M(T) <= M-1"""
    e = L if form == "A22" else L - q
    add = q if form == "A22" else 0
    if e <= 0:
        return True, None
    M = 1
    while M < e + 1:
        M *= 2
    while M <= n:
        if e + defect(T, n, M) + add <= M - 1:
            return True, M
        M *= 2
    return False, None

def run(n, p, qmax, tmax, form="excess"):
    mu, w = roots_of_unity(p, n)
    viol, tested, witnesses, excess = [], 0, [], {}
    for t in range(1, tmax + 1):
        for idx in itertools.combinations(range(n), t):
            # fix the rotation gauge: only sets containing the point 1
            if 0 not in idx:
                continue
            T = [mu[k] for k in idx]
            lam = locator(T, p)
            for q in range(0, qmax + 1):
                L, s = max_gap(lam, q, p, n)
                tested += 1
                e = L - q
                excess.setdefault((t, q), []).append((e, idx))
                if L == 0:
                    continue
                ok, M = law_holds(L, idx, q, n, form)
                if not ok:
                    viol.append((idx, q, L, s))
                elif M is not None:
                    witnesses.append((idx, q, L, M, defect(idx, n, M)))
    return viol, tested, witnesses, excess

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    primes = {16: (1179649, 65537), 32: (1179649, 65537), 8: (1179649, 65537)}[n]
    tmax = {8: 7, 16: 8, 32: 6}[n]
    qmax = 4
    for form in ("A22", "excess"):
        print(f"### form = {form}")
        for p in primes:
            viol, tested, wit, excess = run(n, p, qmax, tmax, form)
            print(f"n={n} p={p}: {tested} (T,q) pairs tested, {len(viol)} violations")
            for v in viol[:6]:
                idx, q, L, s = v
                print(f"   VIOLATION  T={idx} q={q} gap L={L} at window {s}; "
                      f"defects {[ (M, defect(idx,n,M)) for M in [2,4,8,16,32] if M<=n ]}")
            if not viol:
                tight = [x for x in wit if (x[2] - x[1]) + x[4] == x[3] - 1 and x[2] - x[1] > 0]
                # a set that is mu_{M'}-periodic for some M' >= 2 is an equality case by
                # construction (see the quantifier catch); report the split
                aper = [x for x in tight
                        if all(defect(x[0], n, M) > 0 for M in [2**j for j in range(1, 1 + n.bit_length())]
                               if M <= n and M >= 2)]
                print(f"   no violation; {len(tight)} equality cases, of which "
                      f"{len(aper)} have an APERIODIC T (periodic ones are equality by construction), e.g.:")
                seen = set()
                for idx, q, L, M, d in tight:
                    key = (len(idx), q, L, M, d)
                    if key in seen:
                        continue
                    seen.add(key)
                    print(f"     T={idx} q={q} L={L} M={M} def={d}   ({L}-{q}+{d} = {M-1})")
                    if len(seen) >= 8:
                        break
            if form == "excess" and p == primes[0]:
                print("   max excess L-q per (t,q), and a set achieving it:")
                for (t, q), lst in sorted(excess.items()):
                    e, idx = max(lst)
                    if e > 0:
                        print(f"     t={t} q={q}: max(L-q) = {e}  e.g. T={idx}"
                              f"  defects {[(M, defect(idx,n,M)) for M in [2,4,8,16,32] if M<=n]}")
