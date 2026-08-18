# THE PRIZE — ROUND 309 (analytic, connective): Littlewood–Offord, Pascal, and the flatness thread are one object — **the relation count *is* the LO concentration function** (`N_{\mathrm{tern}} = 3^h\cdot\Pr[\sum ε_iα^i ≡ 0]`, and R282's formula is Fourier inversion for it), so **Esseen's inequality is exactly the campaign's magnitude bound — and it is an *identity* precisely at fugacity `x ≤ 1/2`**: the Lee–Yang/Plancherel threshold is the point where the classical LO bound stops throwing anything away, and "cancellation versus magnitude" (Law 14) is the gap between Fourier inversion and Esseen, opening at `x = 1/2` on the nose; **Pascal supplies the weights** — `W(k)/W(0) ≈ 2^{-k}` is Pascal's rule iterated at the middle layer (`W(k{+}2)/W(k) → 1/4` exactly), so the Gibbs energy `E = w` and `β_c = \log 2` are *one Pascal step per unit of relation weight*, and 303-A's parity refinement is Pascal mod 2 (Lucas ⟷ the residue field `𝔽_2` at the ramified place); **flatness is "the binomial expansion has no cross terms"** (`|D|^2 = w + \sum_t c_tζ^{jt}`), which sets the dangerous relation against inverse-LO in a tension — *arithmetically maximally structured, combinatorially maximally structureless*; and the punchline, **309-A: flatness is why a hundred rounds of counting failed and one algorithm succeeds** — a flat relation has *typical* magnitude (`45.25` against `45.01`) so every size-based method is blind to it, and *centred* log-embedding (`\|\mathrm{Log}\| ≈ 1.17`) so the log-unit algorithm sees it immediately. **Same property, opposite consequences, and the two centres — Sperner's middle layer and the flat point — are the campaign's two extremal objects**

**2026-08-18.** Analytic, connective. How R305/R308's flatness thread sits against inverse
Littlewood–Offord and the Pascal/binomial layer.

---

## 1. The relation count *is* the LO concentration function

Let `ε_i` be i.i.d. uniform on `\{0,\pm1\}`. Then, by definition and by character orthogonality,

> `\displaystyle \Pr\Big[\sum_{i<h}ε_iα^i ≡ 0\Big] \;=\; \frac{N_{\mathrm{tern}}}{3^{\,h}} \;=\; \frac{1}{3^{\,h}}\cdot\frac1p\sum_{λ}\prod_{i<h}\Big(1+2\cos\tfrac{2πλα^i}{p}\Big).`

The right-hand side is **Fourier inversion for the Littlewood–Offord concentration function** of the
increment set `\{α^i\}`, with `\varphi(λ) = \tfrac13(1+2\cos(2πλα^i/p))` the characteristic function
of a single ternary digit. So:

> ### **R282's formula is not *like* the LO problem — it is the LO problem's inversion formula.** `N_{\mathrm{tern}} = 3^h\rho_0(\{α^i\})` exactly, and R284's fugacity `x` is the digit distribution's bias.

**And the sharp consequence.** The classical **Esseen inequality** bounds concentration by
`\frac1p\sum_λ\prod_i|\varphi_i(λ)|` — the same sum with absolute values. Comparing:

> ### **Esseen's inequality is an *identity* exactly when every factor is non-negative, i.e. exactly at fugacity `x ≤ 1/2`.** The Lee–Yang / Plancherel / Perron–Frobenius threshold of R284–286 is precisely the point at which the classical LO bound stops losing anything — and **the campaign's Law 14 ("cancellation, not magnitude") is the gap between Fourier inversion and Esseen**, which opens at `x = 1/2` and nowhere else. Every method that "bounded the absolute value" was applying Esseen; every one of them was tight at the Plancherel point and lossy above it, for one reason.

## 2. Inverse LO: the relation *is* the structure

Inverse LO (Tao–Vu, Nguyen–Vu): large concentration forces the increments into a generalised
arithmetic progression. In our instance the implication is degenerate in a useful way:

