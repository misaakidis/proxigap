#!/usr/bin/env python3
"""The 2^-40 audit: how many ternary units are there, really?

Under audit (Thm 151 / ACC.VACUUM): "at the prize the vacuum is a ~2^-40
fraction of the box -- 2^160 units against 2^203 cube vectors", and
separately "vacuum fraction ~ 3^{-cm} with c ~ 0.19".

A "ternary unit" here is a v in {0,+-1}^m, v != 0, with |N(v)| = 1, where
N is the exact tower norm Res(x^m+1, V_v).  Exact enumeration to m=8,
uniform sampling above.  Output: notes/data_vacuum_audit.txt.
"""
import itertools, math, random


def negmul(a, b, n):
    out = [0] * n
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if not bj:
                continue
            k = i + j
            if k < n:
                out[k] += ai * bj
            else:
                out[k - n] -= ai * bj
    return out


def tnorm(v):
    cur = list(v)
    mm = len(cur)
    while mm > 1:
        neg = [(-1) ** i * c for i, c in enumerate(cur)]
        pr = negmul(cur, neg, mm)
        cur = [pr[2 * i] for i in range(mm // 2)]
        mm //= 2
    return cur[0]


def exact(m):
    units = tot = 0
    for v in itertools.product((0, 1, -1), repeat=m):
        if not any(v):
            continue
        tot += 1
        if abs(tnorm(v)) == 1:
            units += 1
    return units, tot


def sampled(m, trials, rng):
    hits = 0
    for _ in range(trials):
        v = [rng.choice((0, 1, -1)) for _ in range(m)]
        if not any(v):
            continue
        if abs(tnorm(v)) == 1:
            hits += 1
    return hits, trials


def main():
    rng = random.Random(20260812)
    rows = []
    for m in (2, 4, 8):
        u, t = exact(m)
        rows.append((m, "EXACT", u / t, u, t))
        print(f"   m={m:3d} EXACT   units={u:8d} of {t:11d} fraction={u/t:.7g}")
    for m, trials in ((16, 400000), (32, 400000)):
        h, t = sampled(m, trials, rng)
        f = h / t
        rows.append((m, "SAMPLED", f, h, t))
        est = f * (3 ** m - 1)
        print(f"   m={m:3d} SAMPLED hits={h:8d} of {t:11d} fraction={f:.7g}"
              + (f"   -> est. units ~ {est:.4g}" if h else "   (0 hits)"))

    print("\nTEST 1: is the fraction of the form 3^{-c m} with CONSTANT c?")
    for m, kind, f, h, t in rows:
        if f > 0:
            c = -math.log(f) / (m * math.log(3))
            print(f"   m={m:3d}  fraction={f:.7g}  implied c={c:.4f}")
    for m in (8, 16):
        print(f"   c=0.19 predicts m={m}: {3.0 ** (-0.19 * m):.5g}")

    print("\nTEST 2: the note's own mechanism -- codimension m/2 -> 3^{-m/2}")
    for m, kind, f, h, t in rows:
        if f > 0:
            pred = 3.0 ** (-m / 2)
            print(f"   m={m:3d}  observed={f:.7g}  3^(-m/2)={pred:.7g}  ratio={f/pred:.3f}")
    print(f"   at the prize m=128: 3^-64 = 2^{-64*math.log2(3):.1f}")

    print("\nTEST 3: is 2^160 a COUNT or the banked COVOLUME (2^161.2)?")
    r = 63  # unit rank m/2 - 1 at m=128
    for S in (2.165, 3.0, 5.0):
        print(f"   S={S:<6} (2S)^{r} / 2^161.2 = 2^{r*math.log2(2*S) - 161.2:8.1f}")


if __name__ == "__main__":
    main()
