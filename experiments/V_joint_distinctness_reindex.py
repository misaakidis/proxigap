#!/usr/bin/env python3
"""Attack on joint 2^κ distinctness of [2]_* G_J pieces via reindexing.

Banked identity (V_minus1):  F_j^{[-1]} ≅ F_{-j} ⊗ L'  (L' = (det F_{-j})^{-1}).
Hence each signed tensor piece
    H_{J,ε} = ⊗_i F_{j_i}^{ε_i}
is twist-equivalent to the unsigned tensor G_{ε·J} = ⊗_i F_{ε_i j_i}.

Hoped reduction: algebraic joint distinctness of the 2^κ pieces of one J
reduces to finitely many multiset comparisons of {ε_i j_i} (A0-type index
checks) + banked GKR/I3.

This script:
  (1) verifies the reindexing at the TRACE level (κ=1): Tr(F_j^{[-1]}) matches
      Tr(F_{-j} ⊗ L') up to the explicit weight-0 scalar from the reflection id;
  (2) for κ=2, measures correlations C(ε,ε') among the 4 signed pieces, comparing
      GENERIC J (all |j_i| distinct, no sign-collision) vs COLLIDING J
      (sign-flip preserves the multiset) — decisive for the combinatorial criterion;
  (3) records that even when all 4 pieces are Weil-distinct, this does NOT
      produce coset-mixing cancellation (Layer 2) — so the algebraic reduction
      does not close the joint half of the loss-free descent.
"""

from __future__ import annotations

import itertools
import numpy as np


def primitive_root(p: int) -> int:
    fac, m, q = [], p - 1, 2
    while q * q <= m:
        if m % q == 0:
            fac.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(f"no primitive root for p={p}")


class Fam:
    def __init__(self, p: int, d: int):
        assert (p - 1) % d == 0
        self.p, self.d, self.s = p, d, (p - 1) // d
        g = primitive_root(p)
        self.ind = np.zeros(p, dtype=np.int64)
        x = 1
        for k in range(p - 1):
            self.ind[x] = k
            x = x * g % p
        a = np.arange(1, p)
        self.a = a
        self.psi_a = np.exp(2j * np.pi * a / p)
        t = np.arange(p)
        self.E2 = np.exp(2j * np.pi * np.outer(t, (a * a) % p) / p)
        self.cache: dict[int, np.ndarray] = {}

    def T(self, j: int) -> np.ndarray:
        j %= self.d
        if j not in self.cache:
            rho = np.exp(2j * np.pi * j * self.ind[self.a] / self.d)
            self.cache[j] = self.E2 @ (rho * self.psi_a)
        return self.cache[j]

    def K_d(self, c: int, v: np.ndarray) -> np.ndarray:
        """Order-d Kummer character rho^c on F_p^x; 0 at 0."""
        v = np.asarray(v) % self.p
        out = np.zeros(v.shape, dtype=complex)
        nz = v != 0
        out[nz] = np.exp(2j * np.pi * (c % self.d) * self.ind[v[nz]] / self.d)
        return out

def reflection_scalar(F: Fam, j: int) -> complex:
    """From V_minus1: conj(T_j)(-t) = rho^{-j}(-1) * T_{-j}(t)."""
    return np.exp(-2j * np.pi * j * F.ind[F.p - 1] / F.d)  # rho^{-j}(-1); -1 = p-1


