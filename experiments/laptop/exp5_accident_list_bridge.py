#!/usr/bin/env python3
r"""EXP5 (laptop): do accident words carry list mass at k >= 2, and does the
simple-pole converter turn them into explicit MCA-bad slopes?

WHY DECISIVE.  Lemmas A/B (OP911_WITNESS_CONSTRUCTION_ATTEMPT) killed the
naive accident->MCA-witness translations.  The one LEGITIMATE converter in
the literature is Cho26's simple-pole construction (Prop 2.8): ANY word U
with L >= 2 codewords in a ball converts into >= L(q-n)/(q-n+kL) CA/MCA-bad
slopes on the line f_a(x) = U(x)/(x-a), g_a(x) = -1/(x-a).  So the real
question is upstream: are accident words (the eta in {+-1}^n with
sum eta_c x_c = 0 mod p, w != 0) LIST-SPECIAL at k >= 2?

PANEL A: list profile Lambda(C, a, U) for every agreement threshold a at
once, for: accident words (all, at accident fields), comb words, random
+-1 words, random words.  FORK A: accident words show excess list mass at
some radius vs the +-1 controls => the D=1 spectrum reaches k >= 2 and the
bridge to Cho26's aperiodic bucket is live; flat profiles => the accident
spectrum is invisible to k >= 2 lists and the identification dies at the
object level (a decisive negative).

PANEL B: pole-convert the words with the largest list at the best radius;
enumerate ALL bad slopes of (f_a, g_a) exactly; verify Cho26's lower bound;
classify each bad slope's witness (tangent / periodic / aperiodic).
FORK B: aperiodic-witnessed bad slopes appear on pole lines seeded by
accident words (and not on comb-seeded ones) => the first explicit
aperiodic MCA witnesses of the program.

Runtime: ~2-6 min per field at n=16, k=2, q <= 260.  --smoke for a quick
syntax/logic pass at q=17.
"""
import sys

import numpy as np

SMOKE = "--smoke" in sys.argv


def mr_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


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


def cell(q, n):
    w = pow(primitive_root(q), (q - 1) // n, q)
    dom = np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)
    c0, c1 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    CW = ((c0.reshape(-1, 1) + c1.reshape(-1, 1) * dom[None, :]) % q
          ).astype(np.int16)
    return dom, CW


