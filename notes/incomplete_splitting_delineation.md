# Incomplete-splitting interpolation: the missing factor log n is the residue degree

*2026-07-21. Charge: quantify `THE_ROOT.md` as a theorem. `THE_ROOT` says the prize is hard because
`n | p−1` (FFT-friendliness) makes Frobenius trivial and collapses the char-0 rank `φ(n)` to rank 1.
This note turns the knob `THE_ROOT` left implicit — the **residue degree** `f = ord_n(p)`, i.e. how far
`p` is from splitting completely — and shows it is exactly the corpus's missing `log n`. Companion to
`heights_and_the_window.md` (the `f=1` heights [THM]), `circle_domain_frobenius.md` (the `f=2` case,
closed), `ess_shadow_framing.md` §4.3 (the DEAD partial-orbit lever, distinguished in §6). Scripts:
`experiments/incomplete_splitting_closure.py`, `experiments/incomplete_splitting_deathscan.py`.*

**Scope up front.** This is a **delineation**, not a prize attack. The prize is `f=1`. Everything below
gets *easier* as `f` grows and becomes trivial at `f = Θ(log n)`; it says nothing new about `f=1` directly,
but it gives a second, arithmetic-side proof of the same phase boundary the heights [THM] found, and it
pins the corpus's "one factor `log n`" to a named quantity.

---

## 1. The setting and the closure theorem [THM]

For `μ_n ⊆ F_q^×` we need `n | q−1`, i.e. `q = p^f` with `f = ord_n(p)`. The prize is `f=1`
(`n | p−1`, complete splitting). Take `δ = 1_A − 1_B ∈ {−1,0,1}^n` and the syndrome
`S_j(δ) = Σ_i δ_i ζ^{ij} ∈ F_q` (`ζ` a generator of `μ_n`). A collision is `S_j(δ)=0` for `j = 1..w`.

> **[THM] (Frobenius forcing).** Because `δ_i ∈ F_p` (so `φ(δ_i)=δ_i` for `φ:x↦x^p`) and
> `φ(ζ^{ij}) = ζ^{ijp}`, we have `φ(S_j(δ)) = S_{pj}(δ)`. Hence `S_j(δ)=0 ⟹ S_{p^i j}(δ)=0` for all `i`.
> The true defining set is the **p-cyclotomic-coset closure** `Ū = ⋃_{j≤w}{p^i j mod n : i≥0}`.

At `f=1` (`p≡1 mod n`) every coset is a singleton, `Ū = {1..w}`: no enlargement — this **is** the rank
collapse of `THE_ROOT`. For `f≥3` the closure genuinely grows. Verified exactly over `F_81` (`n=16, p=3,
f=4`): **0 violations in 271,960** closure evaluations on real collision differences; e.g. the closure of
`{1,2,3}` under `×3 mod 16` is `{1,2,3,6,9,11}` (size 6 vs window 3).

## 2. Closure size for `n = 2^v` [THM computed]

Multiplication by `p` preserves `v_2`, so the orbit of `j = 2^s·(odd)` has length
`ℓ_s = ord_{2^{v−s}}(p)`. In `(Z/2^v)^×` every order is a power of 2, so `f = 2^e`.

- `p ≡ 1 (mod 4)`: `ℓ_s = max(1, f/2^s)` — verified `p=5, n=64`: `[16,8,4,2,1,1]`.
- `p ≡ 3 (mod 4)`: an extra bottom factor 2 from the `−1` component — verified `p=3, n=64`:
  `[16,8,4,2,2,1]`.

Writing `P_s = #{j≤w : v_2(j)=s} ≈ w/2^{s+1}` and `c_s` = # distinct level-`s` cosets the window meets,
`|Ū| = Σ_s c_s ℓ_s`, with rigorous band and un-saturated asymptotic

```
    2f  ≲  |Ū|  ≲  (2/3) w f ,     |Ū| ≈ (2/3) w f  when window cosets stay distinct.
```

Measured `|Ū|/w` at small scale: **1.0, 1.5, 2–3, 3–3.5, 5.75–6.75 for f = 1, 2, 4, 8, 16** — monotone in
`f`. The effective gap is `γ_eff = |Ū|/n ≈ (2/3) f γ`.

## 3. The heights delineation [DERIV] — the same fifth source, `|Ū|` as the knob

