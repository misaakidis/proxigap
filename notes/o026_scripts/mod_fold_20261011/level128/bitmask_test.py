"""Is the lift-free u of the W = 72 / 80 equality bands (and the octagon size b) a bitmask law: u = 4 + 8 sum 2^i beta_i with each beta_i
an F_2-affine (or quadratic) function of the log-coordinate digits of the singles?  Prints True/False per bit and feature set."""
import itertools
import pickle
import sys
import numpy as np


def rank(M):
    M = M.copy() % 2
    r = 0
    for c in range(M.shape[1]):
        piv = [i for i in range(r, M.shape[0]) if M[i, c]]
        if not piv:
            continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
    return r


def affine_ok(X, y):
    A = np.concatenate([X, np.ones((len(X), 1), dtype=np.uint8)], axis=1)
    return rank(A) == rank(np.concatenate([A, y[:, None]], axis=1))


if __name__ == "__main__":
    for a in (3, 4):
        out = pickle.load(open(f"quad_log128_{a}.pkl", "rb"))
        W = 64 + 2 ** a
        data = []
        for (t, sg), (sk, prof, cs2) in out.items():
            if sk != W - 4 or prof[0] != "free":
                continue
            s = sorted(e % 16 for e in sg)
            lin = [t >> 2 & 1] + [(e >> j) & 1 for e in s for j in range(4)]
            # symmetric features: elementary symmetric functions of the digit columns
            sym = [t >> 2 & 1]
            for j in range(4):
                col = [(e >> j) & 1 for e in s]
                sym += [sum(col) & 1, (col[0] & col[1]) ^ (col[0] & col[2]) ^ (col[1] & col[2]), col[0] & col[1] & col[2]]
            quad = lin + [x & y for x, y in itertools.combinations(lin, 2)]
            data.append((lin, sym, quad, (prof[1] - 4) // 8))
        print(f"W = {W}: {len(data)} lift-free equality orbits, beta values {sorted(set(d[3] for d in data))}")
        for name, i in (("linear digits", 0), ("symmetric digit columns", 1), ("quadratic digits", 2)):
            X = np.array([d[i] for d in data], dtype=np.uint8)
            res = []
            for bt in range(3):
                y = np.array([(d[3] >> bt) & 1 for d in data], dtype=np.uint8)
                res.append(affine_ok(X, y))
            print("   ", name, "beta bits 0,1,2 affine:", res)
