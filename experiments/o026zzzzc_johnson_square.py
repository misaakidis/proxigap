"""The fold squares agreement, so Johnson is the preimage of capacity.

A fibre of x |-> x^2 is clean exactly when both of its points are clean, for an
error set that contains no antipodal pair. The child agreement fraction is the
square of the parent agreement fraction. The rate rho is the square of sqrt(rho),
and sqrt(rho) is the Johnson agreement. One generic fold of the Johnson radius
is capacity, at every rate.

On the Reed-Solomon code of length 2^20 and dimension 2^19 the same count is
integral. Two codewords agree in at most 2^19 - 1 positions. The Johnson
agreement is 741455, which is 307121 errors. Shortening by 207 coordinates
keeps the list at most 2^126 through 13 further errors, and the same budget
does not reach 14.

[P] (1 - delta') = (1 - delta)^2 on a pair-free error set. Johnson is the
    agreement whose square is the rate.
[P] The prize list is bounded through 307134 errors and not, by this budget,
    through 307135.
[D] Thirteen coordinates are a relative 1.24e-5. The open interval from
    Johnson to capacity has no generic-fold certificate.

Runtime under a second.
The prize is not proved.
"""

N = 1 << 20
K = 1 << 19
BUDGET = 1 << 126


def johnson_agreement(n, k):
    cap = k - 1
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid <= n * cap:
            lo = mid + 1
        else:
            hi = mid
    return lo


def list_ok(n, k, removed, agreement):
    """True when shortening `removed` coordinates puts `agreement` under the budget."""
    if removed < 0 or agreement <= removed:
        return False
    length = n - removed
    cap = k - removed - 1
    kept = agreement - removed
    if cap <= 0 or kept <= cap:
        return False
    gap = kept * kept - length * cap
    if gap <= 0:
        return False
    left = length * (kept - cap)
    right = BUDGET * gap
    for i in range(removed):
        left *= n - i
        right *= agreement - i
    return left <= right


def furthest(n, k, base):
    best = (0, 0)
    limit = 0
    for removed in range(0, 420):
        reached = 0
        while reached < 40 and list_ok(n, k, removed, base - (reached + 1)):
            reached += 1
        if reached > best[0]:
            best = (reached, removed)
        limit = removed
    return best, limit


def main():
    for denominator in (2, 4, 8, 16):
        rate = 1 / denominator
        agreement = rate ** 0.5
        child = agreement * agreement
        assert abs(child - rate) < 1e-15
        distance = 1 - agreement
        folded = 1 - (1 - distance) ** 2
        assert abs(folded - (1 - rate)) < 1e-15

    base = johnson_agreement(N, K)
    assert base == 741455
    assert (base - 1) ** 2 <= N * (K - 1) < base * base
    errors = N - base
    assert errors == 307121

    (extra, removed), _ = furthest(N, K, base)
    assert extra == 13 and removed == 207
    assert list_ok(N, K, removed, base - extra)
    assert not any(list_ok(N, K, t, base - 14) for t in range(420))
    assert (extra + errors) == 307134

    print("o026zzzzc ok")
    print(f"Johnson agreement {base}, errors {errors}, plus {extra} at shortening {removed}")
    print("The prize is not proved.")


if __name__ == "__main__":
    main()