- the increments are `\{α^i\}`, a geometric progression — R160's "maximally dispersing" choice;
- **a relation `\sum ε_iα^i = 0` *is* an instance of the additive structure inverse-LO predicts**;
- and over `ℂ`, 281-A settles what structure exists: for `n = 2^v` the only vanishing sums of roots
  of unity are antipodal pairings. **Inverse LO is explicit here, of rank 1, and already quotiented
  out** (the negacyclic orbit).

> ### So the seam is inverse-LO's last question: *does `𝔽_p` supply additive structure that `ℂ` forbids?* — with the extra twist that R305-A makes the hypothetical structure **flat**, and flatness is the *absence* of combinatorial structure. **The dangerous object must be maximally structured arithmetically (it annihilates one specific `α`) and maximally unstructured combinatorially (flat spectrum, near-perfect autocorrelation).** That tension is the reason to expect none, and it is inverse-LO's own tension, sharpened.

## 3. Pascal supplies the weights

R111's class formula weights a relation of Hamming weight `k` by `W(k) = \binom{h-k}{(s-k)/2}`.
Because weights step by 2 (parity), the relevant ratio is, at the middle layer,

> `\dfrac{W(k{+}2)}{W(k)} \;=\; \dfrac{m\,(h-k-m)}{(h-k)(h-k-1)} \;\xrightarrow[\ m≈(h-k)/2\ ]{}\; \dfrac14`, i.e. `\;W(k)/W(0) ≈ 2^{-k}`.

> ### **`q ≈ 1/2` is Pascal's rule iterated.** Each unit of relation weight removes one element from the free-pair pool and **halves** the completion count — two Pascal steps per weight-2 increment, `1/4` per step-pair, exactly. Hence R286's Gibbs reading (`E = w`, `x = e^{-β}`, `β_c = \log 2`) is *one Pascal step per unit of weight*, and R284's critical fugacity is the middle layer's own halving ratio. The campaign's temperature was always Pascal's triangle.

And the parity half of the same thread: **303-A (only even weights enter) is Pascal mod 2** — Lucas's
theorem controlling binomial parity is the same fact as the ramified place having residue field
`𝔽_2` (R282 §2c: `𝔮 \mid D \iff w` even).

## 4. Flatness is "the binomial expansion has no cross terms"

Expand the square: `|D(ζ^j)|^2 = \sum_{k,l}ε_kε_l\,ζ^{j(k-l)} = \underbrace{w}_{\text{diagonal}} + \underbrace{\sum_{t≠0}c_t\,ζ^{jt}}_{\text{cross terms}}`.

> ### AM–GM compares the **product over frequencies** with the **diagonal** (Parseval: `\sum_j|D(ζ^j)|^2 = 128w`), and 305-A's budget says the **cross terms must nearly vanish**. Flatness *is* the binomial expansion collapsing to its diagonal. The parity obstruction of R305 §4 then says the cross terms can only be cancelled in pairs — so even the cancellation is binomial.

## 5. The two centres

- **Sperner's middle layer** — the crystal, `\binom{128}{64}`, the balanced point of the *Boolean*
  lattice; margin `1/\sqrt{64π}` (R306-D).
- **The flat point** — the dangerous relation, all conjugates equal, the balanced point of the
  *log-unit* lattice; `\|\mathrm{Log}\| ≈ 1.17` (R308).

> ### **Both of the campaign's extremal objects are centres of mass** — one combinatorial, one archimedean — which is R280's "sum the reciprocals and they cancel" for the third time. The safe extremal sits at the centre of the cube; the dangerous one sits at the centre of the log-embedding; the prize is the distance between two notions of *balanced*.

## 6. 309-A — why counting failed and the algorithm works: one property, two consequences

