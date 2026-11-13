#!/usr/bin/env python3
"""Section 26 audit: exact quadratic-field coefficient split and energy split.
All pair-free sets at N=4,8,16, all coefficient indices; also check the
single-term odd channel when the odd class has size 1 or 2. Stdlib only;
runtime seconds. Finite regression evidence, not a general nonvanishing proof.
"""
from itertools import product
from binary_carry_proof_audit import records, shift
from binary_carry_classical_audit import ring_mul


def main():
    total = sparse = 0
    for N in (4, 8, 16):
        d = N // 2
        for choices in product((0, 1, 2), repeat=d):
            T = tuple(v + (s - 1) * d for v, s in enumerate(choices) if s)
            A = tuple(t // 2 for t in T if t % 2 == 0)
            C = tuple((t - 1) // 2 for t in T if t % 2)
            ea, ec, et = records(A, d), records(C, d), records(T, N)
            for j, value in enumerate(et):
                channels = [[0] * (d // 2) for _ in range(2)]
                for k in range(max(0, j - len(A)), min(j, len(C)) + 1):
                    term = shift(ring_mul(ea[j-k], ec[k]), k // 2)
                    channels[k % 2] = [x+y for x,y in zip(channels[k % 2], term)]
                u, v = channels
                assert value[::2] == u and value[1::2] == v
                assert sum(x*x for x in value) == sum(x*x for x in u+v)
                if 1 <= len(C) <= 2 and 1 <= j <= len(A)+1:
                    assert v == ring_mul(ea[j-1], ec[1])
                    assert any(v)
                    sparse += 1
                total += 1
    print(f'{total} coefficient splits; {sparse} single-term certificates: passed')


if __name__ == '__main__':
    main()
