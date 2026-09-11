# THE OCTAVE CHAIN

*An autonomous working session's own chain, log and findings. Started 2026-09-11 on branch
`claude/prize-autonomous-20260911`. Not merged to `main`.*

**Standing rules for this document.**
1. **Trust nothing in the repository without re-deriving or re-measuring it.** Much of the corpus is
   superseded, some is retracted in place, and at least three top-level documents are stale enough to
   have produced wrong answers in the session that started this file.
2. **Mechanisms, not censuses.** A count is admissible as confirmation of a closed form, never as a
   step. If a statement needs a case split, it is the wrong statement.
3. Every claim here carries `[P]` proved / `[T]` proved + machine-asserted / `[M]` measured /
   `[D]` derived reading / `[X]` retracted, and every section ends honestly.
4. **The prize is not proved.**

---

## 1. The chain as it now stands

Notation throughout: `h = 2^k ≥ 4`, conductor `2h`, `ζ = ζ_{2h}`, `𝔭 = (1−ζ)`, `v(2) = h`.
`V_d = [0,h) ∖ {0,d}` the wall pair; a **section** `T` chooses one lift `s_c ∈ {ζ^c, −ζ^c}` per class,
with **flip set** `F ⊆ V_d`; the **ground** is the section with `F = ∅`. `a = v₂d`, `b = v₂(j+1)`.

### L1 — the octave gap `[P]` (new, 2026-09-11)

> **Lemma.** For every `h`, every wall, every layer and every section,
> `v\big(e_j(T) − e_j(V_d)\big) ≥ h`.
> Hence **if `v(e_j(V_d)) < h` then `v(e_j(T)) = v(e_j(V_d))` for every section at once.**

*Proof.* Write `s_c = ε_cζ^c`, `ε_c = 1 − 2f_c` with `f_c ∈ {0,1}` the flip indicator. Then
`∏_{c∈S}(1−2f_c) = Σ_{G ⊆ S∩F}(−2)^{|G|}`, so
$$e_j(T) \;=\; \sum_{t≥0}(−2)^t\!\!\sum_{\substack{G⊆F\\|G|=t}}\!\!ζ^{σ(G)}\,e_{j−t}(V_d∖G).$$
The `t = 0` term is the ground. Every `t ≥ 1` term is `2^t` times an algebraic integer, so has
`v ≥ t·h ≥ h`. The ultrametric does the rest. ∎

*Reading.* **A flip costs exactly one octave.** The phases are invisible to any record that is
shallower than `v(2) = h`. This is the general form of the argument used ad hoc at §114(c), §125(b)
and §126(c); stated once, it needs no hypothesis on the flip records at all.

### L2 — the ground law `[P]` (§113(b),(c); re-verified here)

> `v(e_j(V_d)) = 2^a(2^b − 1)` whenever `a + b ≤ k`.

§113 decomposes the ground as `e_j(V_d) = Σ_{r≤j}\mathbf 1_{⟨r⟩}[j+1−r]_{ζ^d}` with every term's
valuation explicit, `\mathrm{val}(r) = [r>0](h − 2^{v₂r}) + 2^a(2^{v₂(j+1−r)} − 1)`. The `r = 0`
term — the **crystal** — has valuation `2^a(2^b−1) = 2^{a+b} − 2^a`, and:

- `a + b ≤ k−1`: crystal `< h/2 ≤ \mathrm{val}(r)` for all `r ≥ 1`. Unique minimum.
- `a + b = k`: crystal `= h − 2^a < h − 1`; every odd `r` gives `u^{h−1}`, every even `r` gives
  `≥ h`. **Still the unique minimum.**
- `a + b ≥ k+1`: `[j+1]_{ζ^d} = (1−ζ^{d(j+1)})/(1−ζ^d) = 0` exactly, because `2h \mid d(j+1)`. The
  crystal is *gone*.

