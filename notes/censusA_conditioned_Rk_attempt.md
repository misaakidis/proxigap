# Direction A (bad-frequency census) for the conditioned-`R_k` lemma — verdict

*2026-07-20, adversarial verification of `layer2_brainstorm_2026-07-20.md` §A against
`conditioned_Rk_route.md` §7–§9. Script: `../experiments/censusA_verify.py` (self-contained,
seeded, memory-safe; exact-integer / machine-precision checks). ~50% retraction history assumed;
every claim tagged. Companion to direction B (`uline_energy_attempt.md`, cross-cited) and the
direction-C signed-cancellation finding.*

Notation: `p` prime, `n=2^v | p−1`, `μ_n⊂𝔽_p^×`, `h=n/2`, `μ_h=μ_{n/2}`, `n≍√p` (critical).
`r(c)` a square-root rep (`r(c)²=c`, `r` ranges over half of `μ_n`).
`W(η,ν)=Σ_{r∈μ_n} e_p(ηr²+νr)`. `Ĝ(η)=Σ_{c∈μ_h} e_p(ηc)=½W(η,0)` (pure **unshifted** sum on `μ_h`).
Object: `R_k(ρ)=(4^k/p)Σ_ξ C_ξ(ρ)^{2k}`, `C_ξ=Σ_{i=1}^{2κ}cos(2πξρ_i/p)`, `ρ=(r(c),r(c'))`;
`E[R_k|Sol]` averaged over `(c,c')∈μ_h^κ×μ_h^κ` with `Σc=Σc'`.

---

## 0. Verdict (read first)

- **(a) The frequency-structure claim is CORRECT [THM, exact].** The full `E[R_k|Sol]` character
  expansion has exactly **two** summed frequencies `η` (constraint) and `ξ` (LO); inside every term
  every `W`-argument is `jξ`, `|j|≤2k`, on the single row `η` (c-side) / `−η` (c'-side, its
  conjugate). **There are no hidden independent-frequency terms.** The full chain reproduces
  `E[R_k|Sol]` to `err=0` (exact, `p=41` and `p=73`).

- **(b) The census identity is CORRECT [THM]; its "`O(1)` bad-`ν` per row" is CONJECTURAL, not
  proved.** `Σ_ν|W(η,ν)|⁴ = p·T₂^η`, `|T₂^η|≤E⁺(μ_n)` (verified to machine precision). But
  `#{ν:|W(η,ν)|≥θn} = O(1)` needs `E⁺(μ_n)=O(n²)`, which is **measured** (`≈3–4 n²`) but only
  **conjectural**; the banked MRSS bound `E⁺≪n^{49/20}` yields `#bad ≤ n^{9/20}/θ⁴` per row —
  sub-trivial, **not** `O(1)`. (Independently found by direction B §5b.)

- **(c) The census MECHANISM as written FAILS.** Its load-bearing step "at most `O(1)` factors of
  any term are bad" is **FALSE**: for a bad frequency `ξ` (one with `jξ∈B_η`), the monomial with all
  `|j_i|=1` has **all `2k`** mixed factors bad — up to `2k`, not `O(1)` (verified, PART D). And the
  measured maximum of `|W(η,ν)|` sits at **`ν=0`** (the pure Gauss period), so the "bad mixed sums"
  the census tries to census are really the unshifted Gauss factors.

- **(d) The CONCLUSION ("works for many parameters") is partly rescuable — but by a different lever,
  and it is `κ−k`, not `κ`, that matters.** The correct lever is the **forced pure-Gauss factors**:
  in `R_k` only `2k` of the `2κ` atoms are ever signed-picked, so **`≥2(κ−k)` atoms are unpicked**
  and each contributes a factor `Ĝ(η)=½W(η,0)`. This gives the **tight** bound (verified `=1.0000`):
  > **`|T(η,ξ)| ≤ (2κ)^{2k} h^{2k} |Ĝ(η)|^{2(κ−k)}` for every `η,ξ`.**  **[THM, verified tight]**

  Bounding the `≤2k` shifted factors *trivially* (by `h`) and summing, the whole `η≠0` correction is
  controlled by `Σ_{η≠0}|Ĝ(η)|^{2(κ−k)} = p·E_{κ−k}^+(μ_h)−h^{2(κ−k)}` — the **(κ−k)-fold additive
  energy of the UNSHIFTED subgroup `μ_h`**, i.e. by `θ₀':=max_{η≠0}|Ĝ(η)|/h`. This needs **no**
  mixed-sum bound and **no** census.

