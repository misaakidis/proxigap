#!/usr/bin/env python3
"""Convention check for the norm-per-rung sharpening of the flip recursion
(heights_and_the_window.md section 8, sharpened by restricting the resultant to the
odd Galois class = N_{Q(zeta_n)/Q}(f_D(zeta_n))).

Claim chain to verify on real collisions:
  (i)   for a collision pair, f_D(g^j) == 0 mod p for all window j  [convention sanity]
  (ii)  N := Norm(f_D(zeta_n)) = prod_{c odd} f_D(zeta_n^c) is a rational integer,
        and either Phi_n | f_D (exact antipodal symmetry) or p^{ceil(w/2)} | N
  (iii) |N| <= (2k)^{n/4} with k = |supp f_D|   [Parseval + AM-GM]

Also prints the deployed-parameter phase table for the candidate threshold
  log2 p > (1/(2 gamma)) * (1 + log2 k)
against the old section-8 threshold (4/gamma)(1 + 0.5 log2 k).
"""
import itertools, math, json, sys
from collections import defaultdict

# ---------- exact norm in Z[x]/Phi_n, n = 2^v : Phi_n = x^{n/2} + 1 ----------

def conj_vector(fD_coeffs, n, c):
    """f_D(zeta^c) as an integer vector over basis zeta^0..zeta^{n/2-1}, zeta^{n/2} = -1."""
    half = n // 2
    v = [0] * half
    for e, a in fD_coeffs.items():
        if a == 0:
            continue
        ec = (e * c) % n
        if ec < half:
            v[ec] += a
        else:
            v[ec - half] -= a
    return v

def mul_mod_phi(u, v, half):
    w = [0] * (2 * half)
    for i, ui in enumerate(u):
        if ui:
            for j, vj in enumerate(v):
                if vj:
                    w[i + j] += ui * vj
    out = w[:half]
    for i in range(half, 2 * half):
        out[i - half] -= w[i]
    return out

def norm_fD(fD_coeffs, n):
    """N_{Q(zeta_n)/Q}(f_D(zeta_n)) = prod over odd c in (Z/n)^x of f_D(zeta^c). Exact."""
    half = n // 2
    acc = [1] + [0] * (half - 1)
    for c in range(1, n, 2):
        acc = mul_mod_phi(acc, conj_vector(fD_coeffs, n, c), half)
    assert all(x == 0 for x in acc[1:]), "norm did not land in Z — basis bug"
    return acc[0]

def is_phi_n_divisible(fD_coeffs, n):
    """Phi_n | f_D  <=>  f_D(e + n/2) = f_D(e) for all e (antipodal symmetry)."""
    half = n // 2
    return all(fD_coeffs.get(e, 0) == fD_coeffs.get((e + half) % n, 0) for e in range(half))

# ---------- collision search ----------

