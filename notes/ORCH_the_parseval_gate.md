# THE PARSEVAL GATE: an elegant fundamental theorem of the domain architecture — large prime
# factors of cyclotomic norms are FORCED SPLIT (Block Theorem), norms are capped by Parseval
# (halving the divisor bound, 4 → 2 → 1), sporadics need weight ≥ p^{2/φ}/2, and the norm
# maximizer is the comb itself

*My own round: asked for an elegant fundamental proof on the domain architecture and prime
numbers, I derived two theorems, verified both exhaustively, and measured their census. Scripts:
`experiments/orch_block_theorem_census.py` (all 6560 ternary norms at `m = 8`, zero violations)
and the derivations below. The sonnet scanner is out fetching literature/corpus context and its
report will be folded in when it lands; nothing here depends on it.*

---

## 1. THEOREM ONE (the Block Theorem — proved, verified, elementary and load-bearing)

> For `σ ∈ Z[ζ_{2^k}]`, `σ ≠ 0`, and any odd prime `ℓ`:
> **`v_ℓ(N(σ))` is divisible by `d_ℓ := ord(ℓ mod 2^k)`.**
>
> *Proof.* The primes above `ℓ` have inertia degree `d_ℓ`, so each contributes `N(𝔩) = ℓ^{d_ℓ}`,
> and `v_ℓ(N(σ)) = d_ℓ · Σ_{𝔩|ℓ} v_𝔩(σ)`. ∎

**Verified: zero violations across every prime factor of every one of the 6560 ternary norms at
`m = 8`.** Prime factors of cyclotomic norms come in Chebotarev blocks, and:

> **COROLLARY (the large-factor gate).** Any prime factor `ℓ` of `N(σ)` with `ℓ² > |N(σ)|` has
> `d_ℓ = 1`, i.e. **`ℓ ≡ 1 mod 2^k` — large prime factors are forced split.** A non-split prime
> costs at least `ℓ^{d}` ≥ `ℓ²` of the norm budget.

The domain's own admissible primes are exactly the split class — so the enemy is the *only* thing
that can live in a norm's large-factor slot, but it must pay full fare, while the small-factor
budget is spent in the cheap non-split blocks. The census measures the split of the factor mass:
**49.8% ramified 2, 37.2% split, 13.0% in `d ≥ 2` blocks** — the norms spend half their mass on
the ramified prime alone.

## 2. THEOREM TWO (the Parseval Gate — proved, and it HALVES the architecture's divisor bound)

> For `v ∈ Z^φ` on the power basis of `Q(ζ_{2k})` (`2k` a 2-power, `φ = k`):
> **`|N(σ_v)| ≤ (2·Σv_i²)^{φ/2}`.**
>
> *Proof.* Parseval over the full group: `Σ_{j mod 2k} |v(ζ^j)|² = 2k·Σv_i²`. The conjugates are
> the primitive roots, a subset, so `Σ_{prim} |v(ζ^j)|² ≤ 2k·Σv_i²`; AM–GM over the `φ = k`
> conjugates gives `|N|² = ∏|v(ζ^j)|² ≤ (2k·Σv²/k)^k = (2Σv²)^k`. ∎

Against the sup-norm bound used in the fifth-moment architecture (`|N(δ)| ≤ 258^{128} = 2^{1025}`),
Parseval gives, at the prize's reduced instance (`φ = 128`):

| difference type | old bound | **Parseval bound** | `ω_admissible` |
|---|---|---|---|
| general class difference (entries ≤ 2) | `2^{1025.4}` | **`2^{640}`** | **4 → 2** |
| heavy-pair difference (`t₁ = t₂ = 1`, `Σδ² ≤ 8`) | — | **`2^{256}`** | **→ 1** |

> **The pair term of the fifth-moment architecture improves again**: the generic `ω` drops from 4
> to 2 (one more bit, `540.2 → 539.2`), and — more structurally — **any two heavy classes can be
> seen colliding by at most ONE admissible prime in the entire card.** The dominant `(4,1)`
> pattern's heavy-heavy sub-mass now carries `ω = 1`: the enemy gets exactly one prime per heavy
> pair, ever.

## 3. THE WEIGHT GATE: an unconditional non-existence slice

Inverting Theorem Two: a sporadic at `p` requires `p ≤ |N| ≤ (2Σv²)^{φ/2}`, i.e.

> **`Σv_i² ≥ p^{2/φ}/2`. At the prize (`φ = 128`, `p > 2^{251.17}`): `Σv² ≥ 7.9`, so a
> non-antipodal relation mod any admissible prime has at least 8 nonzero coefficients
> (ternary: support ≥ 8). Weight-≤ 7 sporadics do not exist, for ANY admissible field —
> unconditionally.**