- **(e) Net.** `E[R_k|Sol]=(1+o(1))E[R_k|free]` holds for **`κ−k > log p / (2 log(1/θ₀'))`**.
  `θ₀'<1` is measured (`0.38–0.93`, field-dependent) and, **unconditionally via BGK** (the *unshifted*
  subgroup-sum estimate, `|μ_h|≍√p>p^{1/2}`), `θ₀'≤h^{−δ'(1/2)}<1`, so **`κ−k>1/δ'(1/2)` (a large
  `p`-independent constant) suffices unconditionally**; with the measured constant, `κ−k≳log p`.
  This is close to brainstorm A's "`κ≥C log p`" headline — but the mechanism is the forced Gauss
  factors + BGK-unshifted, **not** the census on mixed sums, and the census's own sub-claims are
  false/conjectural. **It does NOT touch the prize face** `R_3≤Cs³` (`κ=k=3`, zero forced Gauss
  factors: bound (C) is `ratio=1`, no saving — verified).

---

## 1. (a) The `E[R_k|Sol]` expansion, re-derived from scratch

Detect the LO relation and the constraint by additive characters (`1[x=0]=p^{-1}Σ e_p(·x)`):

```
R_k(ρ) = (4^k/p) Σ_ξ C_ξ(ρ)^{2k},                 C_ξ = A_ξ(c)+A_ξ(c'),  A_ξ(c)=Σ_i f_ξ(c_i),
E[R_k|Sol] = (4^k /(p² |Sol|)) Σ_η Σ_ξ T(η,ξ),
T(η,ξ) = Σ_{j=0}^{2k} C(2k,j) Φ_j(η,ξ) Φ_{2k−j}(−η,ξ),
Φ_j(η,ξ) = Σ_{a: Σa_i=j} mult(j;a) Π_{i=1}^{κ} L(η,ξ,a_i)       (κ slots),
L(η,ξ,m) = 2^{−(m+1)} Σ_l C(m,l) W(η,(m−2l)ξ),      L(η,ξ,0)=Ĝ(η).
```

The half-sum over reps completes for free (cos^m even, at every `m`), so only the `w=2` object
`W(η,ν)` appears (this reproduces `conditioned_Rk_route.md` §7 I1/I2). **Frequency structure verdict:
CORRECT and complete.** Within one term: one shared `η`; `c'`-side is the conjugate row `−η`
(`W(−η,ν)=conj W(η,ν)`, `W` even in `ν`); every `ν=jξ`, `|j|≤a_i≤2k`. Two free frequencies only
(`p²` pairs), everything else combinatorial. Chain check: `E[R_k|Sol]` via this formula `=` brute
force, **`err=0`** at `(p,n,κ,k)=(41,8,2,1)` and `(73,8,3,1)`. **No independent-frequency terms
exist** — the failure mode brainstorm A flagged as fatal does not occur; the failure is elsewhere.

## 2. (b) The census lemma — clean proof, and its silent hypothesis

**Lemma (census, 5 lines).** For every `η`,
```
Σ_ν |W(η,ν)|⁴ = Σ_ν Σ_{r1,r2,r3,r4} e_p(η(r1²+r2²−r3²−r4²)) e_p(ν(r1+r2−r3−r4))
             = p Σ_{r1+r2=r3+r4} e_p(η(r1²+r2²−r3²−r4²)) = p·T₂^η,   |T₂^η| ≤ E⁺(μ_n).
```
By Chebyshev, `#{ν:|W(η,ν)|≥θn} ≤ p·E⁺(μ_n)/(θn)⁴`. **[THM]**, verified to machine precision
(`ident_err ≤ 4·10⁻⁶`, floating). MRSS citation, exact:

> B. Murphy, M. Rudnev, I. D. Shkredov, Yu. N. Shteinikov, *On the few products, many sums problem*,
> J. Théor. Nombres Bordeaux **31** (2019) 573–602 (arXiv:1712.00410): for multiplicative
> `Γ⊆𝔽_p^×`, `|Γ|≤√p`,  `E(Γ) ≪ |Γ|^{49/20} log^{1/5}|Γ|`.