Block-free (`σ_M` has no binomial factor `X^{d₀}−c`, i.e. `f_δ` has no cyclotomic factor beyond the
always-present `X−1`) ⟹ `R' := Res(f_δ, (X^n−1)/(X−1)) = ∏_{j=1}^{n−1} f_δ(ζ^j) ≠ 0`. The prime `𝔭|p` is
unramified with **residue degree `f`**, so `v_p(R') = v_𝔭(R') ≥ |Ū|`, while Mahler gives
`|R'| ≤ 2^n k^{n/2}` (`k = |A△B| ≤ min(2m,n)`). Therefore

```
    collision  ⟹  |Ū| · log₂ p  ≤  n(1 + ½ log₂ k)  =: n·δ_p ,
    death when  log₂ p  >  n(1+½log₂k)/|Ū|  ≈  (3/(2γf))(1+½log₂k)   ∝  1/(fγ).
```

This is **exactly** the corpus's heights inequality (`heights_and_the_window.md` §1, `ess_shadow` §4.3);
incomplete splitting only replaces the forced-zero count `w` (at `f=1`) by `|Ū| ≈ (2/3)wf`. **Numeric,
tight:** for all **27,200** block-free `f=4` (`p=3`) collision differences, `v_3(R') = |Ū|` **exactly**
(slack 0; `|Ū| = 6` at `w=3`, `8` at `w=4`) — the closure size accounts for the whole `p`-power, with no
hidden extra divisibility at `p_min`.

## 4. The missing `log n` is the residue degree [DERIV] — and F1 honesty

Contrast the two ends at the residue endpoint `γ = 1/log₂n`, `k ≤ n`:

| | forced set `|Ū|` | death threshold `log₂ p >` | at endpoint | deployed `p ~ n^{2..4}`? |
|---|---|---|---|---|
| **`f = 1`** (prize) | `w = γn` | `(1/γ)(1+½log₂n)` | `p > n^{9..11}` (super-poly) | **no** — the corpus gap |
| **`f = Θ(log n)`** | `≈(2/3)wf` | `(3/(2γf))(1+½log₂n)` | `p > n^{~0.55}` (poly) | **yes** — `Λ_max=O(1)` |

The corpus's "one factor `log n` between the heights [THM] and conjectured truth" (`exponent_race.md`) is
**precisely `f=1` vs `f=log n`**: the residue degree the prize domain lacks by construction. The crossover
is `f* ≈ 3/(2γ) ≈ 1.5 log₂n` (e.g. `n=2^20 → f*≈30`); such `p` with `ord_{2^v}(p)=Θ(log n)` exist
(`f | 2^{v−2}`, up to `n/4`).

