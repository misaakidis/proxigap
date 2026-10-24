/-
# TerminalLean — the Proximity Prize's terminal proof chain

Self-contained formalization of the prize definitions ([ABF26], ePrint
2026/680) in the grid-native form of rounds R331/R332, together with the
five terminal obligations T1–T5, and — under `Chain/` — the parametric
items of `CHAIN.md` (repo root): A9's locator dictionary and Part B's digit
calculus, in any commutative ring.  Reading order = import order below;
each module's header explains its mathematics in prose, and `README.md`
§"How to read the Lean" is a primer for readers new to Lean.
-/
import TerminalLean.Basic
import TerminalLean.List
import TerminalLean.MCA
import TerminalLean.Filtration
import TerminalLean.RS
import TerminalLean.Pencil
import TerminalLean.Instance
import TerminalLean.Obligations
import TerminalLean.R125
import TerminalLean.Chain.PartA
import TerminalLean.Chain.Esymm
import TerminalLean.Chain.Locator
import TerminalLean.Chain.Digital
import TerminalLean.Chain.BinomialLine
import TerminalLean.Chain.Carry
import TerminalLean.Chain.CarryCount
import TerminalLean.Chain.Budget
import TerminalLean.Chain.Crystal
import TerminalLean.Chain.Census
import TerminalLean.Chain.Ceilings
import TerminalLean.Chain.Polyphase
import TerminalLean.Chain.Symmetry
import TerminalLean.Chain.WidthOne
import TerminalLean.Chain.Stratum
import TerminalLean.Chain.SquareStratum
import TerminalLean.Chain.Lucas
import TerminalLean.Chain.ClosedForm
import TerminalLean.Chain.Moments
import TerminalLean.Chain.Gate
import TerminalLean.Chain.Corner
import TerminalLean.Chain.Transfer
import TerminalLean.Chain.Scope
import TerminalLean.Chain.Bridge
import TerminalLean.Chain.Shrink
import TerminalLean.Chain.Slack
