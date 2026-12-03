"""Verify §334's defect-phase law with forced labels at 128 labels.

Rotate two two-defect masks over order-eight subgroups. Check the
selected reflection directly, with and without admissibility filters.
Runtime under a second, standard library only.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from o026zzzzzxa_michell_reflection_green import convolve


def test_defect_phases():
    length, step = 64, 8
    phases = range(0, length, step)
    base_a = {x for x in range(length) if x % step in (1, 2, 3, 4)}
    base_b = {x for x in range(length) if x % step in (0, 1, 2, 3)}
    defect_a, defect_b = {5, 15}, {4, 22}
    holes_a, holes_b = base_a | defect_a, base_b | defect_b
    assert len(holes_a) + len(holes_b) == 68
    origin = 21

    def translate(mask, phase):
        return {(x + phase) % length for x in mask}

    def selector(first, second):
        return (origin + 2 * sum(first) + 2 * sum(second) + len(second)) % length

    def mask_vector(mask):
        return [int(x in mask) for x in range(length)]

    start = selector(holes_a, holes_b)
    assert start == 19
    interaction = convolve(mask_vector(defect_a), mask_vector(defect_b))
    orbit = {(start + phase) % length for phase in phases}
    mean = Fraction(sum(interaction[k] for k in orbit), len(orbit))
    assert mean == Fraction(1, 4)

    for required_a, required_b in (({0}, set()), ({0, 5, 13, 15}, {4, 12, 22})):
        allowed_a = [phase for phase in phases if not translate(holes_a, phase) & required_a]
        allowed_b = [phase for phase in phases if not translate(holes_b, phase) & required_b]
        seen = Counter()
        positive = Fraction(0)
        for first_phase, second_phase in product(allowed_a, allowed_b):
            first, second = translate(holes_a, first_phase), translate(holes_b, second_phase)
            k = selector(first, second)
            relative = (k - first_phase - second_phase) % length
            assert relative == (start + 3 * first_phase + 3 * second_phase) % length
            assert relative in orbit
            selected = sum((k - x) % length in second for x in first)
            invariant = (
                sum((k - x) % length in base_b for x in first)
                + sum((k - x) % length in second for x in base_a)
                - sum((k - x) % length in base_b for x in base_a)
            )
            assert selected - invariant == interaction[relative]
            positive += max(0, selected - invariant - mean)
            seen[relative] += 1

        multiplicity = min(len(allowed_a), len(allowed_b))
        assert max(seen.values()) <= multiplicity
        assert positive <= multiplicity * sum(abs(interaction[k]) for k in orbit)
        if len(allowed_a) == len(allowed_b) == 8:
            assert set(seen.values()) == {8}
        else:
            assert len(allowed_a) == len(allowed_b) == 6
            assert sum(count for k, count in seen.items() if interaction[k]) == 9
            assert positive == Fraction(27, 4)
    print("Forced 128-label slice: 36 phase pairs, 9 hit a defect, positive excess 27/4")


if __name__ == "__main__":
    test_defect_phases()
