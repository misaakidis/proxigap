"""Route 1: is the char-0 excess SPORADIC or GENERIC near the prize point?

R_3(F_p) >= R_3(C) always (route1_char0_excess.py).  For FIXED s, equality holds
for all but finitely many p -- but the exceptional set grows with s, because
there are ~s^6 candidate pairs (a,b) each contributing prime divisors.  The
question that matters is whether the prize point p ~ s^2 sits inside or outside
that set.

This measures the fraction of exceptional primes as a function of p/s^2.

RESULT (see notes/route1_character_attack.md Sec 4): the excess is NOT sporadic
at the prize point.  It thins out only for p >> s^2.  An earlier reading of this
work called it "sporadic"; that was an artifact of sampling primes far above s^2.
"""

from experiments.route1_char0_excess import R3, primes_for


def char0(s, hi=40):
    """Best available R_3(C): min over primes spread well above s^2."""
    return min(R3(q, s) for q in primes_for(s, hi * s * s, 12))


def band(s, lo_mult, n=18):
    v0 = char0(s)
    ps = primes_for(s, int(lo_mult * s * s), n)
    exc = [R3(p, s) - v0 for p in ps]
    ne = sum(1 for e in exc if e > 0)
    return ne / len(exc), max(exc) / s ** 3, ps[0] / s ** 2, ps[-1] / s ** 2


if __name__ == "__main__":
    print("fraction of exceptional primes, by band of p/s^2")
    print(f"{'s':>4}", end="")
    bands = [(0.2, "p~0.2s²"), (1.0, "p~s² PRIZE"), (4.0, "p~4s²"), (20.0, "p~20s²")]
    for _, lab in bands:
        print(f"{lab:>14}", end="")
    print()
    for s in [16, 24, 32, 40, 48, 56, 72]:
        print(f"{s:>4}", end="")
        for lo, _ in bands:
            f, mx, a, b = band(s, lo)
            print(f"{f:>7.2f}/{mx:>6.3f}", end="")
        print()
    print("\n  each cell: fraction exceptional / max(excess)/s^3")
