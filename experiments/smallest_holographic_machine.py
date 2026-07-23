#!/usr/bin/env python3
"""The smallest holographic machine: a structurally complete STARK on (n=8, p=17).

Backs notes/smallest_holographic_machine.md. Every organ present, every number
minimal, zero cryptographic security (the point is the anatomy, not the armor):

  field       F_17,  p = 17 = Phi_8(2)  (and 17 + 12*sqrt2 = (1+sqrt2)^4)
  code domain mu_8 = <2> in F_17^x      (the quasicrystal-sibling domain, f = 1)
  trace       mu_4 = <4>, 4 rows        (blowup 2, rate 1/2)
  AIR         one register, x_{t+1} = x_t^2, boundary x_0 = 3   (the fold AS program)
  hologram    LDE of the trace onto mu_8
  quench      SHA-256 Merkle commitments + Fiat-Shamir challenges
  certifier   composition quotient Q = C/Z  +  FRI fold tower 8 -> 4 -> 2 -> 1
  ports       diffraction queries (here: exercised exhaustively, then sampled)

Honest soundness line: at rate 1/2 a single query catches a cheat with
probability ~1/2; the 4-bit field makes Fiat-Shamir grindable in microseconds.
This is the hydrogen atom of holographic machines - complete, not trustworthy.
"""

import hashlib

P = 17
G8 = 2                      # generator of mu_8
MU8 = [pow(G8, j, P) for j in range(8)]          # [1,2,4,8,16,15,13,9]
G4 = 4                      # generator of mu_4 = squares in mu_8
MU4 = [pow(G4, j, P) for j in range(4)]          # [1,4,16,13]


def inv(a):
    return pow(a, P - 2, P)


# ---------------------------------------------------------------- polynomials

def poly_eval(c, x):
    acc = 0
    for a in reversed(c):
        acc = (acc * x + a) % P
    return acc


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] = (out[i + j] + ai * bj) % P
    return out


def poly_sub(a, b):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P
            for i in range(n)]


def poly_divmod(a, b):
    a = a[:]
    q = [0] * max(1, len(a) - len(b) + 1)
    binv = inv(b[-1])
    for i in range(len(a) - len(b), -1, -1):
        q[i] = (a[i + len(b) - 1] * binv) % P
        for j, bj in enumerate(b):
            a[i + j] = (a[i + j] - q[i] * bj) % P
    return q, a


def interpolate(xs, ys):
    coeffs = [0]
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        li = [1]
        denom = 1
        for j, xj in enumerate(xs):
            if j != i:
                li = poly_mul(li, [(-xj) % P, 1])
                denom = (denom * (xi - xj)) % P
        scale = (yi * inv(denom)) % P
        coeffs = poly_sub(coeffs, [(-scale * c) % P for c in li])
    return coeffs


# ---------------------------------------------------------------- commitments

def H(*parts):
    h = hashlib.sha256()
    for p_ in parts:
        h.update(str(p_).encode())
    return h.hexdigest()


def merkle(leaves):
    layer = [H("leaf", v) for v in leaves]
    tree = [layer]
    while len(layer) > 1:
        layer = [H("node", layer[i], layer[i + 1]) for i in range(0, len(layer), 2)]
        tree.append(layer)
    return tree


def merkle_open(tree, i):
    path = []
    for layer in tree[:-1]:
        path.append(layer[i ^ 1])
        i //= 2
    return path


def merkle_check(root, i, leaf_value, path):
    h = H("leaf", leaf_value)
    for sib in path:
        h = H("node", h, sib) if i % 2 == 0 else H("node", sib, h)
        i //= 2
    return h == root


def fs_challenge(*roots):
    return int(H("challenge", *roots), 16) % P or 1     # nonzero field element


# ---------------------------------------------------------------- the machine

