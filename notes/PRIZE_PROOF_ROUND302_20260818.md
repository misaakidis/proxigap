# THE PRIZE — ROUND 302 (analytic): S4 under the clean frame — **the MCA residual has no selection problem in it**: the landing half is a **variety point-count** (267-A's constancy made operational: the landing loci are char-0 varieties fixed by torsion data, their `𝔽_p`-counts are Lang–Weil-pointwise — *uniform in the prime*, no averaging, no selection), the design half is a **char-0 finite extremal problem** (prime-independent by construction: the `[28,40]`-vs-truth-`12` question is the same question at every `p`), and therefore **the entire selection content of the prize collapses into the single cleanliness certificate** — the terminal architecture: `\;\text{PRIZE}(p) = [A]\ \text{analytic chain} + [B]\ \text{design extremal (char-0, finite)} + [C]\ \text{landing dimensions (char-0 elimination + Lang–Weil)} + [D]\ \text{one per-field lattice certificate}` — with the honest risk named: **[C]'s effectivity constant** (Lang–Weil errors scale with stratum degree; ESS-grade degree bounds `\deg^{\mathrm{poly}}` could eat the `≥1.22`-bit landing margin, and this is the same effectivity gap GEOMETRIC_PRIZE §3.10 recorded for Laurent — the risk is old, now priced against a named margin)

**2026-08-18.** Analytic. The last untouched block: S4, the MCA rung-3 ledger's `+3.32` bits, read
through the machinery of rounds 277–301.

---

## 1. Where selection does — and does not — live in S4

R268's exact ledger left `+3.32` bits at `ς = 41`, split (R270–272) into **design `≤ 0.65`** and
**landing `≥ 1.22`**. Audit both against R300's selection criterion (*does the statement ask about a
designated member of a budgeted family?*):

- **The design half asks nothing about `p`.** It is the extremal size of a `±`-free set system with
  prescribed intersection behaviour — a finite combinatorial question whose statement does not
  mention the field. Model scale: certified `[28, 40]`, truth `12`, LP `40.95`. Prize scale: the
  analogous finite question. **No selection: the answer is one integer, the same for every prime.**
- **The landing half asks about `𝔽_p`-points of fixed varieties.** A landing stratum is a system of
  polynomial conditions in the adversary's free parameters (R265-A's `(c, k_1)`-coordinates) with
  coefficients in the **torsion data** — i.e. a variety `V` defined over `ℤ[ζ][1/N]`, *independent
  of `p`* (Hensel/constancy, R285/267-A). The landing count at `p` is `\#V(𝔽_p)`, and:

> ### **Lang–Weil is pointwise.** For a fixed variety, `\#V(𝔽_p) = c_V\,p^{\dim V}\big(1 + O_V(p^{-1/2})\big)` holds for *every* sufficiently large `p` — there is no exceptional set of primes to select against (the geometry is fixed; only the point-count varies, and it varies within a proven envelope). **The landing half is the one place in the prize where the pointwise-versus-average wall genuinely does not exist** — exactly what 267-A ("the landing count is a geometric degree") asserted, now placed: the instrument is elimination theory over `ℤ[ζ]` (compute `\dim V` and the leading constant per stratum) plus Lang–Weil (transfer to the given `p`, uniformly).

**Consequently:** the `≥ 1.22`-bit landing tax is a **dimension-deficiency computation** — each
forced root drops `\dim V` by one unit and costs `\log_2 p^{1}`-per-unit against the adversary's
parameter supply, with the `0.2–0.3` bits/root being the measured shadow of fractional deficiencies
across strata. Char-0 work, prime-free.

## 2. The terminal architecture