def accident_words(q, n):
    """All eta in {+-1}^n with sum eta_c x_c = 0 mod q and w != 0, via the
    pairing coordinates (exact, small)."""
    w0 = pow(primitive_root(q), (q - 1) // n, q)
    half = n // 2
    pw = [pow(w0, c, q) for c in range(half)]
    sols = []
    for code in range(3 ** half):
        v, tmp = 0, code
        w = []
        for c in range(half):
            d = tmp % 3 - 1
            tmp //= 3
            w.append(d)
            v = (v + d * pw[c]) % q
        if v == 0 and any(x != 0 for x in w):
            sols.append(w)
    etas = []
    for w in sols:
        zeros = [c for c in range(half) if w[c] == 0]
        base = [0] * n
        for c in range(half):
            if w[c] != 0:
                base[c], base[c + half] = w[c] % q, (-w[c]) % q
        for mask in range(1 << min(len(zeros), 4)):   # cap sign branches
            eta = base[:]
            for i, c in enumerate(zeros):
                s = 1 if (mask >> i) & 1 else q - 1
                eta[c] = eta[c + half] = s
            etas.append(np.array(eta, dtype=np.int16))
    return etas


def profile(CW, U):
    ag = (CW == U[None, :]).sum(axis=1)
    return np.bincount(ag, minlength=CW.shape[1] + 1)


def scale(S, n):
    Sset = set(S)
    return len([t for t in range(n)
                if {(s + t) % n for s in Sset} == Sset])


def bad_slopes(f1, f2, dom, CW, q, k, a):
    out = []
    for g in range(q):
        point = ((f1 + g * f2) % q).astype(np.int16)
        ag = (CW == point[None, :]).sum(axis=1)
        rows = np.nonzero(ag >= a)[0]
        for r_ in rows:
            A = np.nonzero(CW[r_] == point)[0]
            ok1 = bool(((CW[:, A] == f1[A].astype(np.int16)[None, :])
                        .all(axis=1)).any())
            ok2 = bool(((CW[:, A] == f2[A].astype(np.int16)[None, :])
                        .all(axis=1)).any())
            if not (ok1 and ok2):
                out.append((g, tuple(A.tolist())))
                break
    return out


def main():
    n, k = (8, 2) if SMOKE else (16, 2)
    fields = [17] if SMOKE else [97, 113, 257]
    L_report = [n - 2, n - 4, n // 2 + 2, n // 2, n // 2 - 1, k + 2, k + 1]
    rng = np.random.default_rng(7)
    for q in fields:
        if (q - 1) % n != 0:
            print(f"  [skip q={q}: no mu_{n}]")
            continue
        dom, CW = cell(q, n)
        acc = accident_words(q, n)
        print("=" * 100)
        print(f"(A) q={q}, n={n}, k={k}: list profiles"
              f" (cumulative #codewords with agreement >= a)"
              f"   [{len(acc)} accident words]")
        print("=" * 100)
        hdr = "    " + f"{'word':>22}" + "".join(
            f" {'a>=' + str(a):>8}" for a in L_report)
        print(hdr)

        def report(name, words):
            if not words:
                print(f"    {name:>22}: (none)")
                return None
            profs = np.array([profile(CW, U) for U in words])
            cum = profs[:, ::-1].cumsum(axis=1)[:, ::-1]
            mx = cum.max(axis=0)
            print("    " + f"{name:>22}" + "".join(
                f" {mx[a]:>8,}" for a in L_report))
            return cum

        comb = np.array([1 if (c % 2 == 0) else q - 1
                         for c in range(n)], dtype=np.int16)
        pm1 = [rng.choice([1, q - 1], n).astype(np.int16)
               for _ in range(40)]
        rnd = [rng.integers(0, q, n).astype(np.int16) for _ in range(40)]
        ca = report("accident words", acc[:60])
        report("comb word", [comb])
        report("random +-1 (40)", pm1)
        report("random (40)", rnd)

        # PANEL B: pole-convert the best accident word
        print(f"\n(B) q={q}: pole conversion of the best-listed words")
        cand = []
        if ca is not None:
            for i, U in enumerate(acc[:60]):
                cum = ca[i]
                for a in range(n, k, -1):
                    if cum[a] >= 2:
                        cand.append((a, int(cum[a]), U, f"accident#{i}"))
                        break
        for U, nm in [(comb, "comb")] + [(pm1[0], "pm1#0")]:
            cum = profile(CW, U)[::-1].cumsum()[::-1]
            for a in range(n, k, -1):
                if cum[a] >= 2:
                    cand.append((a, int(cum[a]), U, nm))
                    break
        cand.sort(key=lambda t: (-t[0], -t[1]))
        hdr2 = (f"    {'seed word':>14} {'a0':>4} {'L':>4} {'#bad':>6}"
                f" {'cho26 floor':>12} {'witness scales':>16}"
                f" {'aperiodic bad':>14}")
        print(hdr2)
        seen = set()
        for a0, L, U, nm in cand[:6]:
            base = nm.split("#")[0]
            if base in seen and base == "accident" and \
                    sum(1 for s in seen if s == "accident") >= 3:
                continue
            seen.add(base)
            alpha = int(rng.integers(1, q))
            while alpha in set(dom.tolist()):
                alpha = int(rng.integers(1, q))
            inv = np.array([pow(int((x - alpha) % q), q - 2, q)
                            for x in dom], dtype=np.int64)
            fa = (U.astype(np.int64) * inv) % q
            ga = (q - inv) % q
            a_test = max(a0, k + 1)
            bad = bad_slopes(fa, ga, dom, CW, q, k, a_test)
            floor = (L * (q - n)) // (q - n + k * L)
            scales = sorted({scale(A, n) for _, A in bad})
            nap = sum(1 for _, A in bad if scale(A, n) == 1)
            print(f"    {nm:>14} {a_test:>4} {L:>4} {len(bad):>6}"
                  f" {floor:>12} {str(scales):>16} {nap:>14}")
        print("  FORK A: accident rows above +-1 controls at some a =>"
              " spectrum reaches k>=2.  FORK B: aperiodic bad slopes on"
              " accident-seeded pole lines => first explicit aperiodic"
              " witnesses.")


if __name__ == "__main__":
    main()
