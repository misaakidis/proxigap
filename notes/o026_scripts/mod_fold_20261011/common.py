import itertools, sys
sys.path.insert(0, '/home/marios/source/proxigap/experiments')
from o026gi_coset_law import Cyc
from o026kj_rotation_pencil import energy, skeleton

n, N2, M = 64, 128, 6
orient = lambda k, kp: (((k + kp + 2) % N2) >> M) & 1
v2 = lambda x: (x & -x).bit_length() - 1 if x else 10**9


def supsums(vec):
    """s_k = sum_{e superset k} c_e (bits 0..5); G = sum_k (-1)^|k| s_k B_k, B_k = prod_{i in k} (1 - zeta^(2^i))."""
    s = list(vec)
    for i in range(6):
        b = 1 << i
        for k in range(64):
            if not k & b:
                s[k] += s[k | b]
    return s


def val(vec):
    s = supsums(vec)
    best = None
    for k, x in enumerate(s):
        if x:
            vv = k + n * v2(x)
            best = vv if best is None or vv < best else best
    return best


def digits(vec, V):
    """parity pattern of s_k / 2^t at turn t = V // n for k in [0, 64): which positions are odd at that turn."""
    t = V // n
    s = supsums(vec)
    return [((x >> t) & 1) if x % (1 << t) == 0 else None for x in s]


def octagon_parts(cs):
    c0 = min(c for c in cs if all((c + 16 * j) % n in cs for j in range(4)))
    A = (c0, (c0 + 32) % n)
    B = ((c0 + 16) % n, (c0 + 48) % n)
    free = [c for c in cs if c not in A + B]
    return c0, A, B, free
