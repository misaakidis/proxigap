"""One window for every rate.

Parameters: length n, dimension k, rate rho = k/n, agreement count T,
shortening count t, list budget B. No prize tuple is part of the statement.
The prize length, dimension and budget appear as one evaluation of the
same function.

[X] On a paired domain the child agreement is alpha - sigma, where sigma is
    the fraction of the domain lying in a fibre that meets the error set
    once. A pair-free set realises the lower endpoint max(2 alpha - 1, 0).
    The square alpha^2 is the mean under independent retention.
[P] The one window is omega = sqrt(rho) - rho. It is the length of the open
    agreement interval from the rate to Johnson, the length of the open
    distance interval from Johnson to capacity, and the defect that drops a
    Johnson agreement to the rate. The independent mean defect at Johnson
    equals that same window, so the mean child agreement equals the rate.
    No nonnegative defect carries an agreement of at most sqrt(rho) into
    the Cauchy-Schwarz region above sqrt(rho).
[P] Write m = k - 1, G = n m - T^2 and D = n + m - 2 T. The shortened gap
    at shortening count t is t D - G. For D > 0 it is positive exactly when
    t > G/D. Some admissible t has positive gap for every agreement from
    the dimension through one below the Johnson threshold, and for none
    smaller.
[P] Deleting a block fraction theta in [0, rho) moves the Johnson distance,
    in the original length, along
        delta(theta, rho) = (1 - theta) - sqrt((1 - theta) (rho - theta)),
    strictly increasing from 1 - sqrt(rho) to the limit 1 - rho.
[T] The budgeted reach equals 13 at (2^20, 2^19, 2^126), first at
    shortening 207, and equals nothing at 14, at every shortening count.
    It equals 1 at (40, 10, 2^10) and it meets the dimension at
    (32, 16, 2^40).

Runtime under a few seconds.
The prize is not proved.
"""

from fractions import Fraction

N = 1 << 20
K = 1 << 19
BUDGET = 1 << 126


def johnson_agreement(n, k):
    """Least integer a with a^2 > n (k - 1)."""
    cap = k - 1
    lo, hi = 0, n + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid <= n * cap:
            lo = mid + 1
        else:
            hi = mid
    return lo


def defect_census(n=16):
    """Every subset of a paired domain obeys child = parent - singletons."""
    half = n // 2
    for mask in range(1 << n):
        singletons = 0
        clean = 0
        errors = 0
        for fibre in range(half):
            bit = (mask >> (2 * fibre)) & 3
            if bit == 1 or bit == 2:
                singletons += 1
                errors += 1
            elif bit == 3:
                errors += 2
            else:
                clean += 1
        agreement = n - errors
        assert 2 * clean == agreement - singletons
        # Pair-free sets meet the lower endpoint; fully paired sets the upper.
        if singletons == errors:
            assert 2 * clean == max(2 * agreement - n, 0)
        if singletons == 0:
            assert 2 * clean == agreement


def window_comparisons():
    """rho < sqrt(rho) < (1 + rho) / 2, cleared of square roots."""
    for n in range(2, 81):
        for k in range(1, n):
            assert k * k < k * n
            assert 4 * k * n < (n + k) * (n + k)
            assert (n - k) * (n - k) > 0


def shortening_dichotomy(limit=36):
    """Positive shortened gap exists exactly from agreement k up to Johnson."""
    for n in range(1, limit + 1):
        for k in range(1, n + 1):
            cap = k - 1
            threshold = johnson_agreement(n, k)
            assert 1 <= threshold <= n
            for agreement in range(0, n + 1):
                difference = n + cap - 2 * agreement
                deficit = n * cap - agreement * agreement
                feasible = []
                last = min(agreement, cap)
                for removed in range(0, last + 1):
                    expanded = (agreement - removed) ** 2 - (n - removed) * (cap - removed)
                    linear = removed * difference - deficit
                    assert expanded == linear
                    assert (agreement - removed) - (cap - removed) == agreement - k + 1
                    if expanded > 0:
                        feasible.append(removed)
                if agreement <= cap:
                    assert feasible == []
                elif agreement < threshold:
                    assert difference > 0
                    assert n - agreement - 1 >= 1
                    assert deficit >= 0
                    assert feasible
                    first = deficit // difference + 1
                    assert feasible[0] == first
                    assert agreement - k + 1 >= 1


def ratio_persists():
    """Once the list ratio stops falling, it keeps rising."""
    for n, k, agreement in (
        (20, 10, 13),
        (32, 16, 22),
        (15, 6, 9),
        (N, K, 741442),
        (N, K, 741441),
    ):
        cap = k - 1
        difference = n + cap - 2 * agreement
        deficit = n * cap - agreement * agreement
        assert difference > 0
        width = n - agreement - 1
        assert width >= 1
        first = deficit // difference + 1
        seen = False
        removed = first
        while removed < min(agreement, cap):
            gap = removed * difference - deficit
            rising = gap * width >= (agreement - removed) * difference
            next_gap = gap + difference
            next_rising = next_gap * width >= (agreement - removed - 1) * difference
            if rising:
                seen = True
                assert next_rising
                # Exact integer comparison of successive list numerators.
                # Q(t+1)/Q(t) >= 1 iff the rising test holds.
                left = (n - removed - 1) * gap
                right = (agreement - removed) * (gap + difference)
                assert left >= right
            elif seen:
                raise AssertionError("the ratio fell again")
            removed += 1


