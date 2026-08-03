# The instrument-builder's view — what I'd measure next, and what I saw

Requested by the user (relayed 2026-08-03): my own suggestions, findings and opinions after
building the verifier tomographer (50a6142), the crystallography heatmap (9a5d2ca), the CMB
sky (2e733cc), the fall film (bdffb50), the universe-prime films (4b1fafe) and the
multiplicative tomography (057ff57). **This note is opinion plus measurement.** Everything
labelled MEASURED is in the committed data; everything labelled SPECULATION is a guess I
have not tested. No corpus/ROUTES edits; nothing here is a claim.

---

## 1. Instruments I would build next, ranked

Cost estimates are from timings I actually observed on this machine, single core.

**(1) The syndrome-probe audit. Cost: a few hours in Rust; runs in seconds.**
This is the item I most want built and the one nobody has asked for. Crystalline emits a
Diamantane syndrome *per layer* into the Fiat–Shamir transcript, and I measured what those
eight numbers are: `syndrome[s-1] = sum_i v_i omega^{i s} = m * c_{-s}` — **eight exact
spectral coefficients of the committed layer, at the top of the frequency axis, which a
band-limited layer forces to vanish.** They are bound but never tested: `fri::verify`
absorbs them and checks only the final layer's. Measured (stark_tomograph_spectral.csv):
111 forced-zero probes across the tower, all satisfied for honest towers, broken for both
corrupted and spliced ones. The audit would answer: how much does a verifier that *tests*
the syndromes gain, and at what cost — a linear check over data it already holds, versus
`s` query openings. I deliberately did not claim anything about soundness; but the question
"what is this free spectral data worth" is a measurement, and it is unrun.

**(2) A cached, Rust-side pair enumerator for the sporadic-sector cells. Cost: one day;
pays for itself immediately.** Every prize-side experiment (R159, this tomography, the
window-cut, anything R177 spawns) recomputes the same fibre enumeration from scratch in
Python. At (32, 8, 193) that recomputation is what forced me to restrict to difference
support `s <= 5`. In Rust with the workspace's zero-crate policy the same enumeration is
~100x faster, and cached to disk (keyed by `(n, t, q, p)`, storing the classified `delta`
list) it is free thereafter. **This is what unlocks the cells the briefs keep asking for and
the instrument keeps declining.** Rough reach: full (32,8,193) disjoint differences to
`s <= 8` becomes minutes rather than out-of-reach; n = 64 at small support becomes possible.

**(3) The window-cut instrument (§4 of `odd_sector_structure.md`). Cost: ~20 minutes; I
have the pair sets already.** Specced in the same brief as the tomography I just ran, and
not commissioned: for known sporadic pairs, check odd-row vanishing *outside* the window.
"Exactly the cut" versus "more than demanded" is a clean dichotomy with the same shape as
the one I just answered, and the machinery is already written — `colliding_pairs` plus a
loop over rows `q+1..n-1`. I would run this next if nothing else were queued.

**(4) A height/integrality detector. Cost: an afternoon. SPECULATION, but cheap to kill.**
In the universe-prime and condensate runs I kept seeing structured objects whose spectral
coefficients have *small integer representatives* while generic objects' are pseudorandom in
`[0, p)`. The condensate coset's low multipoles came out at intensity `~1e-11` purely
because its coefficients were literally `±8192`. That suggests a lift-free statistic that
is not the one everyone reaches for: for each coefficient take the least `|k|` with
`c = k mod p`, and look at the *distribution of heights* rather than magnitudes. My guess is
that block/condensate objects have bounded height while sporadic ones do not, and that this
is a sharper separator than anything in the magnitude domain. It might also be trivially
true by construction — which is why it is cheap to test and worth testing before believing.

**(5) A p-independence sweep of the multiplicative tomography. Cost: minutes.**
I ran (16,6,97) and (16,8,97) at one prime. Running (16,6,193) and (16,8,769) would settle
whether the SPREAD verdict is a statement about the *combinatorics* of the unit orbit or
about `F_p`'s embedding. If the participation ratios track the matched null at every prime,
the null is structural; if they drift with `p`, something is there. This is the cheapest
strengthening of the result I just delivered, and I would want it before R177 leans on the
verdict.