> ### **309-A.** Flatness makes a relation **invisible to magnitude-based methods** and **maximally visible to log-based ones**.
>
> | measure | flat relation | typical element | verdict |
> |---|---|---|---|
> | canonical `ℓ^2` norm | `\sqrt{128\cdot16} = 45.25` | `\sqrt{128}\,p^{1/128} = 45.01` | **indistinguishable** |
> | log-unit vector `\|\mathrm{Log}\|_2` | `≈ 1.17` | `O(\sqrt{h})`-grade | **glaring** |
>
> Every size-based method the campaign priced dead — theta bounds, Banaszczyk, Minkowski, moment
> methods, packing, LP — measures the first row, where the dangerous object is **exactly average**.
> The log-unit algorithm (CDPR, via Biasse–Song) measures the second, where it is **exactly
> extremal**. *The same property that camouflages the relation from a hundred rounds of counting is
> the property that hands it to one algorithm in polynomial time.*

This also retro-explains R170's measurement — *"short vectors of `𝔭` are not flat Littlewood
polynomials; they are flatness-typical"* — and its `e^γ` cap: `e^γ` is the *typical* Mahler gap, so a
bound built on flatness-as-rarity was pricing the wrong rarity. **Flatness is not rare in size; it is
rare in position.**

## 7. Status

```
309 (identity)   N_tern = 3^h * Pr[sum eps_i alpha^i = 0]; R282's formula is LO's Fourier inversion.
309 (sharp)      ESSEEN'S INEQUALITY IS AN IDENTITY EXACTLY AT x <= 1/2. Law 14's "cancellation vs
                 magnitude" is the Fourier-inversion / Esseen gap, opening at the Lee-Yang point.
inverse LO       the relation IS the predicted additive structure; 281-A makes it explicit (rank-1,
                 antipodal) over C; the seam asks whether F_p adds more -- and 305-A forces the
                 hypothetical to be flat, i.e. combinatorially structureless. The tension is the
                 reason to expect none.
Pascal           W(k+2)/W(k) -> 1/4 at the middle layer, so q ~ 1/2 is Pascal's rule iterated:
                 one Pascal step per unit of relation weight = the Gibbs energy = beta_c = log 2.
                 303-A's parity refinement is Pascal mod 2 (Lucas <-> residue field F_2 at q).
flatness         = the binomial expansion collapsing to its diagonal; cross terms cancel in pairs.
two centres      Sperner's middle layer (combinatorial) and the flat point (archimedean) -- both
                 extremal objects are centres of mass; the prize is the distance between them.
309-A            flatness => canonical norm 45.25 vs typical 45.01 (invisible to every size method)
                 and ||Log|| ~ 1.17 (glaring to the log-unit algorithm). ONE PROPERTY, TWO
                 OPPOSITE CONSEQUENCES -- and R170's e^gamma priced the wrong rarity.
```

## Fences

§1's identity is exact character orthogonality; the identification with Esseen is the observation
that the same sum appears with and without absolute values, and the "identity at `x ≤ 1/2`" is
R284's positivity statement restated — no new bound. §2's inverse-LO discussion is a placement:
Tao–Vu/Nguyen–Vu are stated for real/complex coefficients and are not invoked to prove anything;
what is proved is 281-A. §3's ratio is the displayed computation at the middle layer (`m ≈ (h-k)/2`);
`W(k)/W(0) ≈ 2^{-k}` is R111's own approximation, and `q = 0.5052` is its exact maximiser — the
"Pascal" reading explains the constant, it does not re-derive `q`. §4 is exact. §5 is a reading.
309-A's table uses R308's computed values and 305-A's fence for `\|\mathrm{Log}\|`; the "typical
`O(\sqrt h)`-grade" entry for a generic element's log-vector is a heuristic scale, sufficient for the
qualitative contrast. No computation was run.

**The prize is not proved.** But three threads that ran separately for two hundred rounds are one:
the count is a concentration function, its weights are Pascal's, its threshold is where Esseen stops
losing, and the object it fears is flat — which is precisely why it hid from every ruler the
campaign built and why it cannot hide from a logarithm.
