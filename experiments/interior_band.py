#!/usr/bin/env python3
"""
Interior-band census of E_w fibres at w = Theta(n)  (the parameters that actually matter).

DIVISOR FORMULATION.  M subset mu_n, |M|=m  <->  monic sigma_M = prod_{a in M}(X-a) | X^n-1.
Two m-subsets share their top w elementary symmetric functions  <=>  deg(sigma_M - sigma_M') < k,
k = m - w.  So Lambda_max(m) = largest number of monic degree-m divisors of X^n-1 lying in a fixed
k-dimensional affine subspace of coefficient space = max fibre of  M |-> (e_1(M),...,e_w(M)).

Annealed benchmark  A(m) = C(n,m) / p^w.   Prize form: Lambda_max <= poly(n) * max(1, A).
Interior band at rate rho = k/n:  k < m < n*sqrt(rho)   (Johnson .. capacity).

METHOD: meet-in-the-middle.  Split mu_n = H0 u H1 (n/2 each); precompute the coefficient vector of
prod(X-a) for every subset of each half; for a target (m,w) combine
    e_j(M) = sum_{a+b=j} e_a(S0) e_b(S1),
vectorised as outer products, and hash (e_1..e_w) -> key = sum_j e_j p^{j-1}  (needs p^w < 2^63).

CHAR-0 LIST (job 3): rerun with a LARGE prime P = 1 mod n.  Accidental collisions then have
probability ~ C(n,m)^2 / P^w << 1, so collisions mod P are (whp) exact char-0 collisions.
We report the accidental-collision bound so the claim is auditable.
"""
import sys, math, time, itertools
from collections import Counter
import numpy as np


def isp(m):
    if m < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if m % q == 0: return m == q
    d = 53
    while d*d <= m:
        if m % d == 0: return False
        d += 2
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p-1)//n, p)
        S = [pow(z, i, p) for i in range(n)]
        if len(set(S)) == n:
            return S
    raise RuntimeError("no generator")


def half_tables(half, p, wmax):
    """For every subset S of `half`, the TOP-indexed coefficient vector
        T_S[j] = coeff of X^{|S|-j} in prod_{a in S}(X-a) = (-1)^j e_j(S),   j = 0..wmax
    (T[0]=1 always).  These are the TOP w symmetric functions -- the object of the reformulation
    (deg(sigma_M - sigma_M') < k).  Update on adding a root a:  T_j <- T_j - a*T_{j-1}.
    Under sigma_M = sigma_{S0} sigma_{S1} the top vectors CONVOLVE, which is what the census uses.
    Returns dict size -> (T array (N,wmax+1), masks array)."""
    h = len(half)
    E = [None]*(1 << h)
    E[0] = np.zeros(wmax+1, dtype=np.int64); E[0][0] = 1
    for mask in range(1, 1 << h):
        lb = mask & (-mask)
        i = lb.bit_length()-1
        a = half[i]
        prev = E[mask ^ lb]
        cur = np.empty(wmax+1, dtype=np.int64)
        cur[0] = 1
        cur[1:] = (prev[1:] - a*prev[:-1]) % p
        E[mask] = cur
    out = {}
    for s in range(h+1):
        masks = [m for m in range(1 << h) if bin(m).count('1') == s]
        arr = np.array([E[m] for m in masks], dtype=np.int64)
        out[s] = (arr, np.array(masks, dtype=np.int64))
    return out


def fibre_census(n, p, m, w, want_members=False, chunk_rows=4096):
    """Return (max_fibre, hist Counter of fibre sizes, total, and optionally members of a top fibre)."""
    assert p**w < 2**62, "p^w overflow"
    mu = subgroup(n, p)
    h = n//2
    H0, H1 = mu[:h], mu[h:]
    T0 = half_tables(H0, p, w)
    T1 = half_tables(H1, p, w)
    powp = np.array([p**j for j in range(w)], dtype=np.int64)
    keys_all = []
    for i in range(max(0, m-h), min(h, m)+1):
        U, mu0 = T0[i]; V, mu1 = T1[m-i]
        if len(U) == 0 or len(V) == 0:
            continue
        for s in range(0, len(U), chunk_rows):
            Uc = U[s:s+chunk_rows]
            acc = np.zeros((len(Uc), len(V)), dtype=np.int64)
            for j in range(1, w+1):
                Ej = np.zeros((len(Uc), len(V)), dtype=np.int64)
                for a in range(0, j+1):
                    Ej += np.outer(Uc[:, a], V[:, j-a])
                acc += (Ej % p) * powp[j-1]
            keys_all.append(acc.ravel())
    keys = np.concatenate(keys_all)
    del keys_all
    keys.sort()
    edges = np.flatnonzero(np.concatenate(([1], np.diff(keys) != 0, [1])))
    counts = np.diff(edges)
    hist = Counter(counts.tolist())
    mx = int(counts.max())
    topkey = int(keys[edges[int(np.argmax(counts))]])
    return dict(max_fibre=mx, hist=hist, total=int(len(keys)), topkey=topkey)