**The gap.** `E⁺≪n^{49/20}` gives `#bad ≤ (C/θ⁴)·p·n^{49/20−4} = (C/θ⁴)·p^{9/40}` per row at
`n²≍p` — this **grows**, it is not `O(1)`. `#bad=O(1)` per row needs `E⁺(μ_n)=O(n²)`, which is
**measured** (`E⁺/n² = 2.6, 3.6, 3.7, 3.3, 3.9, 4.1` for `n=8…256`) but is the strong
"subgroup-is-additively-Sidon" conjecture, **not** MRSS. Global control is unconditional and exact,
`Σ_{η,ν}|W|⁴ = p²(2n²−n)` (verified, `glob/(p²·2n²)→1`; = direction B Thm 4's total), but it only
caps the **total** bad set at `O(p)`, i.e. `O(1)` per row *on average* — with no per-row guarantee.

## 3. (c) Where the mechanism breaks, and the correct lever

**Break 1 — "`O(1)` bad factors per term" is false.** Measured (PART D, `p=1153`): `max_ν|W(1,ν)|/n
= 0.624`, attained **at `ν=0`**, and `B_η(θ=0.5)={0}`. A term at `ξ` with `jξ∈B_η` can have up to
`2k` bad factors (all `|j_i|=1`, `ξ∈B_η`). Bounding those `2k` factors trivially loses `(1/θ)^{2k}`
and there is no `θ`-saving on them — the census gives no control of the exceptional set beyond its
existence.

**Break 2 — the max of `|W|` is the pure Gauss period, not a "mixed" sum.** In every measured row,
`max_ν|W(η,ν)| = |W(η,0)| = 2|Ĝ(η)|`: `maxmix = θ₀'` identically (columns coincide, PART E/F). So
the object the census must control is the **unshifted** sum `Ĝ(η)` — which is precisely the factor
the forced-Gauss argument bounds, and which is **BGK-tractable** (unlike the shifted/mixed wall).

**The correct lever (bound C).** Only `2k` of the `2κ` atoms are ever signed-picked in `R_k`, so
`≥2κ−2k` atoms are unpicked; an unpicked atom contributes only `Σ_{c∈μ_h}e_p(ηc)=Ĝ(η)` through the
constraint. Every monomial of `T(η,ξ)` therefore carries `≥2(κ−k)` factors `Ĝ(η)` and `≤2k` shifted
factors `L(η,ξ,m≥1)` (`|L|≤h`). With `|Ĝ|≤h` and `Σ|coeff|=(2κ)^{2k}`:
> **`|T(η,ξ)| ≤ (2κ)^{2k} h^{2k} |Ĝ(η)|^{2(κ−k)}`  for all `η,ξ`.  [THM]**

Verified **tight** (`max_{η,ξ}` of `|T|/RHS = 1.0000`) in all of `(1153,32,·)`,`(4289,64,·)`.

**Assembly.** `|Sol|=(1/p)Σ_η|Ĝ(η)|^{2κ}≈h^{2κ}/p` (for `κ>1/δ'`). Summing (C) over the `p` values
of `ξ` and over `η≠0`:
```
|E[R_k|Sol] − E[R_k|free]|  ≤  4^k (2κ)^{2k} · [ p·E_{κ−k}^+(μ_h)/h^{2(κ−k)} − 1 ],
```
where `E_m^+(μ_h)=#{Σ_1^m c = Σ_1^m c' : c,c'∈μ_h}` is the **(κ−k)-fold additive energy of the
unshifted subgroup**. Crudely `Σ_{η≠0}|Ĝ|^{2m} ≤ p(θ₀' h)^{2m}` (`θ₀'=max_{η≠0}|Ĝ|/h`) gives
```
|E[R_k|Sol] − E[R_k|free]| / E[R_k|free]  ≲  4^k (2κ)^{2k} · p · θ₀'^{2(κ−k)}  =  o(1)
        ⇔   κ − k  >  log p / (2 log(1/θ₀')).
```
**Where `κ−k` enters:** the exponent `2(κ−k)` is the number of forced Gauss factors. `k=κ` (prize)
⇒ exponent `0` ⇒ bound (C) is `ratio 1` ⇒ **no saving**. The saving is entirely in `κ−k>0`.

**`θ₀'<1`:** (i) **measured** `θ₀'=0.93,0.76,0.62,0.49,0.38,0.44` (`n=8…256`) — `<1` but
field-dependent (the Fermat prime `p=65537` jumps back up to `0.44`, the "structured prime" effect);
(ii) **unconditional (BGK):** `Ĝ(η)` is the *unshifted* additive sum over `μ_h`, `|μ_h|≍√p>p^{1/2}`,
so Bourgain–Glibichuk–Konyagin gives `|Ĝ(η)|≤h^{1−δ'}`, `δ'=δ'(1/2)>0`. Hence `θ₀'≤h^{−δ'}` and
**`κ−k>1/δ'(1/2)` (a large `p`-independent constant) makes `p·θ₀'^{2(κ−k)}=p^{1−δ'(κ−k)}→0`
unconditionally.** (This is the "unshifted only" reach the discussion-log §1 already records for BGK;
it does **not** cross the shifted/mixed `√p` wall, which never enters because the `≤2k` shifted
factors are bounded trivially.)

## 4. (d) Numeric exact test (`experiments/censusA_verify.py`)

Full `(η,ξ)`-sum `E[R_k|Sol]` vs `E[R_k|free]`, exact:

| `p` | `n` | `κ` | `k` | `κ−k` | `E[R_k\|Sol]` | `E[R_k\|free]` | `δ_N=ratio−1` | `θ₀'` | bound(C) tight? |
|---|---|---|---|---|---|---|---|---|---|
| 1153 | 32 | 4 | 1 | 3 | 26.695 | 23.000 | **+0.161** | 0.624 | `=1.0000` |
| 1153 | 32 | 4 | 2 | 2 | 1933.16 | 1440.73 | **+0.342** | 0.624 | `=1.0000` |
| 1153 | 32 | 6 | 2 | 4 | 4855.54 | 4624.07 | **+0.050** | 0.624 | `=1.0000` |
| 4289 | 64 | 4 | 1 | 3 | 21.297 | 19.500 | **+0.092** | 0.486 | `=1.0000` |
| 4289 | 64 | 6 | 2 | 4 | 2973.84 | 2939.66 | **+0.012** | 0.486 | `=1.0000` |

Readings: (1) `δ_N(R_k)` is **positive** (conditioning inflates the FJLS energy `R_k`) but **shrinks
monotonically with `κ−k` and with `n`** — exactly the `θ₀'^{2(κ−k)}` decay. `κ−k=2` is the worst
(`+0.34`); `κ−k=4` at `n=64` is `+0.012`. (2) This does **not** contradict the corpus's
`δ_N(S)≤0`: `S` (each atom signed once, `κ=k`) is a different object from `R_k` (`2k` picks with
repetition). (3) The census absolute-value bound on the correction over-counts the signed truth by
`2–4×` at these sizes (`census|·|/free` vs `signed/free`), confirming direction C's reading that the
critical content is **signed cancellation**, discarded by any `|·|`/census bound.

Census facts (PART E/F): `E⁺(μ_n)/n²∈[2.6,4.1]` (Θ(n²) measured, conjectural vs MRSS `n^{0.45}`);
identity `Σ_ν|W|⁴=pT₂^η` to machine precision; `Σ_{η,ν}|W|⁴/(p²2n²)→1`; `max_ν|W(η,ν)|` at `ν=0` in
every row; `#bad(θ=0.5)` per row `= 8.8,3.9,0.32,0,0,0` → the pointwise max bound *holds empirically*
for `n≥64` at `θ=0.5` (so the census never even triggers where it was supposed to help).

## 5. (e) Tower consumption & FJLS compatibility

- **FJLS Thm 1.4 hypothesis is `80kM ≤ n_atoms = 2κ`, i.e. `κ ≥ 40kM`**, so the FJLS→`δ_N` route
  **intrinsically uses `κ−k ≈ κ` large** — the exact regime where bound (C) delivers. So the
  corrected mechanism is *compatible* with FJLS: `[bound (C)+BGK, κ−k>1/δ'] ⇒ E[R_k|Sol]=(1+o(1))free
  ⇒ (FJLS) ⇒ δ_N=o(1)` for the **high-order** moments.
- **But the fold tower for the prize consumes `κ=3`** (`R_3(μ_s)≤Cs³`). At `κ=3`: FJLS needs
  `80kM≤6`, **impossible for `k,M≥1` (vacuous)**, and `κ−k=0` (`k=κ=3`) ⇒ bound (C) gives no saving.
  So neither FJLS nor the forced-Gauss lever reaches the prize. The mechanism closes **per-rung
  `δ_N` for high moments** (`κ≳log p`), which is *not what the prize needs* (`κ=3`). High-moment
  `R_κ` control feeds `R_3` only through lossy Hölder — the corpus already treats faces 9/10 as
  separate. **No rung of the prize tower needs `κ≥C log p`; the prize needs the `κ=3` face, untouched.**

## 6. What is closed / not closed

- **[DERIV+verified, near-theorem]** `E[R_k|Sol] = (1+o(1))·E[R_k|free]` for `κ−k > 1/δ'(1/2)`
  (unconditional, BGK) or `κ−k > log p/(2log(1/θ₀'))` (measured `θ₀'`). Ingredients: bound (C)
  [THM, verified tight] + BGK unshifted subgroup sum [FACT-L] + `|Sol|` asymptotics. **Sidesteps the
  mixed-sum `√p` wall entirely** (shifted factors bounded trivially).
- **[REFUTED]** brainstorm A's specific census claims: "`O(1)` bad factors per term" (false, up to
  `2k`); "`O(1)` bad-`ν` per row unconditionally" (needs conjectural `E⁺=O(n²)`; MRSS gives only
  `p^{9/40}` per row).
