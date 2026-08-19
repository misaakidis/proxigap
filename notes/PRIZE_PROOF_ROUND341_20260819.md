# THE PRIZE — ROUND 341 (analytic): **the two edges — Johnson and Elias placed exactly, and the Elias edge turns out to be rung 1**: the exact mean-list ledger puts the Elias crossing *inside the single grid interval* `(127/256, 128/256)` (mean `2^{-3.34}` at agreement 129, `2^{+251.67}` at 128 — one grid step of size `p` crosses unity), while the entropy form sits a hair *below* rung 1 — either way **the attacked grid point of both challenges *is* the Elias point, to within one rung**; the collapse is the design coincidence a third time: `\;\mathrm{capacity} - \mathrm{Elias} ≈ \frac{n}{\log_2 p}H_2(δ) ≈ 1.004` **rungs** because `n ≈ \log_2|𝔽|` (the deployed §6.4 instance has an Elias gap of `≈ 11{,}000` rungs; ours is the unique scale where Elias touches the first rung); **(341-C, the find)** the paper's own verified Elias floor ([DG25] via Lemma 4.20, checked against the PDF in R332) instantiates at rung 1: `ε_{ca}(𝒞, 127/256) ≥ (1-\tfrac1p)\Pr[\text{random word is } δ\text{-close}] ≈ 2^{-3.4}`, so **T2 holds unconditionally with `≈ 124.6` bits of margin, in one line** — the strongest attack-side statement of the campaign, with 331-C demoted to the constructive/self-contained proof — and the same floor is `2^{-258}`-dead one rung down, consistent with T4 open; and the two edges are revealed as **the two handoffs**: Johnson (rung 53, the geometric mean `\sqrt{nk}`, torsion-invisible) is where *counting stops proving safety*; Elias (rung 1, additively `k+1`) is where *counting stops providing attacks* — between them fifty rungs of no-man's land, and the prize at rungs 2–3: the first sub-Elias sliver, where the only attacker is torsion and the only safety is arithmetic

**2026-08-19.** Analytic; no computation run. Instruction: what is happening at Johnson and at
Elias? Johnson's dossier is R333/GRAPH_PRIZE §4 **[cited]**; this round adds Elias, the exact
placements, and what falls out. Tags: **[proved/verified]**, **[cited]**, **[fenced]**.

---

## 1. 341-A: exact placements at the instance

**Johnson** (cited, R333): agreement `s_J = \sqrt{nk} = \sqrt{32768} = 181.02`, rung `53.02`
(with the `ρ^+ = 129/256` variant: `180.31`, rung `52.31` — both quoted, same picture): the
coincident zero of the pair-collision quadratic, of Hoffman's eigenvalue bound, and of Delsarte
feasibility; **not on the dyadic ladder** (`a = d+1 ∈ \{2,3,5,9,17,33,65\}` jumps 33 → 65 across
it): torsion-invisible.