> **F1 honesty (the charge's flag, confirmed):** the gain is effective `w → (2/3)wf`, so `γ_eff = (2/3)fγ`.
> For **constant `f`**, `γ_eff → 0` as `γ→1/log n` — **constant `f` dies at F1**. Only `f = Θ(log n)`
> survives. This is the exact price: FFT-friendliness (`f=1`) buys `γ_eff = γ`; the `log n` improvement
> demands a non-completely-split domain, which FRI/STARKs do not deploy.

**Matched numeric (death shift).** `n=16, (m,w)=(8,3)`: block-free gas dies at `p=97` (`f=1`) vs `p=11`
(`f=4`). Real and in the predicted direction. **Honest caveat:** the codomain `p^{fw}` also grows with
`f`; the random-null and the heights bound *share* the `1/(fγ)` scaling, so numerics confirm the shift but
cannot separate "bigger field" from "arithmetic" — the theorem's content is that heights makes it
**worst-case unconditional**, exactly as the `f=1` heights [THM] does for the `f=1` null.

## 5. What the sharpest BCH machinery gives here [THM/argued]: nothing — and why heights does

`Ū = ⋃_i p^i·{1..w}` is a union of **dilated** windows (arithmetic progressions of step `p^i`), scattered
across `Z/n`. The longest **consecutive** run is still `w`, so classical BCH designed distance is `w+1`,
unchanged. Hartmann–Tzeng/Roos need consecutive or additively-linked AP runs; our closure is
**multiplicative** (`×p`), so they capture none of the `f`-gain. The heights/resultant tool is the correct
one precisely because `∏` over the **full** frequency group is arrangement-insensitive: it counts all
`|Ū|` forced zeros wherever they land. (This resolves the charge's "apply the sharpest BCH machinery" as a
clean negative for combinatorial BCH, positive for the analytic-arithmetic fifth source.)

## 6. Distinction from the DEAD partial-orbit / intermediate-field-norms lever [DERIV — the distinction is REAL]

`ess_shadow_framing.md` §4.3 records DEAD: at **fixed `f=1`**, take the Galois orbit of *accidental*
scalings `C = {c ∈ (Z/Q)^× : σ_c(α) ≡ 0 mod 𝔭}` (a coincidence — measured multiplier group `{1}`), pass to
fixed fields of subgroups `H`; verdict "threshold coincidence — the interpolation is exactly the
orbit-count bound `p^{|C|} ≤ (2k)^{φ(Q)/2}`, nothing between rank 1 and rank `φ(Q)`."

My object is a **different axis**:

| | DEAD lever (§4.3) | this note |
|---|---|---|
| splitting | fixed `f = 1` (complete) | **variable `f = ord_n(p) ≥ 3`** |
| orbit | *accidental* scalings `C` (coincidence, usually `|C|=1`) | **forced** Frobenius closure `Ū` (rationality — a theorem) |
| size | whatever accidentally vanishes | **exactly `f` per level-0 coset** = decomposition-group order |
| inequality | `p^{|C|} ≤ (2k)^{φ/2}` | `p^{|Ū|} ≤ 2^n k^{n/2}` — **same shape** |

The dead lever's "nothing between rank 1 and `φ(Q)`" holds **precisely because at `f=1` Frobenius is
trivial** — there is nothing to interpolate. Turning on `f≥3` makes the orbit forced and its length
exactly `f`, realizing the intermediate ranks the coincidence route could never guarantee. Same heights
inequality; **forced/guaranteed** count vs **accidental** count. The distinction is real; the dead-end
does not cover this.

## 7. Relation to the heights [THM]; what it does and does not say about `f=1`

Incomplete splitting is a **second proof of the heights delineation from the arithmetic side**: the heights
[THM] proved the phase boundary `p > 16^{1/γ}n^{2/γ}` for `f=1` via the recursion; here the *same* budget
`p^{(forced zeros)} ≤ k^{n/2}` is exhausted with the forced-zero count `|Ū|` as the explicit variable, and
`f` is the residue degree that multiplies it — "`v_p` jumps cost `f` at a time" because each split-prime
`𝔭` has residue degree `f`, so one window frequency forces a whole size-`f` Frobenius orbit at once. **On
`f=1` it says: `|Ū| = w` is the minimum; complete splitting minimizes the forced defining set, which is
exactly why `f=1` is the hard locus** (rank-1 shadow, no information beyond it — `THE_ROOT` §2, quantified).
It does **not** improve the `f=1` bottleneck; it explains it.

## 8. Ledger

| claim | status | scope caveat |
|---|---|---|
| Frobenius forcing `S_j=0 ⟹ S_{pj}=0`; defining set `= Ū` | **[THM]** (0/271960) | elementary; needs `δ` rational |
| `ℓ_s = ord_{2^{v−s}}(p)`; `p≡1(4)`: `max(1,f/2^s)`; `p≡3(4)`: bottom `+1` factor 2 | **[THM computed]** | verified `n≤64` |
| `|Ū| ≈ (2/3)wf`, band `2f ≲ |Ū| ≲ (2/3)wf`; `|Ū|/w` monotone in `f` | **[DERIV+MEASURED]** | un-saturated; small-`n` values below asymptote |
| `p^{|Ū|} | R'`, `|R'| ≤ 2^n k^{n/2}` ⟹ `|Ū| ≤ δ_p`; death `∝ 1/(fγ)` | **[DERIV]** | inherits corpus Mahler/Φ₁ bookkeeping |
| `v_p(R') = |Ū|` exactly on all `f=4` block-free pairs | **[VERIFIED numeric]** | `p=3` (`p_min`); slack 0 |
| missing `log n` = residue degree; `f=1` super-poly, `f=log n` poly at endpoint | **[DERIV]** | endpoint asymptotics; not deployed at `f=1` |
| death shift `f=1:p=97` → `f=4:p=11` matched `(8,3)` | **[MEASURED]** | codomain-size confound (shared `1/(fγ)`); `n=16` |
| degenerate at `f≤2` (`f=2` constant factor; `p≡−1` = free conjugate) | **[THM/argued]** | `w=2` degenerate corner untested here |
| classical BCH/HT/Roos capture no `f`-gain (scattered closure) | **[THM/argued]** | multiplicative vs additive-run mismatch |
| different from DEAD partial-orbit lever (forced vs accidental; variable `f`) | **[DERIV]** | — |
| F1: constant `f` dies; need `f=Θ(log n)`, `f*≈3/(2γ)` | **[DERIV]** | such `p` exist, `f ≤ n/4` |