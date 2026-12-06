# __When a Limit Is Not a Corner: One-Sided, Void, Swallowed and Reversed__

----> <a href="../articles_physics_simplified/when-a-limit-is-not-a-corner-one-sided-void-swallowed-and-reversed_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** A corner is a limit that has been disciplined, and the discipline has four obligations — truncation, arrow, check, named failure — stated in [The Discipline of a Limit](the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html). That article describes a limit that works. This one describes the four ways a limit fails to be a corner at all, and the four failures are not degrees of inaccuracy: each is a different reason why the result is not a result.

**Why a separate article.** A checklist that only describes success cannot reject anything. The four obligations tell an author what to write down; they do not tell a reader what to look for when the write-up is wrong despite following them. The four failures below are what a reader looks for, and every one of them has been mistaken for a corner in print.

## One-Sided: The Limit Exists in One Direction Only

**What it is.** The ratio can be sent to zero from above and not from below, or the limit's value depends on the sign of the approach. The corner then describes a half-line and is quoted as though it described the line.

**Why it is easy to miss.** A physical ratio is usually positive — a mass over an energy, a velocity over the signal speed — so the negative side does not exist and no one checks it. The failure appears where the ratio is analytically continued, or where its sign is physical: a chemical potential against a temperature, an energy against a gap, a coupling against its critical value. A limit taken through one of those is a statement about the phase on one side and says nothing about the other.

**What the corner owes.** The domain, stated as an interval and not as a point, and the behaviour at the boundary of the interval, stated separately from the behaviour inside it. **A corner whose domain is not written is a corner that has not been located.**

## Void: The Limit Does Not Exist, or the Parameter Is Not Small Anywhere

**What it is.** Two forms, and the second is the one that is argued about. The first: the limit does not exist, because the quantity has no limit and the expansion is asymptotic in a variable that never becomes small. The second: the limit exists formally, but the ratio is of order one everywhere in the domain of interest, so the expansion's first term is not dominant and its truncation is not a correction.

**The strong-coupling form, which is the corpus's worked case.** The strong coupling is not small, so no expansion in it converges, and the corner is reached by not taking a limit at all: the configuration is non-perturbative, and what is computed is a weight rather than a series. Calling that a corner is legitimate only if the failure of the expansion is stated as the corner's content — the instanton weight is the answer precisely because the series is void.

**What the corner owes.** A statement of which form applies, and, for the second, the range over which the ratio is small enough for the truncation to be a correction. **A corner whose first term is not dominant is not a corner; it is the origin with a mislabelled error bar.**

## Swallowed: The Error Bar Is Larger Than the Correction It Qualifies

**What it is.** The neglected term is bigger than, or comparable to, the term kept. The corner's prediction is then indistinguishable from the origin's, and the corner has no content — not because it is wrong, but because nothing it says can be tested.

**Why it happens.** Two reasons, both common. The first is a corner taken too shallowly: the ratio is $0.3$, not $0.03$, and the second term is a tenth of the first. The second is a correction that is small for a structural reason the corner ignores — a symmetry that suppresses the first neglected term, so that the estimate from power counting overstates it, or an accidental cancellation that understates the next one.

**The test.** Compare the size of the first neglected term with the size of the effect the corner claims to compute. If the neglected term is larger, the corner's ledger entry is the origin's entry, and the honest report is that the corner adds nothing over the origin at that accuracy. **A correction smaller than its own error is a null result, and it must be reported as one.**

## Reversed: The Limit Flips the Sign of the Effect

**What it is.** The corner does not merely approximate the effect; it reproduces it with the wrong sign, or destroys a term whose sign was the point. The result is not inaccurate — it is qualitatively wrong, and no increase in order repairs it.

**The corpus's case, and it is the sharpest.** A symmetry that holds at the classical level can fail after the quantum limit, and the failure is a sign that no classical bookkeeping contains: the current that was conserved by the classical variation is not conserved by the regularised determinant, and the anomaly's coefficient is fixed rather than adjustable. A reader who takes the classical corner and expects the quantum sign finds the opposite of what the full display says, and no error bar on the classical corner warns of it.

**The other form.** An order of limits that reverses an effect, as the two non-commuting pairs of [the previous article](the-coordinates-of-an-approximation-ratios-not-parameters.html) do: the Thomas half exists in one order and not the other, and the anomalous moment is $g-2$ in one order and zero in the other. In both, the sign or the existence of the effect is a property of the path, and a corner that does not name its path has not determined the sign.

**What the corner owes.** A statement of what the limit can reverse, and a check against a case where the sign is known independently. **A corner that reverses a sign is not a corner that is wrong; it is a corner applied outside the domain where its own expansion is valid, and the boundary of that domain is the thing that must be printed.**

## The Four Failures in One Table

| failure | what is wrong | what the ledger shows | the repair |
|---|---|---|---|
| one-sided | the domain is a half-line quoted as a line | a prediction valid on one side only | state the interval and the boundary behaviour |
| void | no limit, or the ratio is of order one | the first term is not dominant | state the failure as the corner's content, or withdraw the corner |
| swallowed | the neglected term exceeds the kept one | the fifth column is larger than the fourth | report the null result, or take the corner deeper |
| reversed | the sign or existence is an artefact of the order | the check disagrees with a known case | name the path, and bound the domain |

**Read the table with the four obligations.** The obligations are what a corner must contain; the failures are what it must not be. An author who satisfies the four obligations and falls into one of the four failures has written a complete account of something that is not a corner, and the ledger's fifth column is where a reader sees it first.

## Summary

A limit fails to be a corner in four ways: it exists on one side only; it does not exist, or its ratio is of order one throughout the domain; its error bar exceeds its correction; or it reverses the sign of the effect it is meant to compute. Each has a ledger signature and a repair. The fifth column is where a reader sees all four.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| one-sided | a limit valid on one side of its ratio's zero only |
| void | no limit, or a ratio of order one throughout the domain |
| swallowed | a first neglected term larger than the kept term |
| reversed | a sign or an existence that depends on the order of the limits |
| fifth column | the error entry of an approximation's ledger |
| path | the order in which a corner's limits are taken |

## Further Reading

- [The Discipline of a Limit: Truncation, Error Bar, Arrow and Check](the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html), the four obligations a corner must satisfy, which this article's four failures are the complements of.
- [The Coordinates of an Approximation](the-coordinates-of-an-approximation-ratios-not-parameters.html), the ratios whose limits these failures afflict.
- [The Ledger of a Case](../../../articles_physics/the-ledger-of-a-case-rows-vertices-parameters-and-the-arithmetic-that-closes.html), where the fifth column is defined.
- [The Large-Coupling Corner](the-large-coupling-corner-the-non-perturbative-limit-and-what-it-refuses.html), the void form, performed and declared.
- [The Trace Anomaly](../../../articles_physics/the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html), the reversed form, with the sign fixed by the determinant and not by the variation.
