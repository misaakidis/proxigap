# THE PRIZE — ROUND 395 (analytic; the drop to rung 0, then the second ultrametric): **yes — the MCA coset solves by dropping to the rung-0 dimension: the union-weight-coupled `m = 2` interleaved coset is ONE word over the squared alphabet `𝔽²`, so T5-dust IS T3-dust with vector symbols — the rung ladder counts challenges and is blind to the alphabet — and 393-A/B hold verbatim (same MDS distance, `d > r` packing, one window determines at most one PAIR); in the machine's own currency (windows/sets, where the antichain machinery is native) the coupling constant is therefore exactly `1`: a pair spends the same window a single spends, the free product `M_k^2` can never enter through the window count, and 394-D's linear branch is *derived*, not assumed; the scheduled stratum couples with constant exactly `1` because Vandermonde's identity IS the unfold; and the p-adic ultrametric — axioms 3 and 5 alone — gives the fold's accident law: accidents are never one-sided, every accident grounds through a square-point tie on its dyadic path, and factor accidents at admissible primes are simple, so the dirt scalar counts multiplicity-free ties** — **(395-A, the drop, proved)** write the folded pair as one word `V = (v_e, v_o) : μ_{n_k} → 𝔽²` and the codeword pairs as the interleaved code `𝒞_k^{(2)} = 𝒞_k ⊕ 𝒞_k ⊆ (𝔽²)^{n_k}`; vector Hamming weight = union weight *exactly*, `𝒞^{(2)}` has the same minimum distance `d_k = n_k - κ_k + 1`, and the coupling radius `R = n_k - s'` satisfies `R < d_k`: **`I_k` is the low-weight coset multiplicity of `𝒞^{(2)}` at radius `R` — a rung-0 object, the base species over the squared alphabet** — and subtraction + the distance floor are alphabet-free, so 393-A (`d > r` packing, disjoint unique-decoding balls) and 393-B (every `κ_k`-window determines at most one element — here one *pair*) hold verbatim; **(395-B, window currency, proved)** a window certifying a pair certifies each coordinate, so pairs inject into the *intersection* of the coordinates' certifying-window families: `\;I_k ≤ \min(\hat W_k(v_e), \hat W_k(v_o))\;` — the coupling constant in window currency is `1`, and the ledger's window bounds (the 392-C solvable-set machine) apply to pairs unchanged; **(395-C, the two exact ends, proved)** the fold is a parity bijection of positions, so the *sum*-coupled support census of level-`k` pairs is the level-`(k+1)` binomial line — `\;\sum_w \binom{n_k}{w}\binom{n_k}{R'-w} = \binom{n_{k+1}}{R'}\;` (Vandermonde = the unfold): the scheduled stratum couples with constant exactly `1`; and at the other end the coincident-support fibre costs exactly `1` (puncture at `\mathrm{supp}(v_e - c_e)`: `≥ s' ≥ κ_k` positions remain, `c_o` is determined), with the general fibre `≤ \binom{n_k - w}{R - w}` — the layer-cake `\;I_k ≤ \sum_w M_k^{=w}\binom{n_k-w}{R-w}`; **(395-D, the second ultrametric, proved)** evaluate the fold norm form `P(y) = D_e(y)^2 - y\,D_o(y)^2` at `y ∈ μ_{n_k}` and read it through `v_p` using only multiplicativity (`v_p(D^2) = 2v_p(D)`) and the strong triangle inequality: if exactly one of `D_e(y), D_o(y)` is `≡ 0 \pmod p` the valuations differ (`≥ 2` against `0`) and the ultrametric *equality case* forces `v_p(P(y)) = 0` — **one-sided accidents never create an accident above**; so `p \mid P(y)` only if (a) both halves are accidental (descend one level) or (c) both are `p`-units and `y ≡ (D_e/D_o)^2` — the square-point **tie**, which is 393-C's square-root rationality constraint, root-capped per line; descent grounds at the horizon where `v_p = 0` exactly (2-power norms, 136-B; axioms 1–2 are the definiteness that ends it), so **every accident is witnessed by a tie at some level of its dyadic path**, and the archimedean box makes factor accidents **simple** (`|N(D)| ≤ 2^{448} < 2^{508} ≤ p^2 ⟹ v_p(D) ≤ 1`): the dirt `N_0(p)` counts multiplicity-free ties; **(395-E, the budget at the prize)** `n_k = 128, κ_k = 64, s' = 66, R = 62 < 65 = d_k`; windows `\binom{128}{64} = 2^{124.4}`; with coupling `= 1` in window currency the linear branch of 394-D is the operative one and the telescoped total stays `2^{124.15}(1+o(1)) < 2^{127}` — the dial no longer turns on an unproved coupling strength but on the single-word window census `\hat W_k`, which is exactly the two identification steps already on the ledger (the solvable-set determinant and T3-dust)

