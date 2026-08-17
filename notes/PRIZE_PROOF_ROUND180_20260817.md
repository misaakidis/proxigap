# THE PRIZE — ROUND 180: RSD at rank 128 — **not proved**; but the prize needs a *factor-7.18 relaxation at a single point*, and the restricted conjecture is verified true (and thin) at rank 8

**2026-08-17.** Asked to prove the stable-lattice (RSD/Dadush) conjecture at rank 128.

> ## I did not prove it, and I have no proof. It is a named open conjecture — proved through rank 32 in the unimodular case (Kominers, arXiv:2606.01347) and open in general — and nothing below advances it at rank 128.

What the attempt did produce is worth recording: the prize needs **strictly less** than RSD, by a
quantifiable amount, and the restricted conjecture it actually needs is **true where it can be
checked, but thin**.

## 1. The prize does not need RSD. It needs one number, once, within a factor of 7.18

The residual is `ρ_σ(𝔭∖0) ≤ 6.2147` at `σ = 2.145`, for the single covolume-1 lattice
`𝔭̃ = p^{−1/128}𝔭` (semistable by Theorem 132-A). RSD would give `0.00519854`. Since
`Θ = 1 + ρ`:

| | `Θ_{𝔭̃}(t₀)` |
|---|---|
| what RSD would give (`= Θ_{ℤ^{128}}`) | `1.00520` |
| **what the prize actually needs** | **`≤ 7.21470`** |

> ### The sufficient statement is `Θ_{𝔭̃}(t₀) ≤ 7.18 · Θ_{ℤ^{128}}(t₀)` — RSD **at one point**, for **one lattice**, with a **factor-7.18 slack**. The conjecture asserts factor 1, for every `t`, for every stable lattice.

That is three relaxations at once, and it is the correct target to hand an outside reader.

## 2. Verified: the restricted conjecture is true at rank 8 — and thin

Full enumeration of `𝔭 ⊂ ℤ[ζ_16]` (rank 8) over six split primes and six values of `t`
(`experiments/prize_round180_idealRSD_20260817.py`), ratio `Θ_{𝔭̃}(t)/Θ_{ℤ^8}(t)`:

| `p` | `t=0.6` | `0.8` | `1.0` | `1.3` | `1.6` | `2.0` |
|---|---|---|---|---|---|---|
| 10177 | 0.9724 | 0.9378 | 0.9230 | 0.9396 | 0.9659 | **0.9872** |
| 10273 | 0.9334 | 0.8351 | **0.7941** | 0.8473 | 0.9206 | 0.9734 |
| 10321 | 0.9432 | 0.8650 | 0.8329 | 0.8741 | 0.9326 | 0.9765 |

(all six primes `OK`; ratios `0.794–0.987`.)

Two readings, and they pull in opposite directions:

- **IDEAL-RSD holds** at every point tested — the cyclotomic ideal lattice really does sit below
  the `ℤ^h` maximiser, consistent with R179's measurement that its minimum is *larger* than a
  random lattice's.
- **The margin is thin**: `1.0127×` at `t = 2.0`. The ideal lattice is *nearly* extremal. So a
  proof of the conjecture itself would have to be nearly sharp — the structure that makes these
  lattices tractable (semistability, Galois symmetry) also pushes them close to the boundary.

**The two facts are compatible and both matter.** The *conjecture* is tight (hard to prove); the
*application* has a factor 7.18 of room (a lossy proof would suffice). Those are different
quantities and should not be conflated.

## 3. Why the relaxation does not rescue the existing tool

The proved reverse-Minkowski theorem gives `η*(L) ≤ 10(log n + 2) = 68.52` where `η* ≲ 1.85` is
needed; the truth for `ℤ^{128}` is `1.243`. Because the smoothing ratio is **raised to the rank**,
that gap becomes `128·log₂(68.52/1.85) ≈ 667` bits — the best proved bound on the residual is
`2^{333}` against a target of `6.2147`.

> A factor-7.18 relaxation is worth `2.8` bits against a **330-bit** deficit. **The relaxation is
> real but irrelevant to the tool we have.** It only helps a method that already lands within a
> small factor of the truth — which is to say, it helps only a proof of the conjecture, or of its
> ideal-lattice case.

## 4. The one route that is not obviously hopeless

Not RSD in general, but **RSD restricted to cyclotomic ideal lattices**. These are far from
generic stable lattices: rank-1 `ℤ[ζ]`-modules, with a free order-`2h` isometry group (R173-A
step 6), semistable by Bost/Coulangeon (132-A), and their theta functions are Hecke-type rather
than arbitrary. Extremality of cyclotomic ideal lattices is a *studied* subject — Coulangeon
(arXiv:2206.00331), whose §6 the campaign already relies on for 132-A, is exactly the right
literature. **The question to ask that literature is: is `Θ_I(t) ≤ Θ_{ℤ^n}(t)` known for ideal
lattices of `ℚ(ζ_{2^k})`?** If it is known, or provable by the perfection/eutaxy machinery, the
prize's given-field residual closes without touching the general conjecture.

That is a literature question, not a theorem, and I have not resolved it here.

## 5. Verdict

| | status |
|---|---|
| RSD at rank 128 | **NOT PROVED** — open, and untouched by this round |
| what the prize needs | `Θ_{𝔭̃}(t₀) ≤ 7.18·Θ_{ℤ^{128}}(t₀)` — weaker, and now stated exactly |
| IDEAL-RSD at rank 8 | **verified true**, six primes × six `t`, margin as thin as `1.0127×` |
| gap to close | 330 bits with the current tool; the relaxation buys 2.8 of them |

## Fences

§1's arithmetic is exact given the campaign's `6.2147` and `0.00519854` (R132). §2 is rank **8**,
six primes, six `t` values, by full enumeration in a box that dominates the theta tail at these
`t` — it is a verification of a restricted conjecture at a rank sixteen times smaller than the
prize's, and it **proves nothing at rank 128**. §3's numbers are R132/R134's. §4 names a
literature question and does not answer it. **No bound moved. RSD is not proved. The prize is not
proved.**