> ### `\text{PRIZE}(p)\;=\;[A] + [B] + [C] + [D]`, with the attack sides already proved:
>
> | block | content | nature | selection? |
> |---|---|---|---|
> | **[A]** | the analytic chain: horizon identities, three conservation laws, the census/rank flag, the avoidance assembly, the ternary-Banaszczyk re-gating (287-A) | proved + two conditional-on-clean bookkeeping passes (D's margins, M's flag) | none |
> | **[B]** | the design extremal (the `≤0.65`-bit half): catalogue-exactness or exact clique/SDP at prize shape | **char-0, finite, prime-independent** | none |
> | **[C]** | the landing dimensions (the `≥1.22`-bit half): stratum-by-stratum `\dim V` + Lang–Weil transfer | char-0 elimination + pointwise transfer | **none** |
> | **[D]** | cleanliness of the given field: ternary exclusion in `𝔭` up to `W_0` (301-A) | one certified lattice computation per field | **all of it** |
>
> **The selection problem — the campaign's one wall — has been confined to block [D], a single finite computation per field.** Everything else is either proved, char-0-finite, or pointwise-transferable.

## 3. The named risk: [C]'s effectivity constant

Honesty about the one soft joint. Lang–Weil's `O_V(p^{-1/2})` carries a constant polynomial in the
stratum's **degree**, and the landing strata are cut by torsion-coefficient equations whose naive
degrees compound (`\deg ≈ n^{\#\text{conditions}}`-grade). If stratum degrees reach `p^{1/2} = 2^{127}`
the envelope is vacuous. Two mitigations, one measured and one structural:

- the landing margin needed is only `≥ 1.22` bits *at the ledger's saddle* — the transfer need only
  be non-vacuous on the few strata adjacent to `ς = 41`, not uniformly;
- the strata are not generic hypersurface intersections: they are torsion-coefficient loci with the
  fold's self-similarity, and every campaign measurement of such loci found dimensions and counts at
  the *predicted* (small) values — the degrees that matter may be far below naive compounding.

This is the same effectivity gap GEOMETRIC_PRIZE §3.10 logged against Laurent/ESS
(`\deg^{\mathrm{poly}(N^3)}`), **now priced against a named margin instead of standing as an
unquantified threat**: the block-[C] program succeeds iff the relevant strata's Lang–Weil constants
stay under `2^{127}` — a computable criterion, stratum by stratum.

## 4. Status

```
S4 audited     design half: char-0 finite, NO selection; landing half: fixed varieties +
               Lang-Weil, pointwise, NO selection (267-A operationalised)
architecture   PRIZE(p) = [A] chain (proved + 2 clean-conditional passes)
                        + [B] design extremal (char-0 finite)
                        + [C] landing dimensions (char-0 + Lang-Weil; risk = effectivity constant,
                              priced against the 1.22-bit margin, criterion computable)
                        + [D] one per-field cleanliness certificate (ALL remaining selection)
               attack sides: proved throughout.
next, in kind  [B]: the prize-shape design statement (finite combinatorics; SDP/clique/catalogue);
               [C]: the stratum dimension table near sigma = 41 (elimination over Z[zeta]);
               [D]: the certified exclusion computation, when computations resume;
               [A]: Lemma D bookkeeping + M's flag pass, written conditional-on-clean.
```

## Fences

§1's design-half claim ("no mention of the field") holds for the determinacy-shadow formulation the
ledger uses (R268/270); if a future reformulation reintroduces field-dependent weights, the audit
must be redone. The landing-half claim rests on the strata being **defined over `ℤ[ζ][1/N]`
independently of `p`** — true for torsion-coefficient conditions by Hensel/constancy, *and it is
exactly here that any hidden `p`-dependence would break the block structure*: the claim is scoped to
the ledger's strata as written. Lang–Weil is invoked in its standard form for geometrically
irreducible varieties; reducible strata decompose first, and the constant's polynomial dependence on
degree is the named risk of §3, not hidden. `0.2–0.3` bits/root is R268/272's *measurement*, here
re-interpreted, not re-derived. No computation was run.

**The prize is not proved.** But its remaining difficulty now has a shape with exactly one dark
room: the analytic chain is standing, the design question is a finite piece of combinatorics that no
prime can alter, the landing question is geometry that transfers to every prime at once — and
everything that ever deserved the name "the wall" is one lattice, one field, one certificate.