def check_reindex_kappa1(F: Fam, j: int) -> float:
    """Compare [−1]^* D F_j  vs  F_{-j} at traces, via the reflection identity.

    Reflection gives conj(T_j)(-t) = rho^{-j}(-1) T_{-j}(t), i.e.
    Tr([−1]^* D F_j)(t) = rho^{-j}(-1) T_{-j}(t)  (weight-0).
    The dual step F_j^{[-1]} ≅ D F_{-j} ≅ F_{-j} ⊗ L' then predicts
    Tr(F_j^{[-1]})(t) = T_{-j}(t) * chi_{L'}(t), with L' = L_{rho^{2j}} ⊗ W^{-1}.
    We check the reflection identity (the load-bearing half) to machine precision,
    and the L'-twist form of the dual by matching |Tr| (rank-1 twist preserves |Tr|).
    """
    t = np.arange(F.p)
    Tj = F.T(j)
    # Tr([−1]^* D F_j)(t) = conj(T_j)(-t)
    T_m1D = np.conj(Tj[(-t) % F.p])
    pred = reflection_scalar(F, j) * F.T((-j) % F.d)
    err_refl = float(np.max(np.abs(T_m1D[1:] - pred[1:])))

    # |Tr(F_j^{[-1]})| = |Tr(F_{-j})| under the L' twist (same modulus)
    # F_j^{[-1]} = [−1]^* F_j, so Tr = T_j(-t)  (no dual). Check |T_j(-t)| vs |T_{-j}(t)|.
    T_m1 = Tj[(-t) % F.p]
    err_abs = float(np.max(np.abs(np.abs(T_m1[1:]) - np.abs(F.T((-j) % F.d)[1:]))))
    return max(err_refl, err_abs)


def multiset(js: tuple[int, ...], d: int) -> tuple[int, ...]:
    return tuple(sorted(j % d for j in js))


def sign_flip_collides(J: tuple[int, ...], eps: tuple[int, ...], eps2: tuple[int, ...], d: int) -> bool:
    m1 = multiset(tuple(e * j for e, j in zip(eps, J)), d)
    m2 = multiset(tuple(e * j for e, j in zip(eps2, J)), d)
    return m1 == m2


def corr_kappa2(F: Fam, J: tuple[int, int], eps: tuple[int, int], eps2: tuple[int, int]) -> float:
    """|Σ_{t≠0} T_{ε1 j1} T_{ε2 j2} conj(T_{ε1' j1} T_{ε2' j2})|."""
    a = (eps[0] * J[0]) % F.d
    b = (eps[1] * J[1]) % F.d
    c = (eps2[0] * J[0]) % F.d
    e = (eps2[1] * J[1]) % F.d
    prod = F.T(a) * F.T(b) * np.conj(F.T(c) * F.T(e))
    return float(np.abs(prod[1:].sum()))


