# Brainstorm (post-merge): directions ranked, with three decisive measurements first

*2026-07-26, after merging `main` (Theorem M, fibre count, Formulas 7–12) into the H_dist /
obstruction thread and adding `energy_shell_ellipse.md`. Per
`methodology_measure_before_anomaly.md`, the three cheapest decisive checks were run **before**
ranking anything. Two of them changed the ranking. Scripts:
`exc_quantisation_n64.py`, `S_level_sets.py`, `energy_shell_ellipse.py`.*

---

## 0. Three measurements, run first

### 0.1 The `Exc` quantisation is **REFUTED** at `n=64` `[MEASURED, decisive]`

`exc_as_a_newton_fibre_count.md` §5 flagged, on 11 nonzero points at `n=16,32`:
`Exc ∈ 9·2^ℤ`, `Exc/n³ ∈ {9/256, 9/128, 9/64}`, and explicitly asked for `n=64` first.

Full window, 49 primes at `n=64` — the pattern **dissolves**:

| `p` | `Exc` | `Exc/9` | `9·2^b`? |
|---|---|---|---|
| 14657 | 11520 | `1280 = 2⁸·5` | **no** |
| 15809 | 16128 | `1792 = 2⁸·7` | **no** |

So the `2`-adic reading must **not** be built on. Reproduced `n=16` (15 primes) and `n=32`
(23 primes) exactly first, so this is a genuine `n`-dependence, not a code difference. Fourth
pattern-dissolution in this corpus; the standing warning was correct again.

### 0.2 What survives is stronger and cleaner `[MEASURED 49/49]`

At `n=64`, on **every** window prime:

| claim | result |
|---|---|
| `Exc = 2 Σ_{{A,B}} o(A)o(B)` (fibre-count identity) | **49/49 exact** |
| every colliding fibre has **exactly 2** multisets | **49/49** |
| `#colliding fibres ≡ 0 (mod n/2)` | **49/49** |
| `max Exc/n³` | `0.28125 = 9/32` at `p = 7937` |

`#fibres/(n/2) ∈ {2, 4, 5, 7, 34}` — the **orbit multiplicity**. The divisibility by `n/2` is
Theorem O (translation orbits have size `≥ n/2`); the quantisation failure of §0.1 is exactly this
multiplicity acquiring odd factors (`5, 7, 17`). So the odd part of `#fibres` is a *measurement of
`T`*, not noise — and `T` is the quantity Corollary O′ says Conj:SA is equivalent to.

Independent reconfirmation of the Theorem H basis at `n=64` (49 primes, `h_max = 2`), consistent
with `verify_thmH_window.py`.

*Remark (marginal sharpening).* `h_max ≤ 2` gives `#fibres ≤ M/2` with `M = C(n+2,3)` multisets and
weight `≤ 72`, so `Exc ≤ 36M = 6n(n+1)(n+2)` — i.e. `C = 6 + o(1)`, slightly better than the
banked `C = 7`.

### 0.3 The 6th moment is **bulk-dominated**, not tail-dominated `[MEASURED]`

Dyadic level sets of `|S(u,v)|` in units of `√n` (full `(u,v)`-plane, exact):

| band | % of `(u,v)` | % of `Σ|S|⁶` |
|---|---|---|
| `[0, √n)` | ~62% | **~0.01%** |
| `[√n, 2√n)` | ~36% | **~58%** |
| `[2√n, 4√n)` | ~1.6% | **~39%** |
| `= n` (origin only) | 1 point | ~0.6% |

Identical in `√n`-units at `(16,257), (16,337), (16,353), (32,1217), (32,1153)`: **half the moment
sits below `2√n` at every one**. Scale-invariance in `√n` is the signature of genuine square-root
cancellation with a bounded constant — the exact shape Cor M′ asserts.

**Consequence (attack exclusion).** There is **no sparse spike**: the moment is carried by a
*positive-density* set of `(u,v)` (~37%), and the single largest value contributes `<1%`. So no
"isolate the bad `(u,v)` and treat them separately" argument can work. What is needed is a
**moderate-deviation** estimate at *constant* `λ`,
```text
#{(u,v) : |S(u,v)| ≥ λ√n}  ≪  p²/λ⁶ ,      λ ∈ [1,4],
```
which is far weaker than a pointwise bound (correctly, since pointwise is measured false) but is a
*constant-factor* statement — matching the fact that Conj:SA is about a constant, not an exponent.

