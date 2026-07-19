"""Why does s=96 spike at p=5857 (113 free orbits vs baseline 6.6)?

Dissects every free collision orbit at that point and tests concrete mechanisms:

  H1  SUBGROUP CONFINEMENT: A u B lies in a coset of a proper subgroup mu_k < mu_s.
      A collision among k-th roots of unity is automatically a collision among
      s-th roots, so a subgroup that itself has many collisions would inflate the
      count.  Measured as the smallest k | s with (A u B) contained in a single
      mu_k-coset.
  H2  REPEATED ELEMENTS: the printed representatives showed several A with a
      repeated log.  Quantified here against the chance baseline.
  H3  A-B RELATION: is B = lam*A^{sigma} for some rotation and some power map
      (x -> x^t)?  Tests whether the two multisets are related by a field or
      group automorphism-like map.
  H4  ARITHMETIC OF p: compare the spike primes against non-spike primes with the
      same s on d = (p-1)/s, factorisations, and p mod small numbers.

Control: the same dissection at a NON-spike prime with the same s, and at a
power-of-two s, so that any feature found is checked to be absent there.
"""

from collections import defaultdict

from sympy import factorint, isprime

from experiments.targetE_orbits import orbits, setup


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def smallest_coset_subgroup(logs_all, s):
    """Smallest k | s such that all elements lie in one coset of mu_k.

    Elements are given by discrete logs mod s.  They lie in a coset of mu_k
    (k | s) iff all logs are congruent mod s/k.
    """
    for k in divisors(s):
        step = s // k
        if len({L % step for L in logs_all}) == 1:
            return k
    return s


def dissect(p, s, label):
    obs = orbits(p, s)
    free = [(sz, w, la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    short = len(obs) - len(free)
    base = s ** 5 / (36 * p * p)
    print(f"--- {label}: p={p} s={s}  free={len(free)} short={short} "
          f"baseline={base:.2f} ratio={len(free)/base if base else 0:.2f} ---")
    if not free:
        return

    # H1: subgroup confinement
    conf = defaultdict(int)
    for _, _, la, lb in free:
        conf[smallest_coset_subgroup(list(la) + list(lb), s)] += 1
    print(f"    H1 smallest containing mu_k (k|{s}): {dict(sorted(conf.items()))}")

    # H2: repeated elements
    repA = sum(1 for _, _, la, _ in free if len(set(la)) < 3)
    repB = sum(1 for _, _, _, lb in free if len(set(lb)) < 3)
    print(f"    H2 orbits with a repeat: A {repA}/{len(free)}, B {repB}/{len(free)}")

    # H3: B = lam * A^t  (as log sets: lb == t*la + c mod s)
    hits = defaultdict(int)
    for _, _, la, lb in free:
        for t in range(1, s):
            for c in range(s):
                if sorted(((t * x + c) % s) for x in la) == sorted(lb):
                    hits[t] += 1
                    break
    print(f"    H3 B = lam*A^t for some t: {dict(sorted(hits.items())) if hits else 'none'}")


if __name__ == "__main__":
    print("=== H4: arithmetic of the spike primes (s=96) ===")
    from experiments.targetE_growth import excess_and_types, primes_window
    rows = []
    for p in primes_window(96, 0.5, 2.0)[:16]:
        e, _ = excess_and_types(p, 96)
        rows.append((e, p))
    rows.sort(reverse=True)
    print(f"{'p':>7}{'excess':>10}{'d=(p-1)/s':>11}{'factor(d)':>18}{'factor(p+1)':>22}")
    for e, p in rows:
        d = (p - 1) // 96
        print(f"{p:>7}{e:>10}{d:>11}{str(dict(factorint(d))):>18}"
              f"{str(dict(factorint(p + 1))):>22}")

    print("\n=== orbit dissection ===")
    dissect(5857, 96, "SPIKE")
    dissect(7489, 96, "SPIKE-2")
    dissect(8641, 96, "control, same s, no spike")
    dissect(15233, 128, "control, power-of-two s")