### T1 — THE OCTAVE THEOREM `[P]`+`[T]` (new, 2026-09-11)

> **Theorem.** For every `h = 2^k ≥ 4`, every wall `V_d`, every section `T` and every layer `j`,
> $$\boxed{\;2h \nmid d(j+1)\quad\Longrightarrow\quad v(e_j(T)) \;=\; 2^{v₂d}\big(2^{v₂(j+1)}−1\big)\;}$$
> independent of the section. In particular `e_j(T) ≠ 0` there.

*Proof.* `2h ∤ d(j+1)` is `a + b ≤ k`. By L2 the ground has valuation `2^a(2^b−1) = 2^{a+b} − 2^a
≤ 2^k − 2^a = h − 2^a < h`. By L1 every section shares it. ∎

**One divisibility condition, one formula, no case split, no census, and the `2^{h−2}` sections never
appear in the argument.**

Verified: octave gap `0` bad in `3\,759\,728` checks, ground law `0` in `4\,900`, theorem `0` in
`3\,180\,768`, through `h = 64`, sections **exhaustive at `h = 8` and `h = 16`**
(`explore190.py`); harness `experiments/ns1003co_octave.py` is the under-a-minute witness.

### C1 — the residue needs `4 \mid d` **and** `4 \mid (j+1)` `[P]`

Since `a ≤ k−1` and `b ≤ k−1`, the surviving condition `a + b ≥ k+1` forces `a ≥ 2` **and** `b ≥ 2`.
So what is left of `(K1)` for the wall-pair family is exactly
$$4 \mid d \quad\text{and}\quad 4 \mid (j+1).$$
The old corner `a+b ≥ k` forced only `2 \mid d` and `2 \mid (j+1)`. Both the wall and the layer must
now be divisible by four — a parametric statement, not a count.

### What T1 corrects

The campaign has taken `h \mid d(j+1)` to be "the corner" — the locus where §120's domination fails,
because the *folded* quantum integer `[j+1]_{ω^d}` (`ω = ζ² = ζ_h`) vanishes there. **That is the
wrong dividing line.** The record's own crystal is `[j+1]_{ζ^d}` at the full conductor, and it
survives one step further. The true corner is
$$2h \mid d(j+1)\qquad\text{i.e.}\qquad v₂d + v₂(j+1) ≥ k+1 ,$$
and the entire stratum `a + b = k` — everything the campaign called "the corner boundary" — is
**closed for every section by one line**.

NS1003 §126's corner column (`d = h/2`, `j ≡ 1 \bmod 4`) is the case `b = 1` of T1: there
`a = k−1`, and `2^a(2^1−1) = 2^{k−1} = h − 2^{k−1}`. §126 reached it by Theorem 41 plus an explicit
evaluation of `e_1`; T1 subsumes that route and is shorter. §126's mod-`4` law (`j ≡ 3 \bmod 4` ⟹
`v > 2^a`) is independent content and stands.

### Where the phases become relevant

By L1 the section can only matter when the ground is at least one octave deep, and by L2 that happens
exactly when the crystal dies, `a + b ≥ k+1`. So:

> **The phases enter exactly at `2h \mid d(j+1)`, and nowhere else.**

That is the whole open set for the wall-pair family, and it is one octave deeper than where the
campaign's domination argument stopped.

---

## 2. Findings log

**2026-09-11 · Finding 1 — `THE_COMPLETE_CHAIN.md` is scoped to cyclotomic lines `[D]`.**
Committed as `notes/AUDIT_COMPLETE_CHAIN_SCOPE_20260911.md`. Its necessary half is sound and is the
repository's best structural asset (`(E0)` is an *equality*, so `(S)`+`(C)` are the problem restated,
not a route). Its sufficient half is four or five hypotheses, not two: its own successor audit
(2026-09-08, one day later, banked as §75) says at `:63–66` that it "derives the gap form only for a
cyclotomic line", and that the general-line bridge is **not** `(K1)` but B129(b)'s extremality clause,
retracted on measurement at B130. Three internal open-lists disagree with each other and none
mentions the general line. `:495–497` repeats a sentence §76 retracted `[X]`.