- **[OPEN / UNTOUCHED]** the prize face `R_3≤Cs³` (`κ=k=3`): zero forced Gauss factors, `θ₀'`-lever
  vacuous. Reducing `κ−k=3` (`E_3^+(μ_h)` near-random) to a *clean constant* would itself need a
  subgroup 6th-additive-moment bound of the same difficulty class (though *unshifted*, hence strictly
  easier than the mixed prize object).

## 7. External-literature statements needed (exact, for search)

1. **[load-bearing, used]** BGK unshifted subgroup exponential sum at the critical size. *Exact
   statement to confirm:* "For `H≤𝔽_p^×` with `|H|≥p^{1/2}` and `(a,p)=1`,
   `|Σ_{x∈H} e_p(ax)| ≤ |H|^{1−δ'}` with an **effective** `δ'=δ'(1/2)>0`." Source:
   Bourgain–Glibichuk–Konyagin, *J. London Math. Soc.* **73** (2006) 380–398; Bourgain–Konyagin
   C.R. Acad. Sci. 2003. **Need: the explicit value (or a lower bound) of `δ'(1/2)`** to make
   `κ−k>1/δ'` concrete.
2. **[would upgrade (b), currently conjectural]** `E⁺(μ_n)=O(n²)` for a 2-power subgroup at `|μ_n|≍√p`
   (measured `≈4n²`). Best banked is MRSS `n^{49/20}`. *Search:* Shkredov subgroup additive energy
   post-2024; any `n^{2+o(1)}` additive-energy bound for multiplicative subgroups at `√p`.
3. **[would give the sharp `κ−k` threshold]** Near-random higher additive energy of a subgroup:
   `E_m^+(μ_h)=(1+o(1))h^{2m}/p` (equivalently `Σ_{t≠0}|Σ_{x∈μ_h}e_p(tx)|^{2m}=o(h^{2m})`) for fixed
   `m≥3`, `|μ_h|≍√p`. *Search:* subgroup Vinogradov / Bourgain–Garaev multilinear; Shkredov higher
   energies `E_k` of subgroups.

## 8. Cross-references

- Direction B (`uline_energy_attempt.md` §5b, Thm 4 ray identity) **independently** re-derives the
  census `#bad` accounting and confirms `E⁺=O(n²)` is the conjectural input, not MRSS — its exact
  4th-moment identity `Σ_{η,ν}|W|⁴=p²(2n²−n)` is the `glob` check here.
- Direction C: the critical-regime rung is **signed cancellation, not per-twist smallness** —
  matches PART D/§4 here (the `|·|`/census bound over-counts the signed truth `2–4×`; the census
  destroys the very cancellation that makes `δ_N` small).
