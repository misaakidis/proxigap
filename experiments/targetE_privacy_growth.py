"""Idea 2: per-prime privacy — how many resonance classes share one degree-one P?

The needed statement (handoff idea 2): a single degree-one prime P above p
contains at most poly(s) of the height-<=6 invariants, as CLASSES (up to units
and Galois), not as raw tuples.

  * Raw-tuple version is vacuous: #{(A,B) : x = 0 mod P} = E_p ~ E_C + s^6/p,
    which at p ~ s^2 is ~s^4 -- poly(s) automatically.  So the content is in the
    class count.
  * Class proxy used here: distinct |N(x)|.  Unit and Galois translates share a
    norm, so distinct-norms UNDER-counts classes; it is a lower bound, which is
    the right direction for detecting growth (if the lower bound grows fast,
    privacy is in trouble).

MEASURED: at each s (powers of two), find the worst prime in the prize window and
count distinct norm classes among its free collision orbits.  Reports the growth
in s, to be compared against the corpus census R(s) = 18, 69, 166 at s = 16,32,64
(~s^1.2) from notes/lit_verify_resonance_privacy.md.

Note that census is for WEIGHT 4 (house <= 4); this family is WEIGHT 6.
"""

from collections import Counter

from experiments.targetE_growth import excess_and_types, primes_window
from experiments.targetE_orbits import orbits
from experiments.targetE_factor_invariants import norm_of_logs


def worst_prime(s, cap=24):
    ps = primes_window(s, 0.5, 2.0)[:cap]
    best, bp = -1, None
    for p in ps:
        e, _ = excess_and_types(p, s)
        if e > best:
            best, bp = e, p
    return bp, best


def classes_at(p, s):
    obs = orbits(p, s)
    free = [(la, lb) for (_, sz, w, la, lb) in obs if sz == s]
    norms = [abs(norm_of_logs(list(la), list(lb), s)) for la, lb in free]
    c = Counter(n for n in norms if n)
    # how many classes have norm exactly 2^k * p  (the resonance form u pi^k P)
    reson = 0
    for v, n in c.items():
        co = v
        while co % p == 0:
            co //= p
        while co % 2 == 0:
            co //= 2
        if co == 1:
            reson += n
    return len(free), len(c), reson


if __name__ == "__main__":
    print("per-prime class concentration at the WORST prime of each level")
    print(f"{'s':>5}{'p':>8}{'excess':>10}{'orbits':>8}{'classes':>9}"
          f"{'resonance-form orbits':>23}{'cls/orbits':>11}")
    for s in [16, 32, 64]:
        p, e = worst_prime(s)
        norb, ncls, nres = classes_at(p, s)
        print(f"{s:>5}{p:>8}{e:>10}{norb:>8}{ncls:>9}{nres:>23}"
              f"{(ncls/norb if norb else 0):>11.2f}", flush=True)