**2026-08-19.** Analytic; no computation beyond binomial arithmetic. Answers "drop the MCA coset
to the rung-0 dimension" (yes — 395-A/B/C) and "attempt the ultrametric nesting with the p-adic
norm at rung 1" (395-D). Sources: 390–394, 393-A/B/C verbatim, 392-C's machine, 136-B, R365's
fibre degeneracy, R139/335-G.

---

## 1. 395-A — the drop to rung 0 [proved]

By 394-C, `I_k` counts codeword pairs `(c_e, c_o) ∈ 𝒞_k^2` with

> `\;\bigl|\,\mathrm{supp}(v_e - c_e)\ ∪\ \mathrm{supp}(v_o - c_o)\,\bigr| \;≤\; R = n_k - s',\qquad s' ≥ κ_k.`

Package the pair as **one word over the squared alphabet**: `V = (v_e, v_o)` with values in
`𝔽²`, candidates in the interleaved code `𝒞_k^{(2)} = 𝒞_k ⊕ 𝒞_k`. Three observations, each
one line:

* **union weight is vector Hamming weight**: a position is in the union iff the pair value
  there is `≠ (0,0)`;
* **the distance survives**: a nonzero pair has a nonzero coordinate, whose support the union
  contains — `d(𝒞^{(2)}) = d_k = n_k - κ_k + 1`, and `R ≤ n_k - κ_k - 2 < d_k`;
* **determination survives**: values on any `κ_k` positions determine both coordinates
  (degree `< κ_k` each).

So `I_k` **is** the base species — the maximum low-weight coset multiplicity of 393-D — over
alphabet `𝔽²` instead of `𝔽`. Rungs count *challenge dimensions* (394-A), and a coupled pair
has none: it is a word. The rung ladder is blind to the alphabet, and the drop that closed the
lines (collapse → words) closes the pairs by *renaming* them. In particular 393-A and 393-B
hold verbatim: distinct elements of the pair-coset ball differ by a nonzero pair-codeword, so
their mutual (union-)distance is `≥ d_k > R` — a `d > r` packing with disjoint unique-decoding
balls — and two distinct elements share at most `κ_k - 1` common zero-positions:

> **Lemma (one window, one pair).** Every `κ_k`-subset of positions determines at most one
> element of the pair-coset ball. *Proof: subtraction, degree `< κ_k`.* ∎

## 2. 395-B — window currency: the coupling constant is 1

A window `W` (a `κ_k`-set on which the vector word matches the candidate) certifies `c_e` for
`v_e` **and** `c_o` for `v_o`. Hence the (lex-first-window) assignment is an injection

> `\;\{\text{pairs}\}\ \hookrightarrow\ \{\text{windows certifying } v_e\}\ ∩\ \{\text{windows certifying } v_o\},\qquad I_k ≤ \min\bigl(\hat W_k(v_e),\, \hat W_k(v_o)\bigr),`

where `\hat W_k` is the **single-word certifying-window census**. This is the decisive
structural fact the 394-D budget was missing: the machine's native currency is sets (392-C —
strays inject into solvable windows; the boundary tower, surgery, ladder, and Markov all run
on windows), and **in window currency a pair costs exactly what a single costs**. The free
product `M_k^2` cannot enter through any window count. 394-D's dichotomy is settled on the
linear side *structurally*: `I_k` is bounded by a rung-0 census that the ledger already owes
for other reasons.

