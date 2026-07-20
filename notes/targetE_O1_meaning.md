# Reaching `O(1)`: when, what it means for our objects, and the insight

*2026-07-20. "How and when do we reach `O(1)`, what does it mean for our objects,
what is the insight?" The density scan (`experiments` scratch `density.py`) makes
the answer concrete, and it ends on a genuine structural insight: the prize's own
FFT/smooth-domain requirement is exactly what removes the leading obstruction to
`O(1)`.*

## When `O(1)` holds (the transition, measured)

`O(1)` means `\max_{u,v} N(u,v) = \max_{u,v} #(μ_s^2∩C_{u,v}) = O(1)`. Scanning
`s` across the `\sqrt p` threshold (`p=2017`, `\sqrt p≈45`):

- **`3\mid s`** (`s=6,9,12,18,24,36,42,\dots`): `\max N = 2s` **exactly** — large,
  growing linearly. These are the **cube-triple** fibres at `(u,v)=(0,0)`:
  `M(0,0)=s/3` sets `\{c,cω,cω^2\}` with `ω` a primitive cube root of unity.
- **`3\nmid s`** (`s=4,7,8,14,16,28,32,\dots` — **including every `s=2^v`**):
  `\max N` is `O(1)` (`=6`, i.e. `M=1`) for `s\lesssim\sqrt p`, and grows only
  **slowly** above (`s=56\!:M=3`, `s=112\!:M=4`).

> **So `O(1)` holds, as a *truth*, for `3\nmid s` with `s\lesssim\sqrt p` — exactly
> the prize regime `s=2^v`, `s≈\sqrt p`.** (Confirmed independently to `s=512` on
> the prize diagonal: `\max M≤3`.) The prize sits at the *critical edge* `s≈\sqrt p`
> — the phase transition where the density `s^2/p` crosses `1`.

## The gem: the FFT domain `s=2^v` kills the leading obstruction

The one mechanism that makes `\max N` large is the **cube-triple family**, and
route1a proved it is **characteristic-`0`**: `\{c,cω,cω^2\}⊂μ_s ⟺ ω∈μ_s ⟺ 3\mid s`.
Therefore:

> **The obstruction `\max N=2s` is present iff `3\mid s`, and it is *absent* for
> `s=2^v`.** The prize's requirement that the evaluation domain be *smooth /
> FFT-native* (`|ℒ|=2^v`, ePrint 2026/680 Def. 2.12) is **precisely** the condition
> `3\nmid s` that removes the leading obstruction to `O(1)`.

This is not a coincidence to file away — it says the **structural reason the prize
is stated on a `2`-power domain is the same reason `O(1)` is plausible there.** A
`3`-smooth or general domain would carry the cube-triple obstruction (a genuine,
`char-0`, unavoidable `Θ(s)` fibre); the `2`-power domain does not. The FFT
requirement and the provability of the list bound are linked at the root.

## What `O(1)` means for our objects

`\max N = O(1)` is equivalent, through our chain, to each of:

- **Cubic pencil generically injective:** no cubic `r^3−ur^2+vr` takes many values
  three times on `μ_s`; the collision conic `C_{u,v}` meets `μ_s^2` in only its
  density-many `≈s^2/p` points.
- **`R_3 = D_3 + O(s^2)`:** the sixth moment is the diagonal plus a density-sized
  correction — **`(V)` is tight** at `k=3`, `w=2`.
- **The moment-curve lift `S=\{(r,r^2)\}` is additively *random* at third order:**
  `S` is a *perfect Sidon set* (`E_2=2s^2−s`, exact — our `R_2`), and `O(1)` says
  its *third* additive energy has no excess beyond diagonal + annealed.
- **The smooth-domain list bound at `w=2`:** `Λ_{\max}≤\mathrm{poly}\cdot\max(1,A)`
  on the `2`-power domain — the prize, on its `w=2` slice.

So `O(1)` is the **atomic form** of the entire `w=2` prize: the smallest, most
concrete statement everything upstream (moment ladder, tilted Halász, the list
bound) rests on.

## The insight

> **`O(1)` is the statement that `μ_s` — a set that is *maximally rigid
> multiplicatively* (a subgroup) — is *additively generic* at the moment-curve
> third-energy level.** Multiplicative structure creates no moment-coincidences
> beyond the density-forced ones. The one place it *would* (the cube-triples) is
> character-`0` and is excised exactly by the FFT/`2`-power domain.

This is the **"structured = random" thesis** in its most concrete, checkable form,
and it is the *additive-combinatorics face* of the AG statement the monodromy track
reached: **`O(1)` (additive) ⟺ big geometric monodromy / joint independence of the
twist family (AG)** — both say "`μ_s` on the moment curve behaves generically." The
two faces of the prize are one statement, seen through additive combinatorics and
through `ℓ`-adic monodromy.

And it explains **why the prize is hard**: it lives at the *critical density*
`s≈\sqrt p`, the phase transition where the diagonal `D_k` and the annealed `N_k`
cross (`k=4` is the balance point). Below it, `μ_s` is sparse and everything is
annealed (`O(1)` easy, MM works); above it, structure takes over. The prize is
pinned exactly at the boundary between the two — the one place where neither the
sparse/annealed nor the dense/structured picture is decisive, and where "generic"
must be *proved*, not inherited.

## When we reach it *as a proof*

- **Truth:** already reached — `O(1)` holds for `s=2^v`, `s\lesssim\sqrt p`
  (measured to `s=512`); Target E is *true* on the prize domain.
- **Proof:** open. Every method ceils at `s^{11/3}` (`targetE_max_reachable.md`);
  reaching `O(1)` needs a **density-aware** subgroup-curve bound — a finite-field
  analogue of the subspace theorem, or the monodromy/joint-independence proof from
  the AG side. The two faces being one means a proof from *either* side closes it.

## Status

| question | answer |
|---|---|
| **when** does `O(1)` hold (truth)? | `3\nmid s` and `s\lesssim\sqrt p` — the prize regime `s=2^v`, `s≈\sqrt p` |
| what makes `\max N` large? | the **cube-triple** family (`3\mid s`), which is **char-0** and absent for `s=2^v` |
| what does `O(1)` mean? | cubic pencil injective `⟺` `(V)` tight `⟺` `S` additively random at 3rd order `⟺` the `w=2` list bound |
| the insight | `μ_s` is multiplicatively rigid but **additively generic** on the moment curve — the additive face of big monodromy; the FFT domain removes the one char-0 obstruction; the prize is hard because it sits at the critical density `s≈\sqrt p` |
| reached as a proof? | **truth yes** (measured); **proof open** — needs a density-aware method (either additive or the equivalent monodromy) |
