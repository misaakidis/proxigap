"""S155 — the archimedean chart of the safety record.

Three checks, all self-contained:

  (1) THE PARSEVAL IDENTITY   sum_sigma |sigma(e3(T))|^2  ==  h * ||D||^2
      where D_s = M_s - M_{s+h} (SAFETY.md 1.5's residual vector).

  (2) THE PINCH IS SATURATED  darkness forces ||D||^2 >= 16, which 4|D, D != 0
      gives for free -- so the norm/AM-GM argument is exactly empty.

  (3) THE KILL-DIGIT WEIGHT LAW IS FALSE.  With D = 2E and w = #odd(E),
      ||E||^2 = w (mod 4), so dark => ||D||^2 = 0 (mod 16).  The candidate law
      "w != 0 mod 4 on every phase member" is refuted by an explicit witness.

Run: python3 experiments/s155_places_and_ladders.py
"""
import cmath
import itertools
import random
from collections import Counter


def records(T, h):
    """M (triple-sum counts mod 2h) and D (the half-turn residual, on Z/h)."""
    n = 2 * h
    M = [0] * n
    for a, b, c in itertools.combinations(sorted(T), 3):
        M[(a + b + c) % n] += 1
    return M, [M[s] - M[s + h] for s in range(h)]


def pair_free(T, h):
    S = set(T)
    return all(((x + h) % (2 * h)) not in S for x in T)


def embedding_energy(D, h):
    """sum over the h primitive (2h)-th roots of unity of |e3|^2."""
    n = 2 * h
    return sum(
        abs(sum(D[s] * cmath.exp(2j * cmath.pi * r * s / n) for s in range(h))) ** 2
        for r in range(1, n, 2)
    )


def check_parseval(trials=300, seed=7):
    random.seed(seed)
    worst = 0.0
    for kappa in range(2, 7):
        h = 2 ** kappa
        for _ in range(trials):
            m = random.randint(3, min(2 * h, 14))
            T = random.sample(range(2 * h), m)
            _, D = records(T, h)
            rhs = h * sum(d * d for d in D)
            worst = max(worst, abs(embedding_energy(D, h) - rhs) / max(1.0, rhs))
    return worst


def phase_configs(h, want, seed):
    """Sample pair-free phase configurations (mass = 2 mod 4, by the mass theorem)."""
    random.seed(seed)
    masses = [m for m in range(6, min(2 * h, 34) + 1) if m % 4 == 2 and m <= h]
    out, tries = [], 0
    while len(out) < want and tries < 4_000_000:
        tries += 1
        m = random.choice(masses)
        base = random.sample(range(h), m)
        T = [b + h * random.getrandbits(1) for b in base]
        _, D = records(T, h)
        if all(d % 2 == 0 for d in D):
            out.append((tuple(sorted(T)), D))
    return out, tries


def survey(configs):
    hist, dark = Counter(), 0
    for _, D in configs:
        E = [d // 2 for d in D]
        hist[sum(1 for e in E if e % 2) % 4] += 1
        dark += all(d % 4 == 0 for d in D)
    return hist, dark


if __name__ == "__main__":
    print("(1) Parseval  max relative error:", check_parseval())

    print("\n(3) w = #odd(D/2) mod 4, on phase configurations")
    h, n = 8, 16
    exhaustive = []
    for m in range(3, n + 1):
        for T in itertools.combinations(range(n), m):
            if not pair_free(T, h):
                continue
            _, D = records(T, h)
            if all(d % 2 == 0 for d in D):
                exhaustive.append((T, D))
    hist, dark = survey(exhaustive)
    print(f"  h=8  EXHAUSTIVE  phase={len(exhaustive)} dark={dark} w mod 4={dict(sorted(hist.items()))}")
    for kappa, seed in ((4, 15), (5, 16)):
        h = 2 ** kappa
        cfgs, tries = phase_configs(h, 3000, seed)
        hist, dark = survey(cfgs)
        print(f"  h={h:<3} sampled({tries:>7}) phase={len(cfgs)} dark={dark} w mod 4={dict(sorted(hist.items()))}")

    print("\n  WITNESS refuting 'w != 0 mod 4 on every phase member':")
    h, T = 16, (1, 2, 5, 9, 10, 15, 19, 23, 27, 29)
    _, D = records(T, h)
    E = [d // 2 for d in D]
    w = sum(1 for e in E if e % 2)
    print(f"    T={T}  pair-free={pair_free(T, h)}  mass={len(T)}")
    print(f"    D={D}  phase={all(d % 2 == 0 for d in D)}  dark={all(d % 4 == 0 for d in D)}")
    print(f"    w={w}  w mod 4={w % 4}  ||D||^2={sum(d * d for d in D)}  mod 16={sum(d * d for d in D) % 16}")