## 3. 395-C — the two exact ends [proved]

**Scheduled end (constant exactly 1).** The fold is a parity bijection of *positions*
(`μ_{n_{k+1}} ≅ μ_{n_k} × \{e,o\}`), so upstairs supports of size `R'` are exactly pairs of
downstairs supports with `|S_e| + |S_o| = R'`:

> `\;\sum_{w} \binom{n_k}{w}\binom{n_k}{R'-w} \;=\; \binom{n_{k+1}}{R'}\;` — **Vandermonde's identity is the unfold.**

The sum-coupled pair census of the binomial (scheduled) species at level `k` *is* the binomial
line at level `k+1` — no leak, no polynomial factor; the ladder's doubling law
`c_{k+1} ≈ 2c_k - \tfrac12\log_2 n_k` (394-D) is this identity's Stirling shadow. And the
three nonzero states of a pair value — `(≠0, 0), (0, ≠0), (≠0, ≠0)` — are **the ternary
alphabet**: R365's fibre degeneracy (`4` preimage states collapsing to `3`, `\{both\} = \{neither\} = 0`)
is the pair-support statistic of this same drop. The campaign's ternary laws were the rung-0
shadow of the `m = 2` coupling all along.

**Coincident end (constant exactly 1).** Fix `c_e` with error support `S_1`, `|S_1| = w`. The
union constraint forces `\mathrm{supp}(v_o - c_o) ⊆ S_1 ∪ E` with `|E| ≤ R - w`; puncturing at
`S_1 ∪ E` leaves `≥ n_k - R ≥ s' ≥ κ_k` positions, which determine `c_o`. Fibre
`≤ \binom{n_k - w}{R - w}`; at `w = R` (coincident supports) the fibre is `1`. Layer-cake:

> `\;I_k \;≤\; \sum_{w=0}^{R} M_k^{=w}\,\binom{n_k - w}{R - w}\;` — geometric in the slack, free at slack zero.

## 4. 395-D — the second ultrametric: p-adic nesting at rung 1 [proved]

The 2-adic place built the tree (`v_𝔮(1-ζ_{2^k}) = 2^{8-k}` — *everything* ties: maximal
nesting, the structure). The **p-adic place polices accidents**, with the same two axioms in
the opposite role. Only multiplicativity (axiom 3: `v_p(D^2) = 2v_p(D)`) and the strong
triangle inequality (axiom 5, with its equality case when valuations differ) are used;
axioms 1–2 (definiteness) are what grounds the descent.

Evaluate the fold norm form at `y ∈ μ_{n_k}`: `\;P(y) = D_e(y)^2 - y\,D_o(y)^2`, `v_p(y) = 0`.

* **No one-sided accidents.** If exactly one of `D_e(y), D_o(y)` is `≡ 0 \pmod p`, the two
  terms have valuations `≥ 2` and `= 0`: distinct, so `v_p(P(y)) = 0` — the isosceles equality
  *forbids* the mixed case from ever creating an accident above. (This is the lemma the
  Euclidean triangle inequality, axiom 4, cannot give.)
* **Trichotomy.** `p \mid P(y)` forces (a) **both** halves accidental — descend one level; or
  (c) both `p`-units and `y ≡ (D_e(y)/D_o(y))^2 \pmod p` — the **square-point tie**, which is
  precisely 393-C's square-root rationality constraint, and is root-capped per line (`≤ 127`
  at the top) by the parity nonvanishing (390-D).
* **Grounding.** At the horizon the ledger values are Vandermonde-type with 2-power norms
  (136-B): `v_p = 0` exactly for every odd `p`. So case (a) cannot recurse forever: **every
  accident is witnessed by a tie at some level of its dyadic path.**
