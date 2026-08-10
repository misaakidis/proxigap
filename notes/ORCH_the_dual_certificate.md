# THE DUAL CERTIFICATE: the master conjecture's LP dualized. A proof of the prize **is** a function
# `F` on `{0,…,n}` with `F ≥ 1_{[0,δn]}`, whose cost is
# **`E[F] + Σ_{j>k} A_j^⊥ |ν̂_j(F)|`** — the mean of a one-sided majorant plus a weighted ℓ¹ penalty on
# its frequencies **above the dual distance only**. Frequencies `1…k` are **free**: they change
# feasibility and never cost anything. Both natural endpoints are priced and both lose catastrophically
# (`2^{34849}` and `2^{1014027}` over annealed, against a permitted `2^{184.5}`), so the optimum is
# deep in the interior — and that interior is the whole conjecture. Plus an exact closed form for the
# ball indicator's spectrum: **`ν̂_j = q^{−n}[z^d](1+(q−1)z)^{n−j}(1−z)^{j−1}`**.

*Continuing the analytic main term. This is the second half of the spectral round: having stated the
master conjecture as a primal LP with no prime in it, I dualize it, because an upper-bound proof is by
definition a dual solution. **[verify]** marks hand arithmetic.*

---

## 1. THE DUAL

Primal (from `ORCH_the_spectral_form.md` §3), with `N := |𝒞| = q^k`, `d := δn`:

  maximize `Σ_{w≤d} B_w` over `B ≥ 0` with (i) `Σ_w B_w = N`, (ii) `B̂_j = 0` for `1 ≤ j ≤ k`,
  (iii) `|B̂_j| ≤ N·A_j^⊥` for `j > k`, where `B̂_j := Σ_w B_w K_j(w)`.

Attach `ν_0` to (i), `ν_j` to (ii), and `μ_j^± ≥ 0` to the two halves of (iii). The dual is

> **minimize `N·( ν_0 + Σ_{j>k} A_j^⊥·|ν_j| )` over all `(ν_j)_{j=0}^{n}`, subject to**
> **`F(w) := Σ_{j=0}^{n} ν_j K_j(w) ≥ 1_{[0,d]}(w)` for every `w ∈ {0,…,n}`.**

Two identifications make this readable. By Krawtchouk orthogonality
`Σ_w C(n,w)(q−1)^w K_i(w)K_j(w) = q^n C(n,i)(q−1)^i δ_{ij}`, the zeroth coefficient is the mean under
a uniform random word:

  **`ν_0 = q^{−n} Σ_w C(n,w)(q−1)^w F(w) = E[F]`.**

So:

> **A proof of `Λ(𝒞,δ) ≤ ε*|𝔽|` is exactly a one-sided majorant `F ≥ 1_{[0,δn]}` on the grid with**
> **`E[F] + Σ_{j>k} A_j^⊥ |ν̂_j(F)| ≤ ε*|𝔽| / |𝒞|`.**
>
> **The mean is the annealed term. The penalty is the price of sharpness. Nothing else appears.**

This is a **Beurling–Selberg one-sided approximation problem in the Hamming scheme, with a weighted
ℓ¹ penalty on the high frequencies.** That is a named class of analytic problem, not a bespoke one.

## 2. THE FREE-FREQUENCY LEMMA — where the rate `ρ` actually enters

> **Lemma.** The coefficients `ν_1,…,ν_k` do not appear in the objective. Adding to `F` any function
> whose Krawtchouk support lies in `[1,k]` — equivalently, **any polynomial of degree `≤ k` in `w`
> with zero mean** — changes feasibility and **never changes cost.**

Immediate from (ii) being an equality with right-hand side `0`. Consequently the dual splits: choose
the *charged* part (`ν_0` and `ν_{>k}`), then ask only whether **some** degree-`≤k` corrector `P`
makes `F` a majorant. So the true dual problem is

> minimize `E[F] + Σ_{j>k}A_j^⊥|ν_j|` over charged parts admitting a degree-`k` corrector.

And the parameter count is exactly the rate:

> **`k+1` free coefficients against `n+1` pointwise constraints — the cost-free fraction of the dual
> certificate's degrees of freedom is precisely `ρ`.** At `ρ = 1/2` the corrector can interpolate
> arbitrary values at *half* the grid for free, and only the other half constrains. **This is the
> first place in the whole program where the rate appears as something other than an input to an
> entropy.**