def members_of_key(n, p, m, w, target, chunk_rows=4096):
    """Vectorised second pass: collect all m-subsets whose top-w key equals `target`."""
    mu = subgroup(n, p); h = n//2
    H0, H1 = mu[:h], mu[h:]
    T0 = half_tables(H0, p, w); T1 = half_tables(H1, p, w)
    powp = np.array([p**j for j in range(w)], dtype=np.int64)
    out = []
    for i in range(max(0, m-h), min(h, m)+1):
        U, mk0 = T0[i]; V, mk1 = T1[m-i]
        if len(U) == 0 or len(V) == 0:
            continue
        for s0 in range(0, len(U), chunk_rows):
            Uc = U[s0:s0+chunk_rows]
            acc = np.zeros((len(Uc), len(V)), dtype=np.int64)
            for j in range(1, w+1):
                Ej = np.zeros((len(Uc), len(V)), dtype=np.int64)
                for a in range(0, j+1):
                    Ej += np.outer(Uc[:, a], V[:, j-a])
                acc += (Ej % p) * powp[j-1]
            rr, cc = np.nonzero(acc == target)
            for r_, c_ in zip(rr.tolist(), cc.tolist()):
                m0 = int(mk0[s0+r_]); m1 = int(mk1[c_])
                S = [H0[b] for b in range(h) if (m0 >> b) & 1] + \
                    [H1[b] for b in range(h) if (m1 >> b) & 1]
                out.append(tuple(sorted(S)))
    return out


def antipodal_analysis(members, p):
    """For a fibre's members: is each antipodally closed?  Are pairs related by antipodal modification
    (i.e. is the symmetric difference negation-invariant)?"""
    neg = lambda x: (p - x) % p
    closed = [all(neg(x) in set(M) for x in M) for M in members]
    pair_anti = []
    for i in range(len(members)):
        for j in range(i+1, len(members)):
            D = set(members[i]) ^ set(members[j])
            pair_anti.append(all(neg(x) in D for x in D))
    return dict(n_closed=sum(closed), n_members=len(members),
                pairs_antipodal=sum(pair_anti), pairs=len(pair_anti))


def band(n, rho):
    k = int(round(rho*n))
    lo, hi = k+1, math.floor(n*math.sqrt(rho))
    return k, [m for m in range(lo, hi+1)]


def main():
    print("="*112)
    print("INTERIOR-BAND FIBRE CENSUS  (exact enumeration)")
    print("="*112)
    # --- calibration against the corpus baseline: n=16, p=17, k=8 (rho=1/2), m=9,10,11
    print("\n[CALIBRATION] n=16, p=17, k=8 (rho=1/2)  -- corpus reports Lambda_max/A = 1.0, 1.2, 3.4")
    n, p, k = 16, 17, 8
    print(f"  {'m':>3} {'w':>2} {'C(n,m)':>10} {'A':>10} {'Lambda_max':>11} {'ratio':>7} {'ratio/max(1,A)':>15}")
    for m in [9, 10, 11]:
        w = m-k
        r = fibre_census(n, p, m, w)
        A = math.comb(n, m)/p**w
        print(f"  {m:>3} {w:>2} {math.comb(n,m):>10} {A:>10.3f} {r['max_fibre']:>11} "
              f"{r['max_fibre']/A:>7.2f} {r['max_fibre']/max(1.0,A):>15.2f}")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------- n=32 driver
def largest_prime_1modn(n, bound):
    p = ((bound-1)//n)*n + 1
    while p > n:
        if isp(p):
            return p
        p -= n
    return None


def run_n32(rho, ms, p, tag, do_char0=True):
    n = 32
    k = int(round(rho*n))
    print(f"\n[n=32, rho={rho}, k={k}]  domain mu_32 subset F_{p}^*  ({tag})")
    print(f"  {'m':>3} {'w':>2} {'C(32,m)':>11} {'A':>12} {'Lam_max':>8} {'Lam/A':>8} "
          f"{'Lam/max(1,A)':>13} | {'char0 P':>9} {'Lam0':>5} {'acc.coll':>9} | {'top-fibre sizes':>16}")
    for m in ms:
        w = m-k
        if p**w >= 2**62:
            print(f"  {m:>3} {w:>2}  SKIP (p^w overflow)"); continue
        t0 = time.time()
        r = fibre_census(n, p, m, w)
        A = math.comb(n, m)/p**w
        # char-0 proxy: large prime P = 1 mod n with P^w < 2^62
        c0 = accb = P = None
        if do_char0:
            # cap P so (a) the packed key P^w and (b) any single product P^2 stay inside int64
            capk = int((2.0**62) ** (1.0/max(w, 1)))
            capm = int((2.0**62) ** 0.5)
            P = largest_prime_1modn(n, min(capk, capm))
            if P and P**w < 2**62 and P > p:
                r0 = fibre_census(n, P, m, w)
                c0 = r0['max_fibre']
                accb = math.comb(n, m)**2/(2.0*P**w)
        hist = sorted(r['hist'].items(), reverse=True)[:3]
        print(f"  {m:>3} {w:>2} {math.comb(n,m):>11} {A:>12.4g} {r['max_fibre']:>8} "
              f"{r['max_fibre']/A:>8.2f} {r['max_fibre']/max(1.0,A):>13.2f} | "
              f"{str(P):>9} {str(c0):>5} {(f'{accb:.1e}' if accb is not None else '-'):>9} | "
              f"{str(hist):>16}   ({time.time()-t0:.0f}s)")
        sys.stdout.flush()


def main2():
    print("="*130)
    print("n=32 INTERIOR BAND -- FULL EXACT ENUMERATION (jobs 1 & 3)")
    print("  A = C(32,m)/p^w ; char0 column = max fibre over a LARGE prime P (accidental-collision")
    print("  expectation printed; << 1 means the char-0 list is exact whp)")
    print("="*130)
    run_n32(0.25, [9, 10, 11, 12], 97, "rho=1/4, k=8, band m in 9..15")
    run_n32(0.5, [22, 21], 97, "rho=1/2, k=16, band m in 17..22")


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "n32":
    main2()
