# Smooth domains, proximity, and small subgroups
*(undergraduate-style sketch)*

## 1. Reed–Solomon codes in one paragraph

Fix a finite field \(\mathbb{F}_q\) and a set \(L\subset\mathbb{F}_q\) of size \(n\) (the **evaluation domain**). The Reed–Solomon code of dimension \(k\) is
\[
\mathrm{RS} = \bigl\{\,(f(x))_{x\in L} : f\in\mathbb{F}_q[X],\ \deg f < k\,\bigr\}.
\]
A string \(w:L\to\mathbb{F}_q\) is **\(\delta\)-close** to the code if some codeword agrees with \(w\) on at least a \((1-\delta)\)-fraction of positions.

STARKs repeatedly test: “is this long string close to a low-degree polynomial?” Soundness needs a **proximity gap**: either almost every random combination of strings is far from the code, or there is a single algebraic explanation. The Proximity Prize asks for the largest safe distance \(\delta^*\) at cryptographic error \(2^{-128}\).

---

## 2. Why “smooth” domains?

In practice \(L\) is not a random set. For FFTs one takes \(L\) to be a **multiplicative subgroup** of \(\mathbb{F}_q^*\), typically of 2-power order. Such domains are called **smooth**.

That convenience has an arithmetic cost: subgroups have **extra additive structure**.

---

## 3. The small circle inside a huge field

Let \(p\) be a large prime (the field size) and let \(s\) be a small 2-power dividing \(p-1\) (e.g. \(s=128\) while \(p\approx 2^{31}\) or \(2^{64}\)).

There is a unique cyclic subgroup of order \(s\):
\[
\mu_s = \{1,\omega,\omega^2,\dots,\omega^{s-1}\} \subset \mathbb{F}_p^*,
\]
where \(\omega^s=1\) and no smaller positive exponent works.

**Picture.** The field has \(p\) elements. The subgroup \(\mu_s\) has only \(s\) elements — a tiny multiplicative “circle” inside a huge additive world.

FRI / folding arguments keep looking at sums of elements of such small subgroups. The key combinatorial question is:

> Do \(t\)-fold sums of elements of \(\mu_s\) **spread out** over \(\mathbb{F}_p\), or do they **concentrate** on a few values?

Spread-out \(\approx\) good for soundness (“admissible”). Concentration \(\approx\) huge lists / bad proximity behaviour.

---

## 4. A toy example of forced concentration

In any field of odd characteristic, if \(\zeta\in\mu_s\) then \(-\zeta=\zeta^{s/2}\) is also in \(\mu_s\), and
\[
\zeta + (-\zeta) = 0.
\]
So some additive relations are **forced by algebra over \(\mathbb{C}\)** (classification: Lam–Leung). They exist for every prime \(p\). Call these the **condensate** (rigid, predictable).

Other relations
\[
\zeta_1+\zeta_2+\zeta_3+\zeta_4 \equiv 0 \pmod p
\]
may hold for some \(p\) and fail for others. Call these **accidents** / the **gas**.

---

## 5. Two statistics that disagree

**Average behaviour (\(\ell^2\)).**  
Sample many random \(t\)-subsets of \(\mu_s\) and look at their sums. Collision counts look like a uniform random map into \(\mathbb{F}_p\) (birthday paradox). Empirically this holds for BabyBear at \(s\in\{64,128,256\}\).

**Worst-case behaviour (\(\ell^\infty\)).**  
The largest fiber — “how many subsets share the same sum?” — can be enormous because of the forced antipodal structure. That drives list-decoding / proximity lower bounds near capacity (KKH).

**Moral.**  
*Averages can look random while extremes are structured.*  
Birthday tests see the gas; adversarial lists see the condensate.

---

## 6. A precise bookkeeping identity (weight 4)

Additive energy of a set \(G\) counts ordered solutions to \(x+y=z+w\):
\[
E^+(G) = \#\{(x,y,z,w)\in G^4 : x+y=z+w\}.
\]
For \(G=\mu_s\) one has the exact split
\[
E^+(\mu_s) = \underbrace{3s^2-3s}_{\text{forced / condensate}} + \underbrace{24s\cdot V_4}_{\text{accidents / gas}},
\]
where \(V_4\) counts nontrivial projective vanishing 4-sums (up to scaling).  
When \(V_4=0\), energy is exactly the Lam–Leung minimum. Accidents appear when \(s\) grows past a threshold depending on \(p\).

Heuristic / empirical law:
\[
V_m \approx \mathrm{Poisson}\Bigl(\frac{s^{m-1}}{m!\,p}\Bigr),
\qquad
\text{onset } s_m(p) \approx (m!\,p)^{1/(m-1)}.
\]
For BabyBear, weight-4 accidents begin near \(s=4096\), matching the formula.

---

## 7. What is proved vs what is open

| Statement | Status |
|---|---|
| Exact energy identity \(E^+=3s^2-3s+24s\cdot V_4\) (finite combinatorial half) | Mechanized in Lean (`EnergyIdentity.lean`; 0 `sorry`) |
| Near-capacity list / proximity failures from condensate structure | Published (KKH); not new |
| Average accidental energy \(\mathbb{E}_p[T_{\mathrm{acc}}]=O(s^5/p)\) | Proved (incidence + cyclotomic norms + primes in APs) |
| Hybrid \(m=4\): \(\mathbb{E}_p[T_{\mathrm{acc}}]\ll\min(s^5/p,\,s^{49/20}\mathrm{polylog})\) | Proved (MRSS subgroup energy + average bound) |
| Sharp average \(\sim s^4/p\) | Open — needs Lemma A.5.2\* (\(\theta<2\)); partial pair-vanishing in §A.5.3 (no \(\theta\) yet) |
| BabyBear admissibility at protocol scales | Strong empirical evidence |
| Exact prize \(\delta^*\) for MCA / interleaved codes | Open |

---

## 8. Takeaway

**STARKs evaluate polynomials on FFT subgroups; those subgroups are small multiplicative circles whose additive sums are mostly well-spread, except for a rigid cyclotomic condensate (and a thin Poisson gas), and the Proximity Prize is about how close you can push decoding before that structure breaks cryptographic soundness.**

**Gas-law utility.** The Poisson / \(s^m/p\) law separates the always-on cyclotomic tax (condensate; drives KKH lists) from the prime-dependent tax (gas). At deployed scales \(s\sim\log p\), the gas is negligible on average, so FRI proximity for BabyBear-type primes is not ruined by accidental collisions — only the condensate can hit a \(2^{-128}\) budget. It does **not** pin prize \(\delta^*\).

---

## Exercises

1. Show that if \(s\) is even and \(\omega\) has order \(s\), then \(-1=\omega^{s/2}\in\mu_s\).  
2. Why does \(E^+(\mu_s)\ge 3s^2-3s\) for any field? (Count trivial solutions to \(x+y=z+w\).)  
3. If sums were perfectly uniform, estimate the birthday collision count among \(N\) random \(t\)-subset sums in \(\mathbb{F}_p\).

---

## Pointers in this repo

- Corpus index: `CORPUS.md`
- Physics primer (REM / two-fluid / annealed–quenched): `physics_primer_rem_two_fluid.md`
- Annotated reading list: `minimal_reading_list.md`
- Full submission draft: `submission_stark_prime_admissibility.md`
- Corrected claims only: `proximity_prize_report.md`
- Computations: `reproduce.py`, `verify_avg_v4.py`, `verify_birthday.py`
- Lean: fully mechanized energy identity: `../Proxigap/EnergyIdentity.lean`