**2026-09-11 · Finding 2 — the octave mechanism `[P]`+`[T]`.** §1 above. Measured first as a
section-independence phenomenon on the corner boundary, then found to be two banked facts plus a
three-line lemma nobody had stated in general. Route note: §126 reached the `b = 1` case the long
way round (Theorem 41 plus an explicit evaluation of `e_1`); T1 subsumes that and is shorter.
§126's mod-`4` law is independent content and stands.

---

## 3. Direction — reassessed after T1

**The octave mechanism is now exhausted as a route to the rest of the corner, and this should be
said plainly rather than discovered stratum by stratum.** L1 works because the ground is shallower
than a flip. In the residue `a+b ≥ k+1` the ground is *deep* — §§121–122 give it in closed form off
the antipodal diagonal, up to `5h/2 − 6` — while the flip terms are governed by the singles
`Σ_{s∈F}ζ^se_{j−1}(V_d∖s)`, whose kernel (§111, rank `h/8+2`) is exactly where the depth-`1` and
depth-`2` sections of §§57, 63, 69 live. **Section-independence genuinely fails there**, so no
refinement of "the ground dominates" can close it. One more stratum is probably reachable (see (i)
below) and then the mechanism stops.

What T1 *is* worth is the sharper dividing line, and one idea it generates.

**(i) The one remaining cheap stratum `[M]`.** The `t=1` flip term is `−2Σ_{s∈F}ζ^se_{j−1}(V_d∖s)`,
and mod `𝔭` the inner sum is `|F|·\binom{h−3}{j−1}`. Since `h−3 = 1^{k−2}01` in binary, that
binomial is **even exactly for `j ≡ 0, 3 \pmod 4`** — so on the open row `j ≡ 3 \pmod 4` the
first-order term is automatically one digit deeper, `v ≥ h+1`. That upgrades T1's hypothesis from
`v(\text{ground}) < h` to `≤ h`, and measurement says the `b = 2`, `a+b = k+1` stratum
(`d = h/2`, `j ≡ 3 \bmod 8`) sits at exactly `v(\text{ground}) = h`. Worth landing; it is one
stratum, not a mechanism.

**(ii) The idea worth more than the stratum: the fold loses an octave that need not be lost.**
T1's whole content is that the campaign was reading the *folded* quantum integer `[j+1]_{ω^d}`
(`ω = ζ²`, conductor `h`) where the record's own crystal `[j+1]_{ζ^d}` lives at the full conductor
`2h` and survives one step longer. That is a general suspicion about this campaign's habits, not a
fact about one section: **any argument phrased on the fold is a candidate for being one octave
weaker than the object it is about.** The place where that would pay is the **fold descent** of
NS1002 §27(b), which is (O2ℤ)'s engine: it halves a gap, `L ↦ ⌊L/2⌋` with `n ↦ n/2`, and grinds a
gap of `a−1 = 8192` at conductor `2^{20}` down to a gap of length `1` — which is precisely why the
chain needs `(K1)` at every `j`. If each fold step is conceding an octave the full conductor does
not concede, the descent terminates earlier and `(K1)` is needed at a larger conductor, or not at
all. **This is the next probe.**

**(iii) If (ii) fails: the general-line bridge.** Tonight's audit (Finding 1) showed this is the
unowned obligation, that it is *not* `(K1)`, and that `THE_PROOF`'s own open item 3 calls the
section-free form "the right target". High value, no purchase yet.

**(iv) Doc hygiene, last.** `HANDOFF.md` (2026-08-13) and `PRIZE_GRAPH.md` §2's stale "(O1) OPEN"
line both produced wrong answers in the session that started this file.

**The prize is not proved.**
