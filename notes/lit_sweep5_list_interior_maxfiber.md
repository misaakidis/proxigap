# Lit sweep #5: worst-case ≈ average list size in the **interior** reserve band
# (680 list grand challenge, \(E_w\) / max-fiber form)

*2026-07-19. List challenge only — independent of MCA / line-decoding
(Boneh; 680 two grand challenges).  
Parents: [`core_object.md`](core_object.md), [`../lines_above_johnson.md`](../lines_above_johnson.md) §7.5,
[`../map_680.md`](../map_680.md) terminology, lit sweeps #1–4.  
Dead ends from prior sweeps **not** re-reported (Zhu–Wan; GPP; Lai–Wan; Nguyen;
deep-hole/Li–Wan; Bazzi; list recovery; FRI ∀-word; pencil averages; GM-MDS;
smoothed analysis; BGM/GZ/AGL random domain; Bonneau; MacWilliams list/CLWE).*

---

## Object (680 list face)

\[
\mathcal C=\mathrm{RS}[\mathbb F_q,\mu_n,k],\quad n=2^v,\ \rho=k/n.
\]
Agreement \(m=(1-\delta)n\). Via interpolation / Newton–Girard,
\[
E_w:\{M\subset\mu_n:|M|=m\}\to\mathbb F^{w},\quad w=m-k,\quad
M\mapsto(e_1(M),\ldots,e_w(M)),
\]
\[
\Lambda_{\max}(m)=\max_w\lvert\Lambda(\mathcal C,1-m/n,w)\rvert
=\max_z\lvert E_w^{-1}(z)\rvert,
\qquad
A(m)=\binom{n}{m}q^{k-m}.
\]
*(First-moment average over words; 680 Eli57 / Moments.lean.)*

**Question.** Is \(\Lambda_{\max}(m)\le\mathrm{poly}(n)\cdot A(m)\) throughout the
**open interior**
\[
J(\delta_{\min})\;<\;\delta\;<\;\delta_{\min}-\Omega(1/\log n)
\]
(equivalently \(m\) between \(\approx n\sqrt{\rho}\) and \(\approx 1.01k\), with
\(\Omega(1/\log n)\) margin from capacity)? Or does some multiplicatively
structured word (moderate distance from \(\mathcal C\)) inflate the max fiber
super-polynomially **strictly inside** that band?

**Endpoints (do not re-derive).**  
(a) Below Johnson: \(\Lambda_{\max}\le\mathrm{poly}\) (GS / Johnson) — **[VERIFIED]**.  
(b) At \(\delta=\delta_{\min}-\Theta(1/\log n)\): \(\Lambda_{\max}\) super-poly on smooth
\(\mu_n\) (KKH; 680 Thm. 3.15 / App. C) — **[VERIFIED]** *boundary*, not interior.

**Not this brief.** MCA / line-decoding numerator / non-collinear proximates
(legacy \(N_t\)). A large proximate count on a line need not be a large
single-word list, and vice versa.

---

## Regime (mandatory)

