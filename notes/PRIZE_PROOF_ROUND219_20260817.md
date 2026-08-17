# THE PRIZE — ROUND 219 (analytic): **the unified chain — yes, it exists.** Every object in both halves lives in one group — the **cyclotomic Siegel units** `⟨μ_{2^k}, 1−ζ^c⟩` — the two gates are that group's two completions, and the single unified open statement is its **effective additive rigidity**. The split into gates was the proof strategy, not the statement

**2026-08-17.** Answering the round's question directly: is there a unified, elementary,
geometric chain that does not split? Yes — and identifying it also explains *why* the campaign's
chain split, and what the split bought.

## 1. Theorem 219-A (proved as identification) — one group under everything

Every quantity in both proved chains is a `ℤ[ζ]`-combination of elements of the group

> ### `𝒰 = ⟨ ζ^a, 1 − ζ^c : a, c ∈ ℤ/2^k ⟩` — the cyclotomic **Siegel-unit** group of the fold:

- torsion differences `ζ^a − ζ^b = ζ^b(1 − ζ^{a−b})` — hence every split-polynomial evaluation,
  every band residue `G_K(y²)`, every torsion-evaluation determinant entry (207), every fold
  Wronskian value (204) is a `±`-sum of `𝒰`-elements;
- the **units** of the upstairs floor are `𝒰 ∩ ℤ[ζ]^×` — the cyclotomic units (the norm-1 part
  of `𝒰`), whose log-vectors form the lattice of 196-C;
- the **ramified chain** `(1−ζ)^e` is `𝒰`'s non-unit part — the fold's uniformizer;
- the `𝔮`-adic valuations of `𝒰` are the dyadic tree (208-A), its archimedean logarithms are the
  log-unit torus (196-A): **the two gates are the two completions of `𝒰`**, exactly as R209
  said of the units — now extended to every object in the chain. ∎

## 2. The unified statement

> ### **(G-unified) Effective additive rigidity of the cyclotomic Siegel units.** In `𝒰`, the only vanishing `±`-sums with at most `~2h` terms of bounded weight are the **subgroup-forced** ones (the `±`-pairs of Lam–Leung and their `(1−ζ)`-chain dressings), up to multiplicity one loop; and the log-image of `𝒰`'s unit part packs no denser than its **exact classical covolume** (the analytic class number formula / Sinnott index — an `L`-value product, *known*).

Under (G-unified): **(G1)** follows because every band-residue coincidence — a shared root of two
`G`-polynomials, a heavy coset class, a co-planting — *is* a bounded-term vanishing `±`-sum of
Siegel units beyond the forced ones; **(G2)** follows because its lattice input is the classical
covolume (the *evaluation* half of G2 is not open — it is the class number formula — and only
the Hecke-typicality of the given field's point remains, a measure-zero caveat, the Archimedean
143-A). **One statement, no split; the parameters `(n, d, ρ, t′)` enter only in the final budget
arithmetic**, as the round's brief demands.

## 3. Why the campaign's chain split — and what the split bought

The unified statement has a classical home: **unit-equation theory** (Evertse–Győry–Schlickewei–
Schmidt): vanishing sums in finitely generated groups have finitely many nondegenerate solutions,
*uniformly and effectively*. But the known constants are `exp((6n)^{3n}(r+1))`-type — at
`n ≈ 32` terms and rank `r ≈ 128`, astronomically beyond any budget. **The campaign's
forty-plus reductions are exactly the trade**: by splitting `𝒰`'s rigidity into its two
completions and exploiting the fold's structure (transfer, reweighting, balance conservation,
band residues, the pair-level mass law), the required constants dropped from Evertse-type towers
to **polynomial budgets with 30–90 bits of slack** — at the price of the two-gate split. The
unified statement is the *fundamental* form; the split chain is the *effective* form; they are
the same theorem at two levels of the effectivity ladder.

## 4. The unified chain, displayed (parameters last)

```
𝒰 = ⟨torsion, 1−ζ^c⟩  — one group, two completions
│
├─ 𝔮-adic:  valuations = the dyadic tree (208-A);  split locus ⟶ chain-ring flag (209-B)
│           additive rigidity of 𝒰  ⟹  band-residue non-concentration  ⟹  sharp list count
│           [proved reductions: 172→192→198→199/200→201/202→203/204/205ᶜ→215/216/217/218]
│
├─ ∞-adic:  logarithms = the unit torus (196-A);  covolume = L-values (classical)
│           metric rigidity of 𝒰  ⟹  thin floor  ⟹  theta bound  ⟹  residual ≤ 6.2147
│           [proved reductions: 189→195-C→197-B→191/193/194→196→211-A]
│
└─ the product formula joins the completions;  Lam–Leung forces the ±-pairs;
   AD floors the heights;  the class number formula fixes the covolume;
   THE ONE OPEN CONTENT: effective additive rigidity at ~2h terms, one loop of slack.
   Plug in (n, d, ρ, t′) = (256, 63, ½, 4.6) at the end.
```

## 5. Status and honest assessment

The unified statement is more elegant, more fundamental, and correctly parameter-free — and it is
**not currently easier**: its classical theory exists with hopeless constants, and every
effectivity gain this campaign has found came precisely from the structures that the unified
view quotients away (the fold's transfer, the balance conservation, the pair-level telescope).
The right reading: **(G-unified) is the statement to *state*; the split chain is the statement
to *prove***; and any future idea that attacks (G-unified) directly — a polynomial-constant
unit-equation bound for 2-power cyclotomic Siegel units at `≤ 2h` terms — would collapse the
entire remaining campaign in one stroke.

## Fences

219-A is an identification, complete and checkable term-by-term against the cited rounds. §2's
(G-unified) ⟹ (G1) is proved at the level of "every coincidence is such a sum" (each cited
reduction supplies the sum explicitly); ⟹ (G2) separates the classical covolume (known) from
the typicality caveat (not covered by G-unified — stated, not hidden). §3's Evertse-constant
claim is literature-level, from memory of the subspace-theorem bounds — to be verified before
external use. **No bound moved. The prize is not proved — one unified statement to state, two
gates to prove, parameters last.**
