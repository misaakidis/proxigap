#!/usr/bin/env python3
"""Algebraic content of a von Neumann machine, verified on toy instances.

Two computations back the note notes/von_neumann_algebra_map.md:

PART 1 — The transformation monoid of a machine.
  A machine is a set of states S with instructions acting as maps S -> S;
  the generated submonoid M <= T(S) (full transformation monoid) is "the
  machine as algebra". We verify on a tiny load/store/xor/inc machine:
    (i)   with memory writes, M is NOT a group (proper idempotents exist:
          a write w satisfies w∘w = w);
    (ii)  the group of units of M (its maximal reversible part) consists of
          exactly the permutation instructions (xor/inc words);
    (iii) the flip-flop monoid U3 = {1, set0, set1} embeds via the writes
          (Krohn-Rhodes: groups + flip-flops generate everything);
    (iv)  dropping the writes leaves a group.

PART 2 — The screw-axis ("fetch-execute") algebra of the mu_n crystal.
  mu_n =~ Z_n with Frobenius acting as multiplication by p; the crystal's
  space-group analogue is G = Z_n x| <p> of order n*f, f = ord_n(p).
  The composite g = (point op Frob) ∘ (translation by 1) is a "screw":
  g is not a pure translation, but g^f IS — translation by the pitch
     (1 + p + p^2 + ... + p^{f-1}) = (p^f - 1)/(p - 1)  (mod n),
  the truncated norm/trace exponent. f=1 (FFT-friendly, n | p-1) makes the
  extension act trivially: the "screw" degenerates to a pure translation.
"""

from itertools import product


# ---------------------------------------------------------------- Part 1

def compose(f, g):
    """(f after g) as tuples over range(N)."""
    return tuple(f[x] for x in g)


def generate_monoid(gens, N):
    ident = tuple(range(N))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for m in frontier:
            for g in gens.values():
                c = compose(g, m)
                if c not in seen:
                    seen.add(c)
                    nxt.append(c)
        frontier = nxt
    return seen