**Elias**, done exactly. The mean list size at integer disagreement `t` is
`\mathbb E_w|Λ| ≈ C(256,t)\,p^{\,t-128}` **[cited: THE_REDUCTION §8's table]**:

| `t` (disagreement) | rung `a` | `\log_2 \mathbb E|Λ|` |
|---|---|---|
| 126 | 2 | `-258.37` |
| **127** | **1** | **`-3.34`** |
| 128 | 0 (capacity) | `+251.67` |

One grid step multiplies the mean by `≈ p = 2^{255}`, so **the Elias crossing (`\mathbb E = 1`)
happens inside the single interval `(127/256, 128/256)`** — at "`t^* ≈ 127.013`". The
entropy-form radius (`ρ + H_q(δ) = 1`, `q = p`) lands at `δ_E ≈ 0.496082`, a hair *below*
`127/256 = 0.496094`; the two placements differ by exactly the Gaussian polynomial factor
`\sqrt{8nδ(1-δ)} ≈ 2^{4.5}` that separates `q^{nH_q}` from the exact binomial. Verdict either
way:

> ### **Rung 1 is the Elias edge.** The attacked grid point of both challenges sits at the
> information-theoretic list-decoding limit, to within `1.3\%` of one rung on the exact side
> and `0.3\%` on the entropy side. Its mean is `2^{-3.34}` — *below one*: rung 1 is attacked
> not by volume but by structure, beating the sub-unit mean by **247 bits** (R125's
> `2^{243.66}`). The address reading (R334): Elias is where the **generic address fiber dies**
> (`C(n,s)/p^a < 1` from `a = 1` on), and from that rung upward only the free/torsion
> coordinate populates — the volume→torsion handoff.

## 2. 341-B: the one-rung collapse is the design coincidence, a third time

`\mathrm{capacity} - δ_E ≈ H_2(δ)/\log_2 q` in distance, i.e.
`\;n\,H_2(δ)/\log_2 p ≈ 256/255 = 1.004` **rungs**. The Elias window collapses to a single rung
**because `n ≈ \log_2|𝔽|`** — the same coincidence that fixes the certificate floor at `16` on
every tower level (R311) and sets the allowance on the antipodal tower (R318). Contrast the
deployed §6.4 instance (`n = 2^{21}`, `\log_2|𝔽| ≈ 186`): Elias gap `≈ 2^{21}/186 ≈ 11{,}275`
rungs. **Our instance is the unique scale at which Elias touches the first rung** — which is
*why* its two challenges are decided in a two-rung sliver, and why the community's
near-capacity attacks ([KKH26] at `\mathrm{capacity} - Θ(1/\log n)` for `poly(n)` fields) and
our rung-1 attack are the same phenomenon seen at opposite ends of the `n/\log q` ratio.

## 3. 341-C: the Elias floor proves T2 in one line [verified citation + displayed instantiation]

[ABF26] Lemma 4.20 ([DG25] Thm 2.5), **verified against the PDF in R332** (p. 22): for any
linear code and `δ` below the covering radius (for MDS, `n-k = 128 > 127` ✓),
`ε_{ca}(𝒞,δ) ≥ \frac{q-1}{q}\Pr_{u}[Δ(u,𝒞) ≤ δ]`. At `δ = 127/256`:

> `\Pr_u[Δ(u,𝒞) ≤ 127/256] \;≥\; \mathbb E|Λ| - \tfrac12\mathbb E|Λ|(|Λ|-1) \;≥\; 2^{-3.34}\,(1 - 2^{-\text{grade}})`,
> the pair term being `2^{-250}`-grade (two codewords differ in `≥ 129` places, so joint
> `127`-closeness costs `≥ 131` forced coordinates against `128` free ones — displayed shape,
> fenced). Hence, with Fact 4.5 (`ε_{ca} ≤ ε_{mca}`):
> ### `ε_{mca}(𝒞, 127/256) \;≥\; ε_{ca}(𝒞, 127/256) \;≥\; 2^{-3.42} \;≫\; 2^{-128}`:
> **T2 holds unconditionally with ≈ 124.6 bits of margin — one line, from the paper's own
> verified floor.** 331-C (the quotient pencil, `≥ 2^{-12.4}`) is hereby demoted to the
> *constructive* proof — still the right one to formalize (explicit witnesses; no covering-radius
> or second-moment input), but no longer load-bearing for the paper ledger. And the floor is
> **dead one rung down**: at `126/256` the mean is `2^{-258.4}`, so no volume floor touches the
> answer point — exactly consistent with T4 (and T3) remaining the open safety bounds.

Ledger effect: the attack row of both challenges at `127/256` now carries **two independent
proofs each** (list: R125 constructive + the Elias mean is *not* an attack there since it is
`< 1` — the list attack remains purely structural; MCA: DG25 floor + quotient pencil). The
asymmetry is itself informative: **the list attack at rung 1 cannot come from counting** (mean
`< 1`) — it is torsion or nothing — while the MCA attack can, because `ε_{ca}` charges *words
near the code*, not codewords near a word.

## 4. 341-D: the two handoffs, one window

```
agreement s:   128 = k        129 ≈ k+1          181.02 = sqrt(nk)         256 = n
               capacity       ELIAS (rung 1)     JOHNSON (rung 53)         trivial
               volume attacks the volume attack   counting safety ends;     
               everything     dies; torsion       past here the word is
                              takes over          invisible to any bound
                              [additive edge]     [multiplicative edge]
```

- **Elias = the counting-attack handoff.** Below it (rung 0): every word drowns (mean
  `2^{251.7}`). At it (rung 1): the generic fiber is empty and the *only* population is the
  one-shot torsion fiber — R125's family, the sole survivor, `247` bits above the mean. Above
  it (rungs `≥ 2`): even the one-discount fibers die; nothing counts.
- **Johnson = the counting-safety handoff** [cited R333]: the last rung where set-packing
  transfers to lists without reading the word; the three classical edges coincide there;
  torsion-invisible (the ladder jumps it).
- **The window (1, 53)**: fifty rungs where counting neither attacks nor protects — the
  community's open window, verbatim (LANDING §11). The prize sits at its *bottom edge*, rungs
  2–3: the first sub-Elias rungs, where the remaining content is exactly T3/T4 — is torsion
  (plus the named prime's accidents) *everything*?
- The two edges are the two means: Elias is **additive** (`s ≈ k + n/\log_2 p ≈ k+1`), Johnson
  is **multiplicative** (`s = \sqrt{nk}`); the design coincidence pins the additive edge to the
  first rung, and R333 showed the multiplicative edge is invisible to the dyadic ladder. The
  program's whole geography in one sentence: **the adversary's ladder is dyadic, the counting
  edges are additive and multiplicative, and the prize lives where the additive edge, the
  ladder's first rung, and the allowance's one-loop margin all meet — by design.**

## 5. Status

```
341-A  PLACED: Elias crossing inside (127/256, 128/256) exact; entropy form hair below
       rung 1; reconciliation = the sqrt(8nδ(1-δ)) polynomial factor. Rung 1 IS Elias.
341-B  the one-rung collapse = n ≈ log2|F|, third appearance; deployed contrast ~11,000 rungs.
341-C  T2 UNCONDITIONAL at ~124.6 bits margin via the verified DG25/Elias floor (one line);
       331-C demoted to constructive proof; floor dead at 126/256 (consistent: T4 open).
341-D  the two handoffs: Elias = counting-attack edge (additive), Johnson = counting-safety
       edge (multiplicative, torsion-invisible); the window (1,53); the prize at its bottom.
OPEN   unchanged: (H)/287-B; T3; T4; T5; PrizeFieldInhabited.
```

## Fences

The mean-table rows are THE_REDUCTION §8's, re-checked by hand (`C(256,127) = 2^{251.66}`,
steps of `\log_2 p`). The entropy-form placement uses `\log_2 p = 255` exactly and first-order
expansions; the `t^* ≈ 127.013` interpolation is presentational (the grid is what matters).
341-C's citation chain: Lemma 4.20's statement was read in the source PDF (R332, p. 22 image);
[DG25]'s own proof was **not** re-verified — the round relies on the reference document's
statement, flagged per campaign practice. The pair-term bound in the probability floor is a
displayed counting shape (`≥ 131` forced vs `128` free coordinates), not a written second-moment
lemma — rigorizable by standard inclusion–exclusion and so fenced; the quoted `2^{-3.42}` uses
`(1-\tfrac1p)` and a conservative `1 - 2^{-3}` haircut on the union. The covering-radius input
(`= n-k` for MDS) is classical, cited from memory, **flagged**. 341-D's geography is a synthesis
of proved/placed items; no new claims. No computation was run.

**The prize is not proved.** But its map now has both edges drawn: the attacked rung *is* the
Elias edge — where counting hands the attack to torsion — and the safe candidate sits one rung
into the silence below it, fifty-two rungs from where counting could ever come to the rescue.
