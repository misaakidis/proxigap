/-
# TerminalLean — the Proximity Prize's terminal proof chain

Self-contained formalization of the prize definitions ([ABF26], ePrint
2026/680) in the grid-native form of rounds R331/R332, together with the
five terminal obligations T1–T5.  Reading order = import order below;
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