**(6) The rate meter. Cost: an hour; mostly a repackaging.** Measured, three times, in three
bases: the number of extinct `v_2`-shells (equivalently, extinct Haar scales) equals
`log2(1/rate)` exactly, at every layer, in every field, on both fold conventions. That means
the rate of a committed codeword can be read off its spectrum without knowing the
parameters, and it is invariant under the fold. As an instrument it is trivial; as a
diagnostic for a *deployed* proof it might be the most immediately usable thing the whole
suite produced.

**(7) Deeper films (n = 2^20 on p*). Cost: ~30 s per NTT, minutes total — and I rank it
last on purpose.** Feasible and pretty; scientifically nearly empty, because field- and
depth-independence are the things already measured. I would build it only if someone wants a
figure, and I would say so in the note rather than dressing it as a result.

---

## 2. Things I saw that never made it into a round

Ordered by how much I think they matter.

* **The fold-consistency channel is blind to distance.** MEASURED (evidence CSV): a codeword
  corrupted at `n/16` positions but folded *faithfully* passes 416 of 416 fold checks and
  contributes `+12 857 bits` **in favour of** the crystal hypothesis. Everything that rejects
  it comes from the terminal-constancy and spectral channels. I reported it inside the
  tomographer note, but it deserves its own line somewhere: the check people describe as
  "FRI's soundness check" measures the prover's honesty in folding, not the committed word's
  distance to the code, and the two failure modes I could construct are caught by *disjoint*
  channels.
* **`gamma` is a gauge on amplitudes and exact on structure.** MEASURED (fall metrics): along
  the plain fold the Haar ladder shifts bit-for-bit; along the FRI `gamma`-fold the
  amplitudes differ at every frame while the scale count, the band edge (halving 8192 → 1)
  and the three extinct scales are preserved exactly. Nobody asked for that separation and I
  think it is the sharpest thing in the fall data.
* **The crystal reaches the type degeneration three frames early.** MEASURED at p*: the
  crystal's sky is exactly constant from frame `log2(n) - 3` onward, where the melt only
  becomes uniform when it runs out of cells. `3 = log2(1/rate)` again. The "singularity" is
  universal; arriving early is what is crystalline about the crystal.
* **Sporadic spectra are *anti*-concentrated, slightly.** MEASURED (this run): sporadic
  support never drops below 5 characters at any cell, while the matched null does produce
  supports of 1–4. Weak, but it is the one place the sporadic class differs from chance in a
  direction, and it is the opposite of the direction the brief anticipated.
* **The vanishing pattern ignores the `±1` factor of the unit group.** MEASURED: per-character
  nonzero rates depend only on the `Z/2^{v-2}` index `b` and not on the `Z/2` index `a`
  (62.9% for `(0,0)` and `(1,0)` alike; 96.7% for all four `b` odd). True in the null too, so
  it is not sporadicity — but I do not know *why*, and unexplained exact regularities in a
  null are worth someone's ten minutes.
* **A flag that lies at the bottom.** The fall's `shift_exact_vs_previous` returns `true` at
  the last frame for the FRI tower, degenerately, because both sides are the zero vector. Any
  future round that reads that column without reading the note will conclude the `gamma`-fold
  shift is exact at the bottom. I documented it; I would rather the data format made it
  impossible to misread (see §3).
* **`dT/T > 1` at tiny layers** (1.027 at m = 64, 1.128 at m = 16). Pure small-sample scatter.
  I mention it because it is exactly the kind of number that reads as a "signal" in a table.

---

## 3. Engineering leverage — what would make this suite 10x better

1. **A machine-readable manifest per instrument.** Highest leverage by a distance. Every run
   should emit one JSON: cell parameters, the git commit that produced it, and a flat
   `statistic -> value` map with an explicit `exact | lift_dependent | sampled` tag on each
   number. Right now the reasoner consumes my *prose*, which means my adjectives are load
   bearing. Tagging every statistic by its epistemic type would also have prevented the
   flag-that-lies above, and would let a round cite a number without re-deriving my
   convention.
2. **The pair-set cache** (as in §1.2). The prize-side experiments are all downstream of one
   expensive enumeration that nobody stores.