## 3. The ball indicator's spectrum, in closed form

By the Hamming-scheme reciprocity `C(n,j)(q−1)^j K_w(j) = C(n,w)(q−1)^w K_j(w)`,

  `ν̂_j(1_{[0,d]}) = [q^n C(n,j)(q−1)^j]^{−1} Σ_{w≤d} C(n,w)(q−1)^w K_j(w) = q^{−n} Σ_{w≤d} K_w(j)`,

and `Σ_w K_w(x)z^w = (1+(q−1)z)^{n−x}(1−z)^x` turns the partial sum into a single coefficient:

> **`ν̂_j(1_{[0,d]}) = q^{−n}·[z^d]\,(1+(q−1)z)^{n−j}(1−z)^{j−1}`.**

Exact, for all `n, d, j, q`. The alternating factor `(1−z)^{j−1}` is the only source of cancellation,
and at the prize it provides essentially none: successive terms are damped by `k/(q−1) ≈ 2^{−237}`,
so `|ν̂_j| ≈ q^{−n}C(n−j,d)(q−1)^d`. **In the large-field regime the ball indicator has no spectral
cancellation to exploit** — a structural reason the sharp certificate is expensive, derived rather
than observed.

## 4. BOTH ENDPOINTS PRICED — the optimum is interior

> **CORRECTED by exact measurement (`EXPT_the_two_sided_lp_collapses.md` §1, §7).** The table's
> `sharp` row prices only the **first** penalised frequency `j = k+1`; the sum is dominated by the
> top of the range (`j ≈ n−d` and above), where the ratio reaches `≈ 2^{2×10^6}`. So the sharp
> certificate is far **worse** than the degree-`k` one, not better, and **the conclusion "the optimum
> is deep in the interior" is false: the optimum IS the degree-`k` endpoint**, exactly, in every cell
> solved. `LP₂ = LP₁ = C(n,k)/C(n−d,k)`. The `2^{184.5}` permitted-inflation figure and the `4.8`-bit
> slot are unaffected — they describe the budget, not the LP.
>
> **§5's cliff derivation is NOT refuted; it is the explanation.** The measured optimal certificate
> decays by `F(d+1)/F(d) = (n−d−k)/(n−d) = 2^{−7.01}` at the prize — one polynomial factor per step
> against the `256` bits per step §5 proves an admissible certificate needs. **No degree-`≤k`
> majorant can fall that fast, and (iii) is inert, so nothing in the program can pay for a steeper
> fall.** §5 and the measurement together are a complete account of why the LP fails. §2's
> `ρ`-degrees-of-freedom prediction is **confirmed exactly**: the tight set is `{d} ∪ {n−k+1,…,n}`,
> of size exactly `k+1 = ρn+1`.

Budget in dual units: cost `≤ 2^{128}/N`, while the annealed certificate's cost would be
`2^{−56.5}/N`. **Permitted inflation over annealed: `2^{184.5}`.** Now the two natural certificates.

| certificate | penalty term | cost / annealed |
|---|---|---|
| **sharp** `F = 1_{[0,d]}` | all `j>k` present, no cancellation | **`≈ 2^{34849}`** |
| **degree-`k`** `F = C(n−w,k)/C(n−d,k)` | zero (no `j>k` at all) | **`≈ 2^{1014027}`** |
| *permitted* | — | `2^{184.5}` |
| *construction says at least* | — | `2^{179.7}` |

The sharp figure, since it is new: the first penalized frequency alone contributes
`A_{k+1}^⊥|ν̂_{k+1}| / ν̂_0 ≈ C(n,k+1)(q−1)·C(n−k−1,d)/C(n,d)`, and
`log₂ = 1048821.7 + 34547.0 − 1048519.5 = 34849.2`. **[verify]**

> **Both endpoints miss by hundreds to a million bits, in opposite directions; the truth sits in a
> `4.8`-bit-wide slot between `2^{179.7}` and `2^{184.5}`.** The conjecture is not "one of these
> methods, pushed harder" — it is that the *interior* optimum of a two-term trade-off lands in that
> slot. **That is the sharpest statement of what the prize costs that the program has produced.**

