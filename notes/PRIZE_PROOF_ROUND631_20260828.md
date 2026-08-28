# PRIZE ROUND 631 — **THE RANK QUESTION, SETTLED**: the TIV arena is conductor 256 / **rank 128**, banked four ways and set by the *budget* (`N* = n/(a*−1) = 2A/H`), not the domain — so at the menu row **`L = ½·log₂|F|`**, and the whole per-prime question is **scale-invariant**: the norm certificate can never bite above 32-bit fields, the pigeonhole can never bite at all, and the margin is always `0.2075·log₂|F|` bits. R630 §8's `L = 64` branch is dead. What *does* move is the **rate**: at `ρ = 1/16` the rank is 256 and the heuristic predicts `≈2^{149.8}` TIVs

**2026-08-28. The bookkeeping round R630 §8 asked for, done.** The answer is negative for the
optimistic branch and more informative than either branch: the rank is fixed at 128 by the budget,
the two unconditional thresholds of R630 are *structurally* out of reach rather than quantitatively
short, and the one parameter that actually moves the residue is the rate. Verification:
`experiments/r631_rank.py` (the ledger's own formulas, evaluated). Sources: `CHAIN.md` B126, B135,
B137, B140, B150, B151; `refs/lit/ASSESSMENT.md` §4.

---

## 1. The arena, banked four ways `[ledger]`

| where | statement |
|---|---|
| **B126(ii)** ⟨R523⟩ | `★ = ` base distinctness in `ℤ[ζ_{N*}]`, `N* = n/2^{s*−1} = 2A/H` — **"the budget sets the certificate's dimension, not the domain"**; at the menu `N* = 256`, rank 128; *"three threads (R412 cert, R413 TIV, this collapse) are ONE object"*; Weber input drops to `h⁺(256) = 1`, a theorem (Miller) |
| **B150(iv)** ⟨R547⟩ | every mod-`p`-only vanishing cascades down the tower "to the collapsed base, **conductor `2A/H = 256`, rank 128**"; *"good reduction makes the TIV branch the ENTIRE prime-dependence"* |
| **B151(iii)** ⟨R548⟩ | "all remaining char-0 content lives at **CONDUCTOR 256, mass ≤ 128** — the TIV's arena"; *"char-0 terminals and mod-`p` TIV are the two faces of one injectivity in ONE finite arena"* |
| **B137 ⟨R534⟩, B140 ⟨R537⟩** | both compute at `L = 128` (`"Deployed (L = 128)"`; `"one BKZ run at rank 128"`) |

> ### **The rank is 128 and the conductor is 256.** `N* = n/2^{s*−1}` with `a*−1 = 2^{s*−1}`, i.e. **`N* = n/(a*−1)`**, and `L = φ(N*) = N*/2`. At the menu row `a*−1 = n/\log_2|F|` (B135/R519), so `N* = \log_2|F|` and **`L = ½·\log_2|F|`**.

**R528 §2's "safety rung `N/2 = 64`" is a slip** — it is the rung at which the ring coincides with
SWIFFT's `ℤ[x]/(x^{64}+1)`, chosen for that dictionary, and it contradicts R528's own §5 table
(*"the attack base (12 folds, rank 128)"*) and §1's `L* = 161.5`. **R630 §8 built its optimistic
branch on that slip; the branch is withdrawn.**

## 2. Consequence: the question is scale-invariant `[P]`

With `L = K/2`, `K := log₂|F|`, R630's three criteria evaluate in closed form:

| criterion | condition | at `L = K/2` | bites? |
|---|---|---|---|
| certificate (R630 §3) | `K > (L/2)log₂L` | `K > (K/4)log₂(K/2)` ⟺ `K < 32` | **only below 32-bit fields** |
| pigeonhole (R630 §4) | `K < L` | `K < K/2` | **never** |
| counting heuristic | `L·log₂3 < K` | `0.7925K < K` | **always, by `0.2075K` bits** |

> ### The norm certificate is **structurally** out of reach, not merely 448-vs-256 short: no field above 32 bits can ever be certified by it, at any scale. And the pigeonhole can never bite. The heuristic margin is always `0.2075·log₂|F|` — 53.1 bits at 256 — and the subset-sum density is always `log₂3/2 = 0.7925`.

That last constant is the one B140 quotes (`128\log_23/256 = 0.79 < 0.9408`, the CJLOSS low-density
threshold): **B140's "decided by one BKZ run" is scale-free**, and so is everything else here.
Growing the field buys margin in bits but not in kind, because the rank grows with it.

## 3. Deployed primes at the operative rank `[P]`

| prime | `log₂p` | `v₂(p−1)` | verdict at `L = 128` |
|---|---|---|---|
| BabyBear `2^{31}−2^{27}+1` | 30.9 | 27 | **TIV exists** (pigeonhole) |
| KoalaBear `2^{31}−2^{24}+1` | 31.0 | 24 | **TIV exists** (pigeonhole) |
| Goldilocks `2^{64}−2^{32}+1` | 64.0 | 32 | **TIV exists** (pigeonhole) |
| Stark252 | 251.0 | 192 | open; heuristic margin 48.1 bits |
| BN254 (Fr) | 253.6 | 28 | open; heuristic margin 50.7 bits |
| BLS12-381 (Fr) | 254.9 | 32 | open; heuristic margin 52.0 bits |

(All six have `256 \mid p−1`, so the conductor-256 domain exists in each.)

> ### **Fence, and it is the important one.** A TIV existing does **not** break safety. B150(iv)'s dichotomy says the *failing difference* must be a TIV — not that every TIV is a failing difference. The census difference set is a specific, structured subset of the ternary cube. What the pigeonhole kills for the small primes is the **blanket** certificate ("no ternary vector at all lies in `𝔭`"); the residual question for them is whether a TIV lies in the census difference set, which is strictly smaller.

Still, the reading is clean: **the blanket certificate is available for no deployed prime**, and for
the three small ones it is provably unavailable.

## 4. The rate is the variable that moves the residue `[P from the ledger's a*]`

`N* = n/(a*−1)`, and `a*` moves with the rate (`refs/lit/ASSESSMENT.md` §4, which corrects the
rate-independence of `a* = 4097`):

| rate | `a*` | `N*` | rank `L` | `L` vs `L* = K/log₂3 = 161.5` | heuristic |
|---|---|---|---|---|---|
| `½`, `¼`, `⅛` | 4097 | 256 | **128** | `128 < 161.5` ✓ | empty, margin **53.1 bits** |
| `1/16` | 2049 | 512 | **256** | `256 > 161.5` ✗ | **non-empty, `≈2^{149.8}` TIVs** |

> ### The residue is **not rate-uniform**. It is comfortable at `ρ ≥ ⅛` and heuristically *non-empty* at `ρ = 1/16`, at the same 256-bit field. Lower rate ⟹ smaller `a*` ⟹ larger `N*` ⟹ higher rank ⟹ worse.

*Fence*: ASSESSMENT §4 already marks the `1/16` row as one the explicit spread numeral does not
certify (it certifies `ρ = ½, ¼` only), so this may be outside the claimed menu rather than a defect
inside it. Either way it should be stated, because "the residue is empty" is a menu-row claim and has
been carried loosely.

## 5. Verdict on the rank question

> ### **Settled: rank 128, conductor 256, at the menu row; and the per-prime side cannot be turned into a theorem by the norm route at any field size.** It is what B140 already called it — a **per-instance decision**, in the low-density subset-sum regime (density `0.7925 < 0.9408`) at every scale, i.e. one lattice reduction per named prime.

So the right deliverable on that side is **not a bound but a verifier**: run the reduction once per
deployed prime at rank 128 and publish the outcome. Two honest caveats on what such a run yields:
a found vector is a *proof* that the blanket certificate fails; **a run that finds nothing is strong
evidence, not a certificate of non-existence** (exact `ℓ∞`-SVP at rank 128 is out of reach, and
R630 §6's Door 2 — the `ℓ₂` Gaussian heuristic `10.9` coinciding with the ternary cube's own radius
`11.3`, which is B140(ii)'s smoothing-parameter argument — is why).

## 6. What R630 actually added, honestly `[correction of emphasis]`

Re-reading B137/B140 after settling the arena, three of R630's items were already banked and R630
should not have presented them as new:

- **R630 §6's weight-15 statement** — B137 ⟨R534⟩ already poses the residue as *"does `p` divide the
  norm of some flat-ish ternary vector of **weight `≥ 16`** at rank 128?"*, i.e. the `≤ 15` cut was
  known. R630's contribution there is only the general threshold and its tightness proof.
- **R630 §6 Door 1** (merit factor) — B140's *"Near-miss: exactly flat ternary vectors are
  circulant-Hadamard-type objects, conjecturally nonexistent … the ones that matter are only
  near-flat (`w ≈ 29`)"*. R630 adds the quantitative costing (best known merit factor buys ≈1 unit
  of weight), not the observation.
- **R630 §6 Door 2** (`ℓ₂/ℓ∞`) — B140(ii): `𝔭* ⊇ ℤ^L ⟹ λ₁(𝔭*) ≤ 1 ⟹ η_ε(𝔭) ≳ 1.3 >` the cube's
  per-coordinate spread. Same argument in smoothing-parameter form.

**Genuinely new in R630**, and unaffected: the criterion + Galois-stability (§2), the threshold
`log₂p > (L/2)log₂L` **with its tightness** (§3), the pigeonhole ceiling (§4) and its deployed
consequence (§3 here), the `2^{−37.6}` bad-prime density (§7), and the literature survey (§1).

## 7. Fences

- `[ledger]` §1: quoted from `CHAIN.md` at the line numbers given; `N* = n/(a*−1)` is read off
  `a*−1 = 2^{s*−1}` (B126(ii) + R519's `s* = ⌈13⌉`, `a* = 4097`, `n = 2^{20}`), not independently
  re-derived.
- `[P]` §§2–4: arithmetic in `experiments/r631_rank.py`.
- Not claimed: that a TIV breaks safety (§3's fence); that the `ρ = 1/16` row is inside the certified
  menu (§4's fence); that a BKZ run finding nothing is a certificate (§5).
- **Owned**: R630 §8's `L = 64` branch, built on R528 §2's mislabelled rung, is withdrawn; and
  R630's emphasis on three already-banked items is corrected in §6.

**The prize is not proved.**