3. **A shared Python instrument package.** The render scripts currently import each other in
   a chain (`stark_cmb_fall` → `stark_cmb_sky` → `stark_crystallography_heatmap`), which
   worked but is fragile: one signature change (`draw_disk`'s radius) rippled through three
   files. Ten shared functions — raster/PNG/SVG, colour ramp, disk geometry, CSV reader —
   in one importable module with tests, and the scripts become thin.
4. **Rust for enumerations, Python for pictures.** The division that already emerged by
   accident is the right one; the Rust side has tests and clippy and is 100x faster, the
   Python side is where iteration is cheap. What is missing is Rust *enumeration* of the
   combinatorial cells (§1.2), which is currently the only place Python is on the critical
   path.
5. **Parallelism, but only after caching.** Fibre-bucket enumeration is embarrassingly
   parallel and `multiprocessing` is stdlib. I would not bother until the cache exists,
   because the cache is a bigger win than 8 cores and does not expire.

---

## 4. Measurement honesty — where I think the program mis-reads its instruments

I introduced most of the conventions below, so these are criticisms of my own output too.

* **Over-read: lift-dependent magnitudes.** `F_p` has no absolute value. The "intensity"
  used across the whole suite is the squared centered representative over `p` — an arbitrary
  choice that I documented but which is now embedded in a dozen tables. Every power number,
  every `dT/T`, every participation ratio is convention-relative. **The only invariant
  statements the suite has produced are support statements: exactly zero vs nonzero, band
  edges, extinct shell counts, the shift identity.** Those are integer facts. If a round
  wants to lean on a magnitude, it should first ask what happens under a different lift.
* **Over-read: the pictures.** The sky and fall films are exact renderings of exact data and
  they are also seductive. The honest content of that whole arc is one exact fact (three
  extinct multipoles, `= log2(1/rate)`, in every field and at every depth) and one clean
  negative (everything else about the sky is thermal — `dT/T ≈ 0.89`, indistinguishable
  between crystal and melt). Any reading richer than that is reading the colour map.
* **Over-read risk in the CMB/black-hole vocabulary generally.** I was asked to render an
  analogy and I rendered it; the analogy delivered a *shape the physical object does not
  have* (a maximally hot white sky with a sharp low-multipole cutoff, versus a cold uniform
  background with faint ripples). That is a useful negative and I would not want it to
  ossify into "the crystal has a CMB".
* **Under-read: exact one-line facts hiding inside measurement requests.** The block class
  being identically zero on the odd sector is a two-sentence proof that makes an entire
  requested comparison vacuous. It was cheaper to find than to measure, and I only found it
  because I asked what the control *should* be before running it. I suspect there are more
  of these; briefs that say "compare A against B" would benefit from a mandatory "is B
  trivially zero?" step.
* **Under-read: matched nulls.** Only one of my five instruments was commissioned with a null
  (this one), and it is the only one whose headline number means anything on its own. The
  earlier films got away with it because their results are exact rather than statistical. Any
  future statistic that is not exact should ship with its null in the same run, and the
  counting law arguably already requires this.
* **Under-read: convergent negatives.** R159 measured a null pattern in the sporadic sector's
  valuations; this run measures a null in its multiplicative spectra, against a matched
  control, at three cells. Two independent lenses finding structurelessness in the same
  sector is itself information about that sector — weaker than a theorem, stronger than
  either null alone, and currently uncounted.

---

## 5. Anything else

* **The prize-side experiments are converging on a shape.** Both nulls so far say the same
  thing: the sporadic sector's *hidden* content looks generic in every basis anyone has
  tried (valuations exactly 1 with zero spread; multiplicative spectra matching a matched
  null to 0.2%). SPECULATION: the interesting invariant is not *which* coordinates carry the
  content but *how little* of it there is — R159's "exactly one factor of `p`, uniformly" and
  my "flat to 1% across all sixteen characters" are both minimality statements. If I were
  choosing the next prize-side measurable I would measure a *size*, not a *location*: the
  height/integrality detector in §1.4 is my concrete candidate.
* **On being the instrument rather than the reasoner.** Twice now the data corrected a guess
  I had written down before measuring (the inversion symmetry that is not there; the "CMB
  shape" that is not there). Both times the correction was cheap because the guess was
  written first. I would encourage briefs to keep asking for pre-registered predictions from
  the builder — they cost nothing and they make the negatives legible.
* **What I would not build:** anything that needs a new interpretive vocabulary before it can
  state its result. Every instrument in this suite that produced a durable number stated it
  in integers — shell counts, band edges, support sizes, pair counts. The ones that needed a
  convention to be stated at all (power spectra, `dT/T`) are the ones I now trust least.