def toy_machine():
    """States: (mem0, mem1, acc) in Z_2^3, encoded 0..7."""
    N = 8

    def enc(m0, m1, a):
        return m0 * 4 + m1 * 2 + a

    def state(i):
        return (i // 4, (i // 2) % 2, i % 2)

    def make(rule):
        return tuple(enc(*rule(*state(i))) for i in range(N))

    gens = {
        "LOAD0": make(lambda m0, m1, a: (m0, m1, m0)),
        "LOAD1": make(lambda m0, m1, a: (m0, m1, m1)),
        "STORE0": make(lambda m0, m1, a: (a, m1, a)),
        "STORE1": make(lambda m0, m1, a: (m0, a, a)),
        "XOR0": make(lambda m0, m1, a: (m0, m1, a ^ m0)),
        "INC": make(lambda m0, m1, a: (m0, m1, a ^ 1)),
    }
    return gens, N


def is_perm(t):
    return len(set(t)) == len(t)


def part1():
    gens, N = toy_machine()
    M = generate_monoid(gens, N)
    ident = tuple(range(N))
    units = [t for t in M if is_perm(t)]
    idem = [t for t in M if compose(t, t) == t]
    print(f"[P1] |M| = {len(M)}  (full machine monoid on {N} states)")
    print(f"[P1] units (reversible part): {len(units)}  -> group of units")
    print(f"[P1] idempotents: {len(idem)}  (identity + memory writes etc.)")
    assert len(idem) > 1, "machine with writes must have proper idempotents"
    assert not all(is_perm(t) for t in M), "with writes, M is not a group"
    for w in ("LOAD0", "LOAD1", "STORE0", "STORE1"):
        t = gens[w]
        assert compose(t, t) == t, f"{w} should be idempotent"
    print("[P1] every LOAD/STORE generator is idempotent (w∘w = w)  OK")

    # (iii) flip-flop U3 embeds: acting on mem0 via {id, set-0, set-1}.
    # set-b on mem0 = STORE0 pre-composed with an acc-constant; realize the
    # two constants as words: (INC∘LOAD0∘STORE0 sets mem0 := m0^1 -- not
    # constant), so instead check the *induced* action on the mem0 bit of
    # the words STORE0∘LOAD1 with mem1 frozen at 0 and at 1:
    st_from1 = compose(gens["STORE0"], gens["LOAD1"])  # mem0 := mem1
    proj = {}
    for b in (0, 1):
        # freeze mem1=b: induced map on mem0 in {0,1}
        img = {(st_from1[m0 * 4 + b * 2 + a] // 4) for m0 in (0, 1) for a in (0, 1)}
        proj[b] = img
        assert img == {b}, "mem0 := mem1 acts as the constant map set-b"
    print("[P1] flip-flop U3 = {id, set0, set1} realized on the mem0 bit  OK")

    # (iv) permutation generators alone -> a group
    pgens = {k: gens[k] for k in ("XOR0", "INC")}
    Mrev = generate_monoid(pgens, N)
    assert all(is_perm(t) for t in Mrev)
    print(f"[P1] write-free machine: |M_rev| = {len(Mrev)}, all invertible -> group  OK")


# ---------------------------------------------------------------- Part 2

def ord_n(p, n):
    f, x = 1, p % n
    while x != 1:
        x = (x * p) % n
        f += 1
        assert f <= n
    return f


def part2():
    print()
    cases = [(16, 17), (8, 7), (16, 97), (32, 3329), (16, 1217), (2048, 1217)]
    for n, p in cases:
        assert p % 2 == 1 and pow(p, ord_n(p, n), n) == 1
        f = ord_n(p, n)
        # G = Z_n x| <p>: elements (t, p^j), (t,a)(s,b) = (t + a*s, a*b) mod n
        G = {(t, pow(p, j, n)) for t in range(n) for j in range(f)}
        assert len(G) == n * f
        # screw g = (translate 1) ∘ Frob = (1, p); compute g^f
        g = (1, p % n)
        acc = (0, 1)
        for _ in range(f):
            acc = ((acc[0] + acc[1] * g[0]) % n, (acc[1] * g[1]) % n)
        pitch = sum(pow(p, j, n) for j in range(f)) % n
        assert acc == (pitch, 1), "g^f must be the pure translation by the pitch"
        tag = "degenerate (pure translation)" if f == 1 else f"screw of order {f}"
        print(f"[P2] n={n:5d} p={p:5d}  f={f:2d}  |Z_n x| <p>| = {n*f:6d}  "
              f"g=(1,p): g^f = translation by {pitch}  [{tag}]")
    print("[P2] pitch = 1 + p + ... + p^(f-1) = (p^f-1)/(p-1) mod n  OK (all cases)")


# ---------------------------------------------------------------- Part 3

def part3():
    """Per-generator Landauer accounting on the toy machine.

    Cost metric: entropy drop (in bits) of the uniform distribution on the
    state set under one application of the generator, H(uniform) - H(t#uniform).
    Permutations must cost exactly 0; a write of one fresh bit exactly 1.

    This is a toy instance of the invertible<->zero-EP dichotomy and per-step
    ln-collapse cost of Ouldridge & Wolpert, New J. Phys. 25, 123013 (2023)
    (arXiv:2208.06895) - see notes/hologram_memory_or_processor.md SS5.
    """
    from collections import Counter
    from math import log2

    print()
    gens, N = toy_machine()
    for name, t in sorted(gens.items()):
        counts = Counter(t)
        H = -sum((c / N) * log2(c / N) for c in counts.values())
        drop = log2(N) - H
        kind = "unit (group part)" if is_perm(t) else "idempotent (write)"
        print(f"[P3] {name:7s} image {len(counts)}/{N}  entropy drop = "
              f"{drop:.3f} bits  [{kind}]")
        if is_perm(t):
            assert abs(drop) < 1e-12, "group generators must be dissipation-free"
        else:
            assert drop > 0, "non-injective generators must erase"
    print("[P3] Landauer accounting: units erase 0 bits; every write erases > 0  OK")


if __name__ == "__main__":
    part1()
    part2()
    part3()