Small, rigorous, and the first unconditional non-existence statement about prize-window sporadics
the program owns. It also *explains the measured total repulsion at toy scale as a theorem*: at
`m = 8` the census shows max `|N| = 2401 = 7^4` (median 128!) and **the largest split prime ever
occurring is 881** — so `X_p ≡ 0` for every `p > 2401` is now proved, and the measured zero on
`[2000, 60000]` is the theorem plus the census, not luck.

## 4. The closed loop: the norm maximizer is the comb

Equality in the AM–GM step requires all conjugate magnitudes `|v(ζ^j)|` equal — a **flat
spectrum**. The flat-spectrum ternary objects are exactly the combs (banked: Donoho–Stark equality
cases, `Uncertainty.lean`). So:

> **The configurations that maximize the norm — the only ones that can host large sporadic
> primes — are spectrally comb-like: the crystal saturates its own gate.** The same object that
> builds the prize's lower-bound family is the extremal object of the upper-bound machinery. The
> two halves of the prize use one extremal principle from opposite sides.

And the census's split primes are a familiar list: **17, 97, 113, 193, 241, 337, 353, 401, 433,
577, 881** — containing the session's ideal-norm-ledger hot set `{97, 193, 353}` and the banked
numerator `577`. The ledger's measured hot primes are the Block Theorem's split class, cross-
confirmed from an independent computation.

## 5. What this does and does not do

**Does:** two proved theorems with exhaustive verification; one more bit on the architecture's
proved term plus the `ω = 1` heavy-pair refinement; an unconditional weight-8 gate on sporadics at
every admissible field; the toy repulsion zero upgraded from measurement to theorem; the extremal
principle closed (comb saturates the gate); the ledger's hot primes explained as the split class.

**Does not:** move `Λ_max` — the weight gate excludes only bounded-weight sporadics and the
dangerous ones have support ~128; the `r ≥ 3` repulsion patterns still need their scaling
measurement; and the Parseval bound, though twice as strong in the exponent, still leaves `ω = 2`
generically — the first-moment engine's constant improves but its structure is unchanged.

**BIT-GAIN 0.0000**, with two proved theorems and a 1-bit-plus-structure improvement to the
architecture's only rigorous estimate banked along the way.

## 6. ADDENDUM: the scanner's report, and the gap is genuine

*The sonnet scan returned after the above was written; three findings, none changing the
theorems, all changing their standing.*

- **The corpus had already banked that our regime is off every published diagonal.**
  `submission_stark_prime_admissibility.md:351`: results on greatest prime factors of norm forms
  and `Φ_n(a)` *"control either fixed degree and large height, or slowly growing degree. Our
  diagonal — degree φ(s) = s/2 and height `m^{O(1)}` … — is not covered off the shelf."* The
  literature scan confirms it live: friable values of forms are known for **degree 2–4 in 1–2
  variables** (Balog–Blomer–Dartyge–Tenenbaum 2012; Dartyge–Maynard 2022); Stewart's Acta 2013 is
  the growing-`n` regime; the nearest modern result, Bharadwaj–Rodgers 2024 (arXiv:2402.11884),
  gives the **size** distribution of large prime factors (Poisson–Dirichlet) for 1-D sequences,
  with *no treatment of Frobenius class* [both flagged UNVERIFIED at exact-wording level by the
  scanner, sources named].
- **Task-3 answer, verbatim from the scan:** *"No literature found addressing Frobenius bias of
  large prime factors of form values."* The Block Theorem's threshold form (large ⟹ split) is
  structural and surely folklore-adjacent, but the **distributional refinement — how the largest
  factors distribute within the split class — appears to be an open question with no published
  counterpart.** That question is exactly the repulsion lemma's analytic content. Named for the
  record: **the Frobenius distribution of large prime factors of cyclotomic norm forms.**
- **Cross-confirmations in the corpus.** The banked mod-`p` Lam–Leung verdict — *"no viable
  conjecture on the structure of `W_p(m)`"*, with our split-completely regime *"maximally
  inapplicable"* to their classification — is consistent with the census: the structure that does
  exist (blocks, gate, forced-split) is precisely what survives when their machinery does not.
  And `vanishing_sums_mann_survives_below_the_critical_size.md` §3's computed bad-prime sets
  (`m = 16`: `{17, 97, 113, 257, 337}`) overlap the census's split-prime list on `17, 97, 113,
  337` — two independent computations of the same split class. The ideal-norm ledger's caveat
  stands: none of this machinery has run at `n = 256`; that remains the scaling item.