| quantity | value |
|---|---|
| \(n=2^{21}\), \(k=n/2\) | \(k=2^{20}\) |
| Johnson agreement \(\approx n\sqrt{\rho}\) | \(\approx 1{,}482{,}911\) |
| annealed cutoff \(A(m)<1\) at \(q=p^6\) | \(m^*\approx 1.01k\) (sweep #3) |
| KKH / reserve boundary | \(\delta_{\min}-\Theta(1/\log n)\); \(H_2(\rho)/\log_2 q\approx 1/31\) at KoalaBear |
| interior agreements | \(m\in(m^*+\omega(1),\, n\sqrt{\rho}-\omega(1))\) with capacity margin |
| \(\sqrt{q}\) | \(\approx 2^{93}\) — **[BREAKS]** as sole error past cutoff |

Near-codeword words are **not** counterexamples (MDS distance). Need moderate-distance,
multiplicatively structured words.

---

## Q1 — Worst-case ≈ average for RS lists (any interior regime)

### Johnson / Guruswami–Sudan — [VERIFIED] endpoint only

**Statement.** \(\lvert\Lambda\rvert\le\mathrm{poly}\) for every evaluation set up to Johnson.

**Regime.** Lower endpoint of the band. Says nothing about \(\Lambda_{\max}/A\) past \(J\).

### Average-radius list decoding (BGM / GZ / AGL lineage) — [BREAKS] as Q1 match

**Statement.** Codes where every \(L{+}1\) codewords have **average** distance to a center
\(\ge\rho n\) (stronger than ordinary list-decodability).

**Regime.** Different “average”: average over codewords in a putative list, not
\(\mathbb E_w[\lvert\Lambda(w)\rvert]\). Also typically proved for **random** evaluation
sets. Wrong object + wrong domain for fixed \(\mu_n\).

### Random / generic RS capacity (BGM23; GZ23; AGL24; Shangguan–Tamo) — [BREAKS]

**Statement.** Randomly punctured / generic evaluation sets achieve list capacity w.h.p.

**Regime.** Domain randomness. Not worst-case \(\Lambda_{\max}\) on fixed smooth \(\mu_n\).

### Concentration / LD of list size for fixed smooth RS — [NOT FOUND]

No theorem found: “for \(\mathrm{RS}[\mathbb F,\mu_n,k]\), in the open interior band,
\(\Lambda_{\max}(m)\le\mathrm{poly}(n)A(m)\).”  
No large-deviation / Chernoff-style tail on \(\lvert\Lambda(\mathcal C,\delta,w)\rvert\)
uniform in \(w\) for that regime.

### Chai–Fan 2026/858 Poisson moments of list size \(M\) — [BREAKS]

**Statement.** Annealed / moment bounds on a list-size RV in FRI threshold-halving analyses.

**Regime.** Average over protocol randomness; not worst-case \(\Lambda_{\max}\) on \(\mu_n\)
(already flagged in `literature.md` / minimal reading list).

---

## Q2 — Second moment / variance of \(E_w\) fiber counts

### Paley–Zygmund / second moment as a **construction** tool (BSKR subspace polynomials) — [VERIFIED] wrong direction

**Statement.** Second-moment method on coefficients of subspace polynomials produces
received words with **many** nearby codewords (existence of large lists).

**Regime.** Proves **lower** bounds on \(\Lambda_{\max}\) (bad words exist). Does not
prove upper bounds \(\Lambda_{\max}\le\mathrm{poly}\cdot A\). Mechanism is complementary
to the needed concentration.

### Eli57 / 680 Lem. 3.7–3.8 / `Moments.lean` first–second moments — [VERIFIED] average only

**Statement.** \(\mathbb E_w[\lvert\Lambda\rvert]\) and \(\mathbb E_w[\lvert\Lambda\rvert^2]\) identities;
Paley–Zygmund for positive probability of nonempty lists.

**Regime.** Averages over words. Past annealed cutoff \(A(m)\ll 1\), these do not
control \(\max_w\lvert\Lambda(w)\rvert\). No \(\sqrt{q}\)-free upgrade to uniform tails
on \(\mu_n\) found.

### Joint-\(w\) variance of \(E_w\) fibers on \(\mu_{2^v}\) — [NOT FOUND]

No peer-reviewed bound on
\[
\mathrm{Var}\bigl(\#\{M\subset\mu_n:|M|=m,\,E_w(M)=z\}\bigr)
\]
(or higher moments) that forces \(\Lambda_{\max}\le\mathrm{poly}\cdot A\) in the prize
interior. \(w{=}1\) subset-sum asymptotics (Zhu–Wan lineage) remain dead ends at huge
index — no new joint-\(w\) variance result found that changes that.

### Character-sum / Weil estimates of fiber sizes — [BREAKS]

**Regime.** Typical errors \(\sim\sqrt{q}\) (or worse) → vacuous past \(m^*\) where \(A(m)\ll 1\).

---

## Q3 — Interior-band structured lower bounds (is the boundary the only bad point?)

### KKH 2026/782 + 680 Thm. 3.15 / App. C — [VERIFIED] **boundary only**

**Statement.** On smooth \(\mu_n\subset\mathbb F_p^\times\), there exist words with
\[
\lvert\Lambda(\mathcal C,\,\delta_{\min}-O_{\rho,c}(1/\log n),\,w)\rvert\ge n^c.
\]

**Regime arithmetic.** Radius loss \(\eta=\Theta(1/\log n)\) is exactly the
**reserve boundary**, not a constant-fraction interior point
(e.g. not \(\delta=(J+\delta_{\min})/2\)). Does **not** resolve the open interior.
Same construction family as App. C / C.6–C.7 (fiber pullbacks of vanishing sums).

### BSKR (subspace polynomials; full-field RS) — [VERIFIED] just-past-Johnson on **full field**; [BREAKS] as smooth-interior transfer

**Statement.** For \(\mathrm{RS}\) on \(\mathbb F_N\) (\(q=n\)), exist (and sometimes explicit)
words agreeing with super-poly many degree-\(K=N^\delta\) polynomials on
\(\approx N\sqrt{\delta}\) points — i.e. agreement at the **Johnson scale** from above.

**Regime.** (i) Evaluation domain = full field, not \(\mu_{2^v}\). (ii) Blowup sits at the
**lower** edge of “beyond Johnson,” not mid-band toward capacity. Warning shot that
structured domains can be bad immediately past \(J\); **not** a smooth-\(\mu_n\) interior
counterexample at constant gap from both endpoints.

### Proxigap cartography / F193 tower (internal) — [PLAUSIBLE, pending] empirical

**Statement.** Small smooth instances: structured lists stay small through much of the
Johnson–capacity gap and explode near capacity (README / Cartography).

**Regime.** Toy \(n\); consistent with “boundary-only” for \(\mu_n\), not a theorem.

### Structured word with super-poly list at \(\delta=(J+\delta_{\min})/2\) on \(\mu_n\) — [NOT FOUND]

No published construction found that places a smooth-domain super-poly list at a
radius **bounded away** from both Johnson and capacity by a positive constant
(or even by \(\omega(1/\log n)\)).

---

## Q4 — Delta watch (2026)

| Item | Interior \(\Lambda_{\max}\approx A\)? | Flag |
|---|---|---|
| KKH 2026/782 | Boundary lower bound only | **[CONCURRENT]** endpoint |
| ABF 2026/680 (July update) | States both grand challenges; Thm. 3.15 packages KKH | **[CONCURRENT]** meta |
| Crites–Stewart 2025/2046; BCHKS Thm 1.9 | Polarity CA/list; capacity kill | **[BREAKS]** for interior concentration |
| Diamond–Gruen 2025/2010 | Capacity PG counterexample (different geometry) | **[BREAKS]** |
| GG25 / Chai–Fan 858–861 | Capacity MCA for other codes; annealed FRI moments | **[BREAKS]** / wrong domain or average |
| GYXK / `ListToMCA` | List counterexamples ⇒ MCA lower bounds | **[BREAKS]** polarity, not \(\Lambda_{\max}/A\) |
| rs-mca (unrefereed) | Reserve / quotient lore | **[CONCURRENT]** not a proof of interior concentration |

No 2026 item found that proves worst-case ≈ average for \(\Lambda_{\max}\) on smooth
\(\mu_n\) in the open interior.

---

## (i) Ranked top-3 transferable

1. **KKH / 680 Thm. 3.15** — precise **boundary** lower bound; forces the question to be
   about the open interior (do not treat “near capacity” as “entire band”).
2. **Eli57 / Moments first–second moment scaffold** — correct average \(A(m)\); the missing
   step is a variance / truncation that upgrades to \(\max_w\).
3. **BSKR** — shows structured domains can blow up just past Johnson (full field); use as
   a caution when guessing “interior is automatically clean,” not as a smooth-\(\mu_n\)
   counterexample.

---

## (ii) Explicit [NOT FOUND] list (first-class)

1. \(\Lambda_{\max}(m)\le\mathrm{poly}(n)A(m)\) for smooth \(\mathrm{RS}[\mathbb F,\mu_n,k]\)
   throughout the **open interior** band.
2. Uniform tail / large-deviation bound on \(\lvert\Lambda(\mathcal C,\delta,w)\rvert\) in that band.
3. Joint-\(w\) **variance** (or higher moment) of \(E_w\)-fiber sizes on \(\mu_{2^v}\) that
   implies (1) without \(\sqrt{q}\) vacuity.
4. Smooth-\(\mu_n\) structured word with super-poly list at radius bounded away from
   **both** Johnson and capacity (interior lower bound).
5. Transfer of BSKR subspace-polynomial blowups to fixed \(\mu_{2^v}\) at mid-band radii.

---

## (iii) Attack note (synthesis)

**Belief.** **Open interior; likely true that the boundary is the only proven bad point
for smooth \(\mu_n\).** Closest positive evidence: KKH/App. C blowups sit at
\(\eta=\Theta(1/\log n)\); small-scale cartography stays quiet mid-band; average \(A(m)\)
already \(\ll 1\) past \(m^*\). Closest negative caution: BSKR full-field super-poly lists
immediately past Johnson — so “structure + just past \(J\)” can be fatal on *some*
domains; that does not yet give a smooth mid-band counterexample.

**Preferred route: Q2 second-moment / truncated variance (not MCA imports).**

**First identity to try (Lemma L1 — truncated pair correlation of \(E_w\) fibers).**

Fix \(m\) in the open interior and \(w=m-k\). For indicators
\[
X_z=\#\{M\subset\mu_n:|M|=m,\,E_w(M)=z\},
\]
establish
\[
\sum_z\mathbb E\bigl[X_z(X_z-1)\bigr]
\;\le\;
\mathrm{poly}(n)\cdot\bigl(\mathbb E\sum_z X_z\bigr)^2
\]
**after removing an explicit condensate class** of \(M\) (antipodal / Lam–Leung vanishing
configurations of bounded description length — the structured sublist). Equivalently:
pair correlation of distinct \(m\)-sets with the same \((e_1,\ldots,e_w)\) is dominated by
the product of averages once condensate collisions are subtracted.

**Why this can avoid \(\sqrt{q}\) vacuity.** Do not estimate exponential sums over
\(\mathbb F_q\). Count **combinatorial** intersections of two \(m\)-sets
\(M\neq M'\) with \(E_w(M)=E_w(M')\): equal elementary-symmetric vectors imply equal
characteristic polynomials of degree \(\le w\) on the disagreement, i.e. a low-degree
polynomial identity on \(\mu_n\). Bound the number of colliding pairs by enumerating
bounded-complexity relation patterns (condensate) plus a gas term controlled by
\(A(m)^2\cdot\mathrm{poly}(n)\). Character sums enter only if one expands indicators in
additive characters — refuse that expansion for the gas term.

**Kill criteria.**
- Exhibit a smooth \(\mu_n\) word with \(\lvert\Lambda\rvert\ge n^{\omega(1)}A(m)\) at some
  interior \(m\) (bounded away from both endpoints) → belief dies.
- Prove L1 (or a Chebyshev upgrade \(\Lambda_{\max}\le\mathrm{poly}\cdot A\)) → list grand
  challenge closes in the interior; KKH remains the boundary.

**Proxigap sync.** This is the **list** face (`core_object.md` \(\Lambda_{\max}\)). MCA face
remains line-decoding \(\alpha\) / agreement-set lists (`map_680`, lit sweep #4). Do not
merge the two into one theorem statement.

**Method follow-up.** √q-free structure-plus-remainder techniques for the gas/residual
step: [`lit_sweep6_structure_remainder_methods.md`](lit_sweep6_structure_remainder_methods.md).