def classify_J(J: tuple[int, ...], d: int) -> str:
    """generic / colliding / has_zero / self_conj."""
    if any(j % d == 0 for j in J):
        return "has_zero"
    if any(2 * (j % d) % d == 0 for j in J):  # j ≡ d/2 when d even
        # only flag if some j = d/2
        if d % 2 == 0 and any(j % d == d // 2 for j in J):
            return "self_conj"
    # colliding if some nontrivial sign pattern preserves multiset
    signs = list(itertools.product([-1, 1], repeat=len(J)))
    base = signs[0]
    for eps in signs[1:]:
        if sign_flip_collides(J, base, eps, d):
            # also catch collisions between other pairs
            pass
    for e1, e2 in itertools.combinations(signs, 2):
        if sign_flip_collides(J, e1, e2, d):
            return "colliding"
    # repeated absolute values
    abs_ids = sorted(min(j % d, (-j) % d) for j in J)
    if len(set(abs_ids)) < len(J):
        return "colliding"
    return "generic"


def run_case(p: int, d: int) -> dict:
    F = Fam(p, d)
    # (1) reindex / reflection check
    refl_err = 0.0
    for j in range(1, d):
        if d % 2 == 0 and j == d // 2:
            continue
        refl_err = max(refl_err, check_reindex_kappa1(F, j))

    # (2) κ=2 correlations for a generic and a colliding J
    # pick generic: (1,2) if d>=3 and 1+2 !=0, 1!=2, etc.
    candidates = [(1, 2), (1, 3), (2, 3), (1, 4)]
    generic_J = colliding_J = None
    for J in candidates:
        if max(J) >= d:
            continue
        kind = classify_J(J, d)
        if kind == "generic" and generic_J is None:
            generic_J = J
        if kind == "colliding" and colliding_J is None:
            colliding_J = J
    # force a colliding example: J = (1, d-1) = (1,-1) — flipping both signs
    # gives (-1,1) = same multiset; flipping first only gives (-1,-1)≠(1,-1) wait
    # multiset {1,-1}; flip first: {-1,-1}; flip both: {-1,1}={1,-1} SAME
    if d >= 3:
        colliding_J = (1, d - 1)

    signs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    diag_scale = p * (p - 1)  # rough single-sheaf diagonal; tensor diag is larger

    def table_for(J):
        rows = []
        diag = corr_kappa2(F, J, (1, 1), (1, 1))
        for e1, e2 in itertools.combinations_with_replacement(signs, 2):
            if e1 == e2 and e1 != (1, 1):
                # also record other diagonals
                pass
            C = corr_kappa2(F, J, e1, e2)
            coll = sign_flip_collides(J, e1, e2, d)
            rows.append(
                {
                    "e1": e1,
                    "e2": e2,
                    "C": C,
                    "C/diag": C / diag if diag else float("nan"),
                    "C/p2": C / (p * p),
                    "C/p15": C / (p ** 1.5),
                    "multiset_collide": coll,
                    "same_eps": e1 == e2,
                }
            )
        # full 4×4 including all diagonals
        full = []
        for e1 in signs:
            for e2 in signs:
                C = corr_kappa2(F, J, e1, e2)
                full.append(
                    {
                        "e1": e1,
                        "e2": e2,
                        "C": C,
                        "C/diag00": C / diag if diag else float("nan"),
                        "multiset_collide": sign_flip_collides(J, e1, e2, d),
                        "same_eps": e1 == e2,
                    }
                )
        return diag, full

    out = {
        "p": p,
        "d": d,
        "refl_err": refl_err,
        "generic_J": generic_J,
        "colliding_J": colliding_J,
    }
    if generic_J is not None:
        diag_g, full_g = table_for(generic_J)
        off_g = [r for r in full_g if not r["same_eps"]]
        on_g = [r for r in full_g if r["same_eps"]]
        out["generic"] = {
            "diag": diag_g,
            "max_off_over_diag": max(r["C/diag00"] for r in off_g),
            "min_on_over_diag": min(r["C/diag00"] for r in on_g),
            "max_off_p15": max(r["C"] for r in off_g) / (p ** 1.5),
            "any_off_multiset_collide": any(r["multiset_collide"] for r in off_g),
        }
    if colliding_J is not None:
        diag_c, full_c = table_for(colliding_J)
        # off-sign but multiset-collide should be ~ diagonal
        collide_off = [r for r in full_c if (not r["same_eps"]) and r["multiset_collide"]]
        distinct_off = [r for r in full_c if (not r["same_eps"]) and not r["multiset_collide"]]
        out["colliding"] = {
            "diag": diag_c,
            "n_collide_off": len(collide_off),
            "max_collide_off_over_diag": max((r["C/diag00"] for r in collide_off), default=float("nan")),
            "max_distinct_off_over_diag": max((r["C/diag00"] for r in distinct_off), default=float("nan")),
        }
    return out


def main():
    cases = [(41, 8), (73, 8), (97, 16), (113, 8)]
    print("V_joint_distinctness_reindex — algebraic reduction test\n")
    for p, d in cases:
        r = run_case(p, d)
        print(f"=== p={p} d={d} ===")
        print(f"  reflection/reindex max err = {r['refl_err']:.2e}")
        if "generic" in r:
            g = r["generic"]
            print(f"  GENERIC J={r['generic_J']}: max off/diag = {g['max_off_over_diag']:.4f}"
                  f"  (min on/diag = {g['min_on_over_diag']:.4f});"
                  f" multiset_collide on off? {g['any_off_multiset_collide']}")
        if "colliding" in r:
            c = r["colliding"]
            print(f"  COLLIDING J={r['colliding_J']}: n_collide_off={c['n_collide_off']};"
                  f" max collide-off/diag = {c['max_collide_off_over_diag']:.4f};"
                  f" max distinct-off/diag = {c['max_distinct_off_over_diag']:.4f}")
        print()

    print("Verdict keys:")
    print("  • refl_err ~ 0: reindex identity live at traces")
    print("  • GENERIC off/diag << 1: algebraic distinctness of 2^κ pieces holds")
    print("  • COLLIDING collide-off/diag ~ 1: multiset criterion is sharp (not optional)")
    print("  • Algebraic reduction ≠ Layer-2 mixing (coset large sieve still open)")


if __name__ == "__main__":
    main()