---

## 1. Attack exclusions now established (don't spend effort here)

| excluded | why | source |
|---|---|---|
| sparse-exceptional-set arguments for the 6th moment | moment spread over ~37% of `(u,v)` | §0.3 |
| definite-form / Gauss-circle geometry for Theorem H | `h_max` **grows** over `ℤ` (3,4,4,6,6,8,8) but is 2 on windows | `energy_shell_ellipse.md` §3.2 |
| any `2`-adic quantisation of `Exc` | refuted at `n=64` | §0.1 |
| reducing Lemma M◦ to same-embedding ("alignment") | tested: `align_no ≫ align_yes` at `n=16,32` | this session |
| pointwise Gauss-sum bounds (`η ≥ 1/4`) | `max|S| ≈ 0.8n` | main |
| unrestricted Lemma M | `65537 \| G_△`, `n=64` | `thmH_dist_obstruction.md` |
| any route needing a **uniform** char-0 energy gap | gap is exactly `Θ(n⁻⁶)`, `C = 1.59975e7` | `trig_theorems_on_the_crystal.md` |
| Stepanov tuning for `O(1)` | density-blind ceiling `n^{2/3}` | `targetE_stepanov_ceiling.md` |
| fermionic twist, Ising-criticality varying `n` | `Exc^χ = Exc`; wrong variable (`γ = w/n`) | main |
| Hamming / Delsarte / dual-BCH on collision code `C` | `C` is MDS `[n,n−2,3]`; wt≤6 overcounts by `10¹²–10²⁰` | `collision_code_MDS.md` |
| Formula 11 × Theorem N′ coset prediction | no `v_{(x+1)}` correlation; size-6 non-affine | `formula11_Surv_affine.md` |
| prime-gas thermodynamics / Riemann ζ moments as Exc route | wrong object; no identity for `W⁺`/`Exc(p)` | `prime_thermo_zeta_fence.md` |

---

## 2. Live directions, ranked

### D1. Formula 11 lifts × bounded `|Surv|` `[best structural; N′ route killed]`

`Exc = O(n²) + #{surviving sign-lifts}`, and the lift condition is **pure 2-torsion**: given
`w ∈ μ_{n/2}⁶` with `Σ_{123}w = Σ_{456}w`, count `ε ∈ {±1}⁶` with `Σ ε_i √w_i = 0`. Identity:
```text
#{ε} = (1/p) Σ_t Π_{i=1}^{6} 2cos(2π t x_i / p) ,
```
so Formula 11's lift count **is** Formula 6's cosine sum — the two routes are one object.

**`[2026-07-26]` First step run** (`formula11_Surv_affine.md`, full windows `n≤64`):
- `Surv` is always closed under `ε ↦ ε+1⁶` (`[THM]`, global flip).
- `|Surv| ∈ {2,4,6}` — **never larger** in-window; max 6 at `n=64`.
- Affine coset iff `|Surv|∈{2,4}`; size-6 is three `⟨1⁶⟩`-orbits, not a flat.
- Theorem N′ / `v_{(x+1)}` does **not** predict size or dimension — **N′ synthesis killed**.
- Hamming/Delsarte on the MDS collision code is blind (`collision_code_MDS.md`).

*Live gate:* **`#W⁺ = O(n³)`** where `W⁺ = {sum-collisions with Surv ≠ ∅}`
  (measured `|W⁺| ≤ n`, as a union of `n/2`-orbits with `#orbits ∈ {1,2}`).
  Raw `|W|` is `Θ(m⁴)` and does **not** close Conj:SA; see `formula11_W_bound.md`.
  (`|Surv| = O(1)` is **closed**: Theorem S₁₆.)
*Kill condition for S₁₆ hypotheses:* a window branch-(ii) side with `L`-fibre `≥ 3`
  (multiply-degenerate triple); not seen at `n ≤ 64`.

### D2. Moderate-deviation level-set bound for `|S|` `[best analytic; now precisely specified]`

Prove `#{(u,v) : |S| ≥ λ√n} ≪ p²/λ⁶` for `λ ∈ [1,4]`. §0.3 says this is exactly the missing
ingredient and fixes the regime. This is the home of additive-combinatorial moment methods
(Bourgain–Glibichuk–Konyagin, Heath-Brown–Konyagin, Shkredov), not of Weil.