* **Simplicity.** For ledger factors, `|N(D)| ≤ 128^{64} = 2^{448} < 2^{508} ≤ p^2` gives
  `v_p(D) ≤ 1`: factor accidents at admissible primes are **simple**. The dirt scalar
  `N_0(p)` therefore counts *multiplicity-free ties* — distinct configurations, no weights —
  which simplifies the dust-list lemma's target.

Two ultrametrics, one lemma, opposite verdicts: at `𝔮` everything ties (that is why the
domain is smooth); at `p` almost nothing ties, and what ties is simple (that is why the field
is safe).

## 5. 395-E — the prize numbers

Top fold: `n_k = 128, κ_k = 64, s' = 66, R = 62 < 65 = d_k` — the `d > r` packing holds with
three points to spare, and determination holds with two (`n_k - R = 66 ≥ 64`). Windows:
`\binom{128}{64} = 2^{124.4}`, the same crystal the scheduled ladder fills at `2^{124.15}`.
With the coupling constant `1` in window currency, 394-D's **linear branch is the operative
one**: telescoped total `2^{124.15}(1 + o(1)) < 2^{127}`, margin `≈ 2.85` bits, now resting
not on an assumed coupling strength but on the **single-word window census** `\hat W_k` — that
is, on exactly the two identification steps the ledger already carries (392-C's solvable-set
determinant, and T3-dust for the directions). The dial of 394-D is closed as a *structural*
question; what remains is the same rung-0 census that was already the base.

## 6. Status

```
395-A  PROVED: I_k = low-weight coset multiplicity of the interleaved code C+C at radius
       R = n_k - s' < d_k, over alphabet F^2.  T5-dust IS T3-dust over the squared alphabet;
       393-A (d > r packing) and 393-B (one window, one element) hold verbatim for pairs.
395-B  PROVED: pairs inject into certifying windows of EITHER coordinate -- coupling
       constant 1 in window currency; M_k^2 cannot enter through any window count; 394-D's
       free branch is structurally excluded there.
395-C  PROVED: scheduled species couple with constant exactly 1 (Vandermonde = the unfold);
       coincident-support fibres cost 1; layer-cake I_k <= sum_w M^w * C(n-w, R-w).  The
       3 nonzero pair-states are the ternary alphabet (R365's 4 -> 3 explained).
395-D  PROVED: p-adic nesting -- no one-sided accidents (strong triangle, equality case);
       accident => joint descent or square-point tie; descent grounds at v_p = 0 (136-B);
       factor accidents simple (norm box < p^2).  Dirt = multiplicity-free ties.
395-E  BUDGET: linear branch operative; 2^124.15(1+o(1)) < 2^127 with coupling derived.
OPEN   The single-word window census W-hat_k (= 392-C's solvable-set determinant + T3-dust,
       level-uniformly), the per-prime N_0(p), the n = 8 base enumeration.
```

## Fences

395-A/B/C are proved as stated; they bound `I_k` by rung-0 censuses but do **not** bound those
censuses — `\hat W_k` (the certifying-window count of a single dust word) is the object the
ledger still owes, via 392-C's solvable-set determinant and T3-dust, and it must be written
level-uniformly (the `s' ≥ κ_k` dust shape under folding is asserted from the rate-`1/2`
schedule, not yet re-derived per level). The layer-cake's middle is controlled only if the
census weight-profile is geometric — for the scheduled species this is exact, for dust it is
the standing hypothesis of the tower, so the induction is self-consistent but not closed.
395-D's simplicity is proved for ledger *factors*; the tie's own tangency (multiplicity of the
root `y` mod `p`) is a codimension-2 condition routed to the dirt scalar, not bounded here.
`N_0(p)` per prime is untouched by both arms. No experiments run.

**The prize is not proved.** But the last assumed constant is gone: the coupling was never a
new species — it was the base species wearing the squared alphabet, one window pays for the
pair, the scheduled stratum couples at exactly `1` by Vandermonde, and at every admissible
prime the fold's accidents are simple ties on a grounded descent. The universal half now owes
only its own base: one window census, one dirt integer, one finite floor.