def prove():
    # arithmetic identities the whole construction stands on
    assert 2**4 + 1 == P, "p = Phi_8(2)"
    a, b = 1, 1                                    # (1 + sqrt2)
    for _ in range(3):
        a, b = a + 2 * b, a + b                    # multiply by (1+sqrt2)... no:
    # redo cleanly: (a+b*sqrt2)*(1+sqrt2) = (a+2b) + (a+b) sqrt2
    a, b = 1, 1
    for _ in range(3):
        a, b = (a + 2 * b), (a + b)
    assert (a, b) == (17, 12), "(1+sqrt2)^4 = 17 + 12 sqrt2"
    assert a * a - 2 * b * b == 1, "Pell: 17^2 - 2*12^2 = 1"

    # the record M: trace of x -> x^2 from x_0 = 3, on the temporal lattice mu_4
    trace = [3]
    for _ in range(3):
        trace.append(trace[-1] ** 2 % P)
    assert trace == [3, 9, 13, 16]

    # the hologram: LDE of the trace onto mu_8
    f = interpolate(MU4, trace)                    # deg <= 3
    lde = [poly_eval(f, x) for x in MU8]

    # the certifying organ, part 1: composition quotient
    # C(x) = f(g4*x) - f(x)^2 vanishes on the first 3 trace rows;
    # f(g4 x) as a polynomial: coefficient i picks up a factor g4^i
    fg = [(c * pow(G4, i, P)) % P for i, c in enumerate(f)]
    C = poly_sub(fg, poly_mul(f, f))
    Z = [1]
    for r in MU4[:3]:
        Z = poly_mul(Z, [(-r) % P, 1])
    Q, rem = poly_divmod(C, Z)
    assert all(r == 0 for r in rem), "transition constraint divides exactly"
    assert poly_eval(f, 1) == 3, "boundary constraint x_0 = 3"
    q_lde = [poly_eval(Q, x) for x in MU8]

    # the quench: commit hologram and quotient
    t_f, t_q = merkle(lde), merkle(q_lde)
    roots = [t_f[-1][0], t_q[-1][0]]

    # the certifying organ, part 2: FRI fold tower on Q  (8 -> 4 -> 2 -> 1)
    layers, trees = [q_lde], [t_q]
    domain = MU8
    while len(layers[-1]) > 1:
        beta = fs_challenge(*roots)
        cur = layers[-1]
        half = len(cur) // 2
        nxt = []
        for j in range(half):
            x = domain[j]
            fe = (cur[j] + cur[j + half]) * inv(2) % P          # even part at x^2
            fo = (cur[j] - cur[j + half]) * inv(2 * x % P) % P  # odd part at x^2
            nxt.append((fe + beta * fo) % P)
        layers.append(nxt)
        trees.append(merkle(nxt))
        roots.append(trees[-1][-1][0])
        domain = [x * x % P for x in domain[:half]]
    return dict(trace=trace, lde=lde, q_lde=q_lde, layers=layers, trees=trees,
                roots=roots, t_f=t_f)


def verify(proof, query_indices):
    t_f, trees, roots = proof["t_f"], proof["trees"], proof["roots"]
    Z_at = lambda x: (x - 1) * (x - 4) * (x - 16) % P
    ok = True
    for i in query_indices:
        # open f at x and at g4*x (both in mu_8), and Q at x; check Merkle paths
        x = MU8[i]
        i_gx = MU8.index((G4 * x) % P)
        vals = {}
        for (idx, tree, name) in [(i, t_f, "f_x"), (i_gx, t_f, "f_gx"),
                                  (i, trees[0], "q_x")]:
            leaf = (proof["lde"] if tree is t_f else proof["q_lde"])[idx]
            if not merkle_check(tree[-1][0], idx, leaf, merkle_open(tree, idx)):
                return False
            vals[name] = leaf
        # constraint check at the port: C(x) = Q(x) * Z(x)
        if (vals["f_gx"] - vals["f_x"] ** 2) % P != vals["q_x"] * Z_at(x) % P:
            ok = False
        # FRI consistency down the tower
        domain, cur_idx = MU8, i
        for L in range(len(proof["layers"]) - 1):
            beta = fs_challenge(*roots[:2 + L])
            half = len(domain) // 2
            j = cur_idx % half
            xj = domain[j]
            a = proof["layers"][L][j]
            bq = proof["layers"][L][j + half]
            fe = (a + bq) * inv(2) % P
            fo = (a - bq) * inv(2 * xj % P) % P
            if (fe + beta * fo) % P != proof["layers"][L + 1][j]:
                ok = False
            domain, cur_idx = [x * x % P for x in domain[:half]], j
    return ok


def main():
    proof = prove()
    n_field = len(proof["lde"]) + sum(len(l) for l in proof["layers"])
    n_hash = sum(len(t[-1]) for t in [proof["t_f"], *proof["trees"]])
    print(f"[M] p=17=Phi_8(2), mu_8 code domain, mu_4 trace, AIR x->x^2, x0=3")
    print(f"[M] trace {proof['trace']} -> hologram {proof['lde']}")
    print(f"[M] fold tower sizes {[len(l) for l in proof['layers']]}, "
          f"final constant {proof['layers'][-1][0]}")
    assert verify(proof, list(range(8))), "exhaustive diffraction must accept"
    assert verify(proof, [3]), "sampled diffraction accepts"
    tampered = dict(proof)
    tampered["q_lde"] = proof["q_lde"][:]
    tampered["q_lde"][5] = (tampered["q_lde"][5] + 1) % P
    tampered["layers"] = [tampered["q_lde"], *proof["layers"][1:]]
    assert not verify(tampered, list(range(8))), "exhaustive check catches tamper"
    print(f"[M] verified (exhaustive + sampled); tamper caught exhaustively  OK")
    print(f"[M] proof contents: {n_field} field elements (4.09 bits each) + "
          f"{n_hash} committed roots/levels; 2 commitments + 3 fold layers")
    print("[M] honest line: structurally complete, cryptographically toy "
          "(rate 1/2 => ~1/2 soundness per query; 4-bit field; FS grindable).")


if __name__ == "__main__":
    main()
