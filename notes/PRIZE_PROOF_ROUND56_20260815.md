# THE PRIZE, RIGOROUSLY — ROUND 56: extinction groups — crystallography's own answer is that absences are not enough
**2026-08-15.** Searched the crystallographic literature for a technique that would settle R55's
question — *are the low-order absences systematic or accidental?* The field has a precise, named, and
**negative** answer, plus a standard prescription. Neither solves the prize; both sharpen it.

> **Extinction groups.** Different space groups can produce **identical** systematic absences, so
> they are indistinguishable from absence data alone. **The 230 space groups collapse to 99
> extinction groups.** What a diffraction experiment determines is the *extinction symbol*, not the
> space group; *"if multiple space-group choices exist within the extinction class, then additional
> information must be brought to bear."*
>
> So crystallography's own answer to "can absences tell you the symmetry?" is **no, not by
> themselves — and here is exactly how much is lost.** It never tries to resolve the ambiguity from
> absences; it always brings in something else.

---

## 1. The named result, and what it says

An **extinction group** is the set of space groups producing identical reflection conditions. Two
structures in the same extinction group are experimentally indistinguishable by absences, however
good the data. The reduction is `230 → 99`.

In information terms, the absence pattern determines the space group to within a factor of `2.32`:
it carries `log₂99 = 6.63` bits of the `log₂230 = 7.85` bits of space-group identity, leaving
**`1.22` bits — about 16% — undetermined.**

This is exactly R38 §3's maximum-entropy argument, arrived at from inside the discipline and with a
number attached: **the absence pattern is a lossy invariant, and the loss is quantifiable.**

## 2. The comparison, and it is not the one I expected

Setting our numbers beside theirs (R31 §8b, rate 1/8):

| | configuration entropy | determined by absences | left undetermined |
|---|---|---|---|
| **space groups** | `7.85` bits | `6.63` bits | **`1.22` bits — a factor `2.3`** |
| **the prize** | `1 132 492` bits | `1 044 480` bits | **`88 012` bits — a factor `2^{88012}`** |

**Fractionally we are in better shape than crystallography** — the band pins `92%` of the
configuration entropy against their `84%`. The difference is entirely one of scale: `16%` of a
seven-bit invariant is an ambiguity between two or three candidate groups, which a chemist resolves
over lunch; `8%` of a million-bit invariant is `2^{88012}` candidates.

> **The absence data is proportionally *more* determining here than in crystallography, and useless
> anyway, because the space it has to determine is astronomically larger.** That is the cleanest
> statement of the difficulty I have been able to make, and it comes from the comparison rather than
> from either side alone.

## 3. The prescription, and where it lands

When the extinction symbol is ambiguous, the discipline does not look for a cleverer absence
argument. It **brings external information**: intensity statistics (the `⟨|E²−1|⟩` tests of R44),
chemical knowledge — bond lengths, coordination, composition — or a trial refinement in each
candidate group.

Transposed, the prescription is unambiguous and it lands exactly where this programme's own
accounting landed:

> **Use the fact that the configuration comes from the code.** Our "chemistry" is the algebraic
> constraint that an agreement set is the symmetric difference of two sets on which actual codewords
> agree. R41 §8b.4 identified precisely this as the unused hypothesis — *"the count uses nothing
> about the pairs arising as symmetric differences of codeword-carrying agreement sets"* — and priced
> what it would have to be worth: **one twelfth of a bit per coordinate closes rate 1/8.**

Crystallography and this investigation therefore agree, independently, on both the diagnosis and the
prescription. That is worth something: it means the gap is not an artefact of how the problem has been
set up here.

## 4. What the search did not find

No technique for **bounding the number of structures consistent with a given absence pattern**. The
literature treats absences as a *classification* device — they narrow the space group to an extinction
class — and the classes are enumerated, not bounded by an argument that would transfer to counting
configurations. Nor is there a theorem separating systematic from accidental absences: the working
distinction is that systematic ones *"follow predictable patterns along specific Miller index
directions"* while accidental ones *"appear randomly"* — which is the test R55 ran, and it is
diagnostic rather than probative.

**So the search closes the crystallographic route to the prize itself.** Rounds 43, 49 and now 56 have
each asked whether the discipline holds the missing piece — for upper bounds, for proof technique, and
for absence analysis respectively — and each has returned the same answer: the tools coincide with
what is already held, and the one prescription it offers is the one already identified as missing.

## 5. Status

Unchanged. The attack half is evaluated (R41 §1); the safety half needs a smooth-domain list bound,
and neither crystallography's upper-bound machinery (R43: it *is* the Johnson bound), its proof
techniques (R49: three deployed and saturated, one needs `ℤ`), nor its absence analysis (this round)
supplies it. What all three do supply is confidence that the obstruction is real and correctly
located.

## 6. Fences

The `230 → 99` reduction and the quoted prescription are from the search results and were **not
verified against the International Tables**; other sources give slightly different counts for the
number of extinction symbols (values near 120 also appear in the literature), and §2's bit arithmetic
would shift accordingly by a few tenths of a bit without affecting the comparison. Our figures are
R31 §8b's at rate 1/8 and inherit that section's status as a first-moment computation. §3's
identification of "chemistry" with the codeword hypothesis is an analogy of role; no mechanism for
exploiting it is proposed here, and R41's price for it stands unpaid. **The prize is not proved.**