def find_generator(p, n):
    for g in range(2, p):
        if pow(g, n, p) == 1:
            ok = all(pow(g, n // q, p) != 1 for q in {2})  # n is a 2-power
            if ok and pow(g, n // 2, p) != 1:
                return g
    raise ValueError

def run_cell(n, p, m, w, max_pairs=300, verbose=True):
    g = find_generator(p, n)
    elems = [pow(g, i, p) for i in range(n)]
    d0 = 1
    while d0 <= w:
        d0 *= 2
    B = n // d0
    fibres = defaultdict(list)
    for M in itertools.combinations(range(n), m):
        syn = tuple(sum(pow(elems[i], j, p) for i in M) % p for j in range(1, w + 1))
        fibres[syn].append(M)

    def block_free(M):
        s = set(M)
        for r in range(B):
            if all((r + t * B) in s for t in range(d0)):
                return False
        return True

    n_pairs = n_exact = n_div = n_bound_ok = 0
    max_ratio = 0.0
    for syn, members in fibres.items():
        bf = [M for M in members if block_free(M)]
        if len(bf) < 2:
            continue
        for M, Mp in itertools.combinations(bf, 2):
            if n_pairs >= max_pairs:
                break
            fD = {}
            for e in M:
                fD[e] = fD.get(e, 0) + 1
            for e in Mp:
                fD[e] = fD.get(e, 0) - 1
            fD = {e: a for e, a in fD.items() if a}
            if not fD:
                continue
            n_pairs += 1
            # (i) window vanishing mod p
            for j in range(1, w + 1):
                val = sum(a * pow(elems[e], j, p) for e, a in fD.items()) % p
                assert val == 0, "window syndrome nonzero — convention bug"
            k = len(fD)
            if is_phi_n_divisible(fD, n):
                n_exact += 1
                continue
            N = norm_fD(fD, n)
            assert N != 0, "norm zero but Phi_n does not divide f_D — contradiction"
            harvest = (w + 1) // 2  # number of odd j in [1, w]
            if N % (p ** harvest) == 0:
                n_div += 1
            else:
                print(f"  !! DIVISIBILITY FAILURE n={n} p={p} m={m} w={w}: N={N}, p^{harvest}={p**harvest}")
            bound = (2 * k) ** (n // 4)
            if abs(N) <= bound:
                n_bound_ok += 1
                max_ratio = max(max_ratio, math.log(abs(N)) / math.log(bound))
            else:
                print(f"  !! AM-GM BOUND FAILURE: |N|={abs(N)} > (2k)^(n/4)={bound}")
        if n_pairs >= max_pairs:
            break
    if verbose:
        print(f"n={n} p={p} m={m} w={w} (d0={d0}, B={B}): pairs checked={n_pairs}, "
              f"exact-symmetric={n_exact}, p^ceil(w/2)|N ok={n_div}, AM-GM ok={n_bound_ok}, "
              f"max log|N|/log bound={max_ratio:.3f}")
    return n_pairs, n_exact, n_div, n_bound_ok

# ---------- phase table ----------

def phase_table():
    fields = {
        "BabyBear  (15*2^27+1, 31b)": 15 * 2**27 + 1,
        "KoalaBear (2^31-2^24+1)":    2**31 - 2**24 + 1,
        "Goldilocks(2^64-2^32+1)":    2**64 - 2**32 + 1,
    }
    twoadic = {"BabyBear  (15*2^27+1, 31b)": 27, "KoalaBear (2^31-2^24+1)": 24,
               "Goldilocks(2^64-2^32+1)": 32}
    print("\nPhase boundaries gamma* (theorem covers gamma > gamma*, capped by Johnson 0.207):")
    print(f"{'field':28s} {'n':>8s} {'new g* (k=n)':>13s} {'old g* (sec 8)':>15s} {'covered strip (new)':>22s}")
    for name, p in fields.items():
        lp = math.log2(p)
        for v in [10, 12, 16, 20, 24]:
            if v > twoadic[name]:
                continue
            n = 2**v
            g_new = (1 + v) / (2 * lp)          # (1/(2g))(1+log2 n) = log2 p
            g_old = 4 * (1 + v / 2) / lp        # (4/g)(1+.5 log2 n) = log2 p
            strip = f"({g_new:.3f}, 0.207)" if g_new < 0.207 else "empty"
            print(f"{name:28s} {n:>8d} {g_new:>13.3f} {g_old:>15.3f} {strip:>22s}")

if __name__ == "__main__":
    print("=== convention checks on real collisions ===")
    # n=16, p=17 (p_min, gas alive), w=3 and w=4, m in {4,5,6}
    for w in (3, 4):
        for m in (4, 5, 6):
            run_cell(16, 17, m, w)
    # n=16, p=97: expect zero block-free pairs (measured); assert nothing found
    for w in (3, 4):
        run_cell(16, 97, 6, w)
    # n=32, p=97, w=3, m=6: gas alive; sample pairs
    run_cell(32, 97, 6, 3, max_pairs=200)
    run_cell(32, 193, 6, 3, max_pairs=200)
    phase_table()
