# Quantum Diamantane isometry: measured on the hydrogen domain

*2026-07-24. Continues `quantum_diamantane.md` §2.1 with a finite check.
Experiment: `experiments/quantum_diamantane_isometry_check.py`. Tags as usual.*

## 0. Verdict

On `(n=8, p=17)`, `μ_8 = ⟨2⟩ ⊂ F_17^×`, for every `w ∈ {1,2,3}` the power-sum map
`E^{(L)}` sending a `w`-sparse support (nonzero values in `F_p^×`) to its first `L`
power sums is:

- **injective at `L = 2w`** — isometry `V` exists; [MEASURED]
- **non-injective at `L = 2w−1` and at `L = w`** — explicit colliding pairs; [MEASURED]

So the existence boundary of the coherent Diamantane isometry is sharp and identical to
the classical Prony / unique-decoding / melting-curve rate on this atom. Opacity at the
isometry point is `L log₂ p / log₂(#M)` ≈ 1.17–1.69 here (tiny `n`, position entropy
still visible); the domain-limited asymptote `≈2` is not yet visible at `n=8`.

## 1. Table [MEASURED]

| w | L | #M | distinct | collisions | injective |
|---|---|---:|---:|---:|:---:|
| 1 | 1 | 128 | 16 | 112 | no |
| 1 | 2 | 128 | 128 | 0 | **yes** |
| 2 | 2 | 7168 | 288 | 6880 | no |
| 2 | 3 | 7168 | 4368 | 2800 | no |
| 2 | 4 | 7168 | 7168 | 0 | **yes** |
| 3 | 3 | 229376 | 4912 | 224464 | no |
| 3 | 5 | 229376 | 224896 | 4480 | no |
| 3 | 6 | 229376 | 229376 | 0 | **yes** |

Edge witness (`w=2`, `L=3=2w−1`):
`M₁ = {(1,5),(13,3)}` and `M₂ = {(2,1),(4,2)}` share syndrome `(10,2,0)`.

`w=4` full census (`L=8`): also injective (`4 587 520` supports, 0 collisions) — at the
MDS edge `n = 2w`.

## 2. Sharpening for quantum C1 — superseded

See `quantum_c1_probe.md` (2026-07-24): exact-linear opacity 2 is [FORCED] by Singleton/kernel
distance; unrestricted flat sparse sources reach `S(ρ)` by reversible enumeration. This
measurement supplies the finite witness that `L=2w` is sharp for injectivity.

## 3. Disposition

- Banks the existence half of `quantum_diamantane.md` §0.1 as [MEASURED] on the hydrogen
  atom; does not prove the general `p>n` case (that remains the MDS unique-decoding
  theorem).
- Feeds the quantum-C1 probe: split “forced for `V`” from “open for Schumacher-class
  compressors.”