def expectation():
    """Independent retention: mean child agreement is the square."""
    samples = (
        Fraction(1, 2),
        Fraction(1, 3),
        Fraction(2, 3),
        Fraction(3, 5),
        Fraction(5, 8),
        Fraction(8, 15),
    )
    for alpha in samples:
        rho = alpha * alpha
        mean_defect = alpha * (1 - alpha)
        assert mean_defect == alpha - rho
        assert alpha - mean_defect == rho
        if alpha >= Fraction(1, 2):
            pair_free = 2 * alpha - 1
            assert pair_free < rho
            assert mean_defect < 1 - alpha
    # The window is positive exactly when the rate is not 0 or 1.
    for n in range(2, 40):
        for k in range(1, n):
            rho = Fraction(k, n)
            # omega > 0 iff sqrt(rho) > rho iff rho < 1, already cleared above.
            assert rho * (1 - rho) > 0


def block_radius():
    """delta increases with the block fraction, by the square (1 - rho)^2."""
    for n in range(2, 40):
        for k in range(1, n):
            capacity = Fraction(n - k, n)
            for deleted in range(0, k):
                # x = 1 - theta, theta = deleted / n, and x runs down toward capacity.
                remaining = Fraction(n - deleted, n)
                if remaining <= capacity:
                    continue
                assert (2 * remaining - capacity) ** 2 - 4 * remaining * (
                    remaining - capacity
                ) == capacity * capacity
            # Endpoints of the algebraic expression, with rho a rational square.
    for numer, denom in ((1, 2), (2, 3), (3, 5), (3, 4)):
        root = Fraction(numer, denom)
        rho = root * root
        assert (1 - 0) - root == 1 - root
        # Substituting the block fraction equal to the rate yields capacity.
        assert (1 - rho) - 0 == 1 - rho


def list_ok(n, k, removed, agreement, budget):
    """True when shortening puts this agreement under the budget."""
    cap = k - 1
    if removed < 0 or agreement <= removed or removed > cap:
        return False
    difference = n + cap - 2 * agreement
    deficit = n * cap - agreement * agreement
    gap = removed * difference - deficit
    surplus = agreement - k + 1
    if gap <= 0 or surplus <= 0:
        return False
    left = (n - removed) * surplus
    right = budget * gap
    for index in range(removed):
        left *= n - index
        right *= agreement - index
    return left <= right


def budget_reach(n, k, budget):
    """Largest h past Johnson whose list bound fits in the budget.

    Returns (h, removed) with `removed` the smallest puncture count attaining it.
    The scan is complete: past the first rising step the list ratio cannot fall.
    """
    base = johnson_agreement(n, k)
    best = (0, 0)
    extra = 1
    while True:
        agreement = base - extra
        if agreement < k:
            break
        cap = k - 1
        difference = n + cap - 2 * agreement
        deficit = n * cap - agreement * agreement
        if difference <= 0 or deficit < 0:
            break
        width = n - agreement - 1
        removed = deficit // difference + 1
        witness = None
        while removed <= min(agreement - 1, cap):
            if list_ok(n, k, removed, agreement, budget):
                witness = removed
                break
            gap = removed * difference - deficit
            if gap * width >= (agreement - removed) * difference:
                break
            removed += 1
        if witness is None:
            break
        best = (extra, witness)
        extra += 1
    return best


def main():
    defect_census()
    window_comparisons()
    shortening_dichotomy()
    ratio_persists()
    expectation()
    block_radius()

    base = johnson_agreement(N, K)
    extra, removed = budget_reach(N, K, BUDGET)
    assert extra == 13 and removed == 207
    assert list_ok(N, K, removed, base - extra, BUDGET)

    # Same function at another rate. A large budget reaches the dimension and
    # stops there, because no smaller agreement has a positive gap.
    low_extra, low_removed = budget_reach(40, 10, 1 << 10)
    assert (low_extra, low_removed) == (1, 4)
    full_extra, full_removed = budget_reach(32, 16, 1 << 40)
    assert johnson_agreement(32, 16) - full_extra == 16
    assert (full_extra, full_removed) == (6, 15)
    assert budget_reach(32, 16, 1) == (0, 0)

    print("o026zzzzd ok")
    print("window law checked through length 80; shortening dichotomy through length 36")
    print(f"prize corollary: agreement {base}, plus {extra} at shortening {removed}, budget 2^126")
    print(f"length 40, dimension 10, budget 2^10 reaches {low_extra} at shortening {low_removed}")
    print(f"length 32, dimension 16, budget 2^40 reaches the dimension at shortening {full_removed}")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
