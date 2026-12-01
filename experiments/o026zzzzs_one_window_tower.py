"""One window pays for the whole antipodal tower.

On a domain of 2-power order the antipode pairs the points, and the same
pairing repeats on the quotient. An agreement set breaks into the fully
clean cosets of the depth-t subgroup and one broken layer at each earlier
scale. The layers are disjoint, and the agreement count is

    A_0 = 2^t A_t + sum_{i < t} 2^i s_i.

The sum is the symmetric distance to that coset union. If the agreement
is at most the square root of the rate and the folded agreement is still
at least the rate, the distance is at most the one window sqrt(rate) - rate.
The window is not renewed at the next scale.

[P] The tower identity, the distance, and the one-window bound.
[T] Every subset of the antipodal domains of orders 8 and 16, at rates
    1/2 and 1/4, through every depth.

Runtime under a second.
The prize is not proved.
"""


def tower(mask, order):
    levels = []
    current = mask
    length = order
    while length >= 2:
        half = length // 2
        singletons = 0
        clean = 0
        child = 0
        for representative in range(half):
            left = (current >> representative) & 1
            right = (current >> (representative + half)) & 1
            if left == 0 and right == 0:
                clean += 1
            else:
                if left + right == 1:
                    singletons += 1
                child |= 1 << representative
        levels.append((2 * clean + singletons, singletons, clean))
        current = child
        length = half
    return levels


def nearest(mask, order, block):
    step = order // block
    distance = 0
    for base in range(step):
        inside = 0
        for step_index in range(block):
            point = base + step_index * step
            if ((mask >> point) & 1) == 0:
                inside += 1
        distance += min(inside, block - inside)
    return distance


def check(order, dimension):
    for mask in range(1 << order):
        levels = tower(mask, order)
        agreement = levels[0][0]
        broken = 0
        for depth, (count, singletons, clean) in enumerate(levels):
            assert count == agreement
            assert 2 * clean == count - singletons
            broken += singletons * (1 << depth)
            agreement = clean
            survivor = (1 << (depth + 1)) * agreement
            assert levels[0][0] == survivor + broken
            assert nearest(mask, order, 1 << (depth + 1)) <= broken
            if levels[0][0] ** 2 <= dimension * order and survivor >= dimension:
                assert (broken + dimension) ** 2 <= dimension * order


def main():
    # The four-point picture: one half-hit pair, then the two fibres disagree.
    levels = tower(1 << 3, 4)
    assert levels[0] == (3, 1, 1)
    assert levels[1] == (1, 1, 0)
    for order, dimension in ((8, 4), (8, 2), (16, 8), (16, 4)):
        check(order, dimension)


if __name__ == "__main__":
    main()
