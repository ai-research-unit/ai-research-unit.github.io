# __The Coordinates of an Approximation: Ratios, Not Parameters__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-coordinates-of-an-approximation-ratios-not-parameters_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim, and it is the article's first sentence.** *The coordinates of an approximation are ratios, not parameters.* A parameter is a number the theory must be given; a coordinate of an approximation is a comparison between two things the theory already contains, and it is the comparison that can be small. Sending a parameter to zero is a specialisation and is exact; sending a ratio to zero is a limit and owes an error bar. Every confusion in this half of the section follows from mistaking one for the other.

**Why "small" needs a ratio.** A coupling of $0.3$ is neither small nor large until it is compared with something: with $1$, if the expansion is in powers of the coupling, or with a second coupling, if the expansion is in their ratio. A mass of $3.2676\times10^{-20}$ is neither small nor large until it is compared with the energy in play. A quantity with dimensions cannot be small; only its ratio to a scale of the same dimensions can.

**The consequence for the ledger.** Each coordinate of an approximation contributes exactly one entry to the fifth column of [the ledger](../../../articles_physics/the-ledger-of-a-case-rows-vertices-parameters-and-the-arithmetic-that-closes.html): the size of the first neglected term, measured in that ratio. A corner with no ratio is a case, not a corner.

## The Six Coordinates

| coordinate | the ratio | small means | what the corner keeps |
|---|---|---|---|
| the action quantum | $\frac{1}{2\pi}$ over the action of the configuration | many action quanta per classical trajectory | the classical path, with a phase |
| the velocity | $v/c$ | slow compared with the signal speed | the leading order in $v/c$, with spin |
| the momentum | $p/\Lambda$ | soft compared with the cut-off | a truncated display of bounded dimension |
| the coupling | $\alpha$, and $\alpha_s$ separately | weak compared with $1$ | the loop expansion, term by term |
| the multiplicity | $1/N$ with the gradient ratio $\ell/L$ | many constituents, slowly varying | a mean field, with a finite gradient correction |
| the adiabatic ratio | $\frac{1}{2\pi}\,\partial S)$ | the phase varying slowly along the path | a transported amplitude and a precessing spin |

**The coupling column needs splitting, and that is the fix.** $\alpha$ and $\alpha_s$ are not one coordinate. The electromagnetic coupling is small and the strong one is not, so a corner that expands in "the couplings" is undefined: it must name which, and the two corners it names are different corners with different domains.

**The multiplicity column needs a second quantity.** $1/N$ alone does not bound a gradient. The mean-field corner requires both many constituents and a slowly varying configuration, and the ratio that measures the second is the microscopic length over the scale on which the field varies. A corner that sends $1/N$ to zero and says nothing about $\ell/L$ has not specified its error bar.

**The adiabatic column is a ratio of a length to a length.** $\frac{1}{2\pi}\partial S)$ compares the action quantum, $\frac{1}{2\pi}$ per radian, with the action's variation over one wavelength, $\partial S$; it is a statement about how many quanta fit in a wavelength and therefore how slowly the phase turns.

## Why the Coordinates Are Not One Parameter

**A fast particle at macroscopic action.** An object with $v/c=0.999$ can have an action of many quanta, so the velocity coordinate and the action-quantum coordinate are independent, and a corner may sit deep in one and at the origin of the other. That is not a defect of the list; it is the reason the list has six entries and not one.

**The general statement.** The coordinates are six independent dials, and a corner is a point in the six-dimensional space, not a place on a line. Ordering the corners by "how approximate" they are is therefore meaningless: two corners can be incomparable, each deep in a different coordinate.

## The Two Pairs That Do Not Commute

**What non-commutation means here, and why it is the article's payoff.** Two limits that do not commute give different answers depending on their order, so a corner is a *path* and not a point, and the path is part of the result. The corpus has two such pairs, and both differences are computable.

**The first pair: the action quantum against the velocity.** Taking $\frac{1}{2\pi}\to0$ first and then $v/c\to0$ gives a classical spinning particle with a spin–orbit coupling of one half — the Thomas half, which exists only in this order. Taking the limits the other way gives no precession at all and no half to find. The difference is not an error bar; it is a term one order produces and the other does not.

**The second pair: the action quantum against the momentum.** Taking the loop sum first and then the derivative cut gives $g=2\left(1+\alpha/2\pi+\cdots\right)$; taking the cut first gives $g=2$ exactly, because the cut deletes the very loop that supplies the correction. The anomalous moment is therefore a statement about the order of the two limits and not about either one alone.

**The rule the pairs impose.** A corner must be specified by its path, and a paper that names only its endpoint has left the answer undetermined. That is the sense in which the lattice is not a lattice of points.

## Building a Lattice for Another Model

**What transfers.** The six coordinates are structural: every model with a condensate has a velocity ratio and a mass ratio; every model with a cut-off has a momentum ratio; every model with more than one coupling has coupling ratios. A model with fewer of these has fewer coordinates and therefore a smaller lattice, not a different kind of lattice.

**What does not transfer.** The corners that expand in a ratio the model does not contain. A phase with one coupling and no condensate has no velocity ratio and no coupling ratio, so the velocity and mass corners do not exist there, and a case that claims one has invented a coordinate.

**The recipe, in three lines.** List the model's parameters and its scales; form every ratio among them that is dimensionless; discard the ratios that no field content can make small; and state, for each surviving ratio, the size of the first neglected term. The lattice is the list, and the model's own sections fill its corners.

## Summary

The coordinates of an approximation are ratios, not parameters. Six of them are used in this corpus: the action quantum, the velocity, the momentum over the cut-off, the couplings — with the electromagnetic and the strong ones kept apart — the multiplicity with its gradient, and the adiabatic ratio. Two pairs do not commute, and both differences are computable, so a corner is a path. A model with fewer ratios has a smaller lattice, not a different one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $v/c$ | the velocity coordinate; slow against the signal speed |
| $p/\Lambda$ | the momentum over the cut-off; soft against the truncation |
| $\alpha$, $\alpha_s$ | the two coupling coordinates, kept apart |
| $1/N$, $\ell/L$ | the multiplicity and the gradient ratio; both required for mean field |
| $\frac{1}{2\pi}\partial S)$ | the adiabatic ratio; quanta per wavelength |
| path | the order in which a corner's limits are taken |

## Further Reading

- [The Approximation Lattice: Six Coordinates, Eight Corners](the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html), the same coordinates worked into eight corners for one model.
- [Classical Non-Relativistic: $\frac{1}{2\pi}\to0$ First, Then $v/c\to0$](classical-non-relativistic-planck-first-then-velocity.html), the first non-commuting pair performed in the order that keeps the Thomas half.
- [The Eight Corners in One Table](the-eight-corners-in-one-table.html), the worked example that supplies the anomalous moment.
- [The Ledger of a Case](../../../articles_physics/the-ledger-of-a-case-rows-vertices-parameters-and-the-arithmetic-that-closes.html), where the fifth column these coordinates fill is defined.
- [When a Limit Is Not a Corner](when-a-limit-is-not-a-corner-one-sided-void-swallowed-and-reversed.html), the four ways a coordinate can fail to define a corner.