*First step:* measure the level-set counts against `p²/λ⁶` at three `(n,p)` to see whether the
truth is exactly Chebyshev-sharp or has room; then target the constant.
*Kill condition:* measured level-set counts exceed `p²/λ⁶` at some constant `λ` (would mean the
moment bound must come from cancellation between bands, not a level-set bound).

### D3. Lemma M◦ non-extension `[DOWNGRADED — target predicted false for large n]`

> `[2026-07-26, later]` The occupancy model says `E[#(h≥3)] ≈ n/1296` at the window floor, so
> **Theorem H / H_dist is predicted false for `n ≳ 2¹¹`**, and the `n ≤ 128` verification carries
> only `1.22` expected exceptions (so `0` observed is a `P=0.295` coincidence). See
> `reciprocals_occupancy_fermat_catalan.md` §2. This route still gives the sharp constant in the
> verified range, but it should **not** be treated as the general-`n` path. D1 and D2 are unaffected.


`P⁺(M_n^◦) < n²` on pairwise-disjoint triangles ⇒ H_dist ⇒ `C = 6+o(1)`. Alignment is dead (§1), so
the live content is the measured **non-extension**: large edge-primes (`≥ n²`) never complete a
mutually-disjoint triangle retaining that prime in `G_△` (exhaustive at `n=64` for
`q ∈ {7937, 4673, 65537, …}`).

*First step:* prove non-extension in the structured sub-case where the third triple is a
translate or dilate of the other two (Theorem O gives the group action for free).

### D4. `T = O(n)` via the orbit multiplicity `[well-measured, no mechanism]`

Corollary O′ makes `T = O(n)` equivalent to Conj:SA. Measured: `T/n ≤ 1/16` (`n=128`), `0.094`
(`n=256`), and §0.2 gives the orbit multiplicity `≤ 34` at `n=64`. Route: `C_fibre = O(1)` via ideal
injection. Standing obstacle: every counting argument tried is lossy by `n²` or more.

### D5. Density-aware conic `O(1)` `[the classical endpoint]`

`#(μ_n² ∩ C_{u,v}) = O(1)`. Unused inputs: **two** multiplicative conditions (both coordinates in
`μ_n`), and `n` a 2-power so the fold tower filters the conic problem. Stepanov cannot see density;
a genuinely new mechanism is required. Highest payoff, lowest probability.

---

## 3. Cheap experiments queued

1. `h_max` at `n=256` on the full window (extends the computer-assisted theorem to 133 more primes).
2. Level sets at `n=64` — does the `2√n` half-moment threshold hold at a third `n`?
3. Structure of the extremal `p = 7937` (`Exc/n³ = 9/32`, 1088 fibres, multiplicity 34): the
   worst-case mechanism should be readable there.
4. Does the odd part of `#fibres` (`5, 7, 17`) correlate with any arithmetic invariant of `p`?
   (Low prior — the `p mod 3` dichotomy already came back with no signal.)

---

## 4. Status

| item | tag |
|---|---|
| `Exc ∈ 9·2^ℤ` quantisation | **[FALSE]** at `n=64` (`p=14657, 15809`) |
| `Exc = 2Σo(A)o(B)`; all fibres size 2; `#fibres ≡ 0 mod n/2` at `n=64` | **[MEASURED 49/49]** |
| `h_max = 2` at `n=64`, all 49 window primes | **[MEASURED]** reconfirms Theorem H basis |
| 6th moment bulk-dominated; half below `2√n`, scale-invariant | **[MEASURED]** 5 primes, two `n` |
| no sparse-spike / exceptional-set route to the 6th moment | **[MEASURED-backed exclusion]** |
| `h_max ≤ 2 ⇒ Exc ≤ 6n(n+1)(n+2)` | **[THM]** marginal sharpening of `C=7` |
| required level-set bound `≪ p²/λ⁶`, `λ ∈ [1,4]` | **[OPEN]** — D2 |

**Scripts.**

```text
python3 experiments/exc_quantisation_n64.py 16 32 64
python3 experiments/S_level_sets.py
python3 experiments/energy_shell_ellipse.py
```