## 5. A derived constraint on any admissible certificate

Near the prize radius the annealed density grows per unit weight by
`r(d) = (q−1)(n−d)/d = 2^{256.023}` **[verify]** — one step in `w` costs a full field's worth. Hence
for any **nonnegative** majorant, `E[F] ≥ q^{−n}C(n,d+1)(q−1)^{d+1}F(d+1)`, so

> **`F(d+1) ≤ 2^{184.5 − 256.02} = 2^{−71.5}`, `F(d+2) ≤ 2^{−327.5}`, and so on.**
> **The certificate must fall off a cliff: it is `≥ 1` at `d` and below `2^{−71}` one step later.**

So there is **no smoothing scale**: the usual Beurling–Selberg trade-off (widen the majorant by `s`,
pay in the mean, save in the spectrum) is unavailable, because widening by `s` costs `2^{256s}` and we
can afford `184.5` bits total. **Any successful certificate is sharp to within one coordinate and must
buy its spectral economy from cancellation, not from smoothing.** (Stated for nonnegative `F`; the
dual does permit `F < 0` above `d`, which lowers the mean at the price of high-frequency mass — that
escape route is exactly what the numerics in §7 will expose or close.)

## 6. Why the relaxation is honest, and what "overshoot" would mean

Both benchmarks are **feasible points of the primal**, so the LP is automatically above both:

- *Annealed:* `B_w = N·C(n,w)(q−1)^w/q^n` has `B̂_j = N δ_{j0}` — (i),(ii),(iii) all hold.
- *Every real coset:* (ii) and (iii) are the spectral identity `B̂_j = |𝒞|S_j(f)` together with the
  trivial `|S_j(f)| ≤ A_j^⊥`. **So the construction's own weight distribution is feasible.**

Hence `LP ≥ Λ ≥ max(annealed, construction)` with no further argument, and

> **the master conjecture is exactly the assertion that the first inequality is tight to `o(n)` in the
> exponent.** If the LP overshoots, no strengthening of Delsarte-with-MDS-duality can prove the prize,
> and the program must add a constraint that knows more than `|S_j(f)| ≤ A_j^⊥` — i.e. must use
> cancellation in the dual character sum. **That is the same `θ = 0.188` power saving the fibre
> architecture is about, arriving from the opposite direction.** The two halves of the program meet
> here.

## 7. Standing

**BIT-GAIN 0.0000.** No bound moves. The conjecture acquires its dual form and two priced endpoints.

Owned this round: the **dual LP** — a proof is a one-sided majorant with cost
`E[F] + Σ_{j>k}A_j^⊥|ν̂_j(F)|`, a Beurling–Selberg problem with weighted high-frequency ℓ¹ penalty;
the **free-frequency lemma** (`ν_1..ν_k` cost nothing, only degree-`k` correctors' *existence*
matters) and with it the observation that **`ρ` is the cost-free fraction of the certificate's degrees
of freedom**; the **closed form `ν̂_j(1_{[0,d]}) = q^{−n}[z^d](1+(q−1)z)^{n−j}(1−z)^{j−1}`** and the
consequence that the ball indicator has no usable cancellation in the large-field regime; the
**pricing of both endpoints** at `2^{34849}` and `2^{1014027}` against a permitted `2^{184.5}`,
locating the truth in a `4.8`-bit slot; the **cliff constraint** `F(d+1) ≤ 2^{−71.5}` and the
resulting **absence of any smoothing scale**; and the **feasibility of both benchmarks**, which makes
`LP ≥ Λ ≥ max(annealed, construction)` automatic and reduces the conjecture to tightness.

**Not claimed:** tightness (that is the conjecture); the cliff constraint for sign-changing `F`; the
`[verify]` arithmetic — in particular `34849.2`, which only needs to be "astronomically large" for §4
to stand.

**Delegated (opus, already queued behind the live batch; sonnet scans, opus reasons, never Fable):**
the small-`n` two-sided LP solve, now with a sharpened ask — **also report the optimal dual `F`**, not
only the primal `B`: whether it is nonnegative, where it crosses `1`, how fast it falls past `d`, and
which `j>k` penalties are active. §5 predicts a cliff and §2 predicts the corrector uses about `ρ` of
the grid; both are directly visible in the dual solution at `n = 8` and `n = 16`.
