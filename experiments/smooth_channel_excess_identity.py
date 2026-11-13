#!/usr/bin/env python3
"""Exact check of the excess identity in section 15 of
notes/SMOOTH_CHANNEL_CHAIN_RULE_20261113.md.

For every pair-free T at N=8 and N=16, and every k, the subset-sum
excess Delta equals (1/2)(||F||^2 + ||G||^2), with F and G the parity
forms of the children's convolutions.

Runtime: a few seconds.
"""
import itertools
from collections import Counter


def counts(elems, M):
    by = {}
    for k in range(len(elems) + 1):
        cnt = Counter()
        if k == 0:
            cnt[0] = 1
        else:
            for subset in itertools.combinations(elems, k):
                cnt[sum(subset) % M] += 1
        by[k] = cnt
    return by


def conv(f, g, M):
    out = Counter()
    for x, vx in f.items():
        for y, vy in g.items():
            out[(x + y) % M] += vx * vy
    return out


def odd_part(p, M):
    a = M // 2
    return {h: p.get(h, 0) - p.get((h + a) % M, 0) for h in range(M)}


def delta(N, T, k):
    M = N // 2
    cnt = Counter(sum(S) % N for S in itertools.combinations(T, k))
    same = sum(v * v for v in cnt.values())
    anti = sum(cnt[s] * cnt[(s + M) % N] for s in range(N))
    return same - anti


def squares(N, ev, od, k):
    M = N // 2
    cA, cC = counts(ev, M), counts(od, M)
    ps = {}
    for i in range(k + 1):
        if k - i > len(ev) or i > len(od) or k - i < 0:
            ps[i] = Counter()
        else:
            ps[i] = conv(cA[k - i], cC[i], M)
    total = 0
    for parity in (0, 1):
        acc = 0
        for h in range(M):
            s = 0
            alpha = 0
            i = parity
            while i <= k:
                s += odd_part(ps[i], M)[(h - alpha) % M]
                alpha += 1
                i += 2
            acc += s * s
        total += acc
    return total // 2


def check(N):
    M = N // 2
    sets = 0
    for choices in itertools.product((0, 1, 2), repeat=M):
        T = [v + (M if s == 2 else 0) for v, s in enumerate(choices) if s]
        if not T:
            continue
        ev = [t // 2 for t in T if t % 2 == 0]
        od = [(t - 1) // 2 for t in T if t % 2 == 1]
        sets += 1
        for k in range(1, len(T) + 1):
            if squares(N, ev, od, k) != delta(N, T, k):
                return sets, (sorted(T), k)
    return sets, None


def main():
    for N, expect in ((8, 80), (16, 6560)):
        sets, bad = check(N)
        assert sets == expect, (N, sets)
        assert bad is None, bad
        print(f"N={N}: excess identity holds for {sets} nonempty pair-free sets")
    print("PASS")


if __name__ == "__main__":
    main()
