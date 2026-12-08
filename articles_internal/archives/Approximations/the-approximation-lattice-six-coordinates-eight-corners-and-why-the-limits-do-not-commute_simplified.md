# __The Approximation Lattice: Six Coordinates, Eight Corners, and Why the Limits Do Not Commute (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The complete Lagrangian is one point in a space of theories, and every calculable statement in physics is a different point reached from it by shrinking one or more of six independent coordinates, giving eight named corners — one of them the origin — and at least two pairs of limits that do not commute.

$$
6\ \text{coordinates},\qquad 8\ \text{named corners},\qquad \text{at least }2\ \text{pairs of limits that do not commute.}
$$

A lattice rather than a list, because a list — non-relativistic quantum mechanics, the classical limit, the Fermi theory — has no relation between its entries and no statement of where one stops being usable, and so cannot answer the only question that matters when a number is quoted: is this error dominated by the approximation just made, or by one made three steps earlier.

No corner adds a term, with two named exceptions — the $\theta$ line that unitary gauge had hidden and the equation of state no row of the census contains — so every other move is a discarding of a loop, a component, a derivative or a non-perturbative sector, and discarding is the only operation that keeps the parameter count at nineteen.

## The Load-Bearing Ideas

### 1. The six coordinates

| # | Coordinate | Small when | What vanishes with it |
|---|---|---|---|
| 1 | $\frac{1}{2\pi}$ (the constant of action over $2\pi$), or the loop order | tree level | loops, running, anomalies, vacuum polarisation, every width that is a loop effect |
| 2 | $v/c$, or $p^2/m^2$ | non-relativistic | antiparticles, pair production, every relativistic correction including spin–orbit |
| 3 | $p/\Lambda$ ($\Lambda$ the scale of the tower) | low energy | operators of dimension five and above, hence every contact term and non-renormalisable coupling |
| 4 | $\alpha$ (fine structure), $\alpha_s$ (strong), $y$ (Yukawa) | perturbative | solitons, instantons, monopoles, confinement, the whole non-perturbative sector |
| 5 | $1/N$ (inverse number of lines) and the gradient | mean field | the quantum potential, fluctuations, the discrete spectrum |
| 6 | $\frac{1}{2\pi\partial S}$ ($\partial S$ the action's variation), or $\partial S$ large | adiabatic, eikonal | interference, the fringe contrast between separated amplitudes |

The numbers, so that the coordinates are not abstractions: $\alpha=1/137.036$; $\alpha_s(m_Z)=0.118$ and rising below it; $v/c=Z\alpha=7.3\times10^{-3}$ for the electron in hydrogen, so $(v/c)^2=5.3\times10^{-5}$; $p/\Lambda$ equal to $1$ at the scale of the completions the corpus does not name and $10^{-3}$ at the electroweak scale in a process at $3.2676\times10^{-21}$; and $N=3$ for colour. $\Lambda$ is the coordinate that is not a parameter of the list: it appears in no row of the forty-nine and in none of the nineteen, it is the scale at which the eight-line Lagrangian stops being the whole story, and the theory is silent about its value — so sending $p/\Lambda\to0$ states something about the process and nothing about the theory.

### 2. Why six and not one

A single "small parameter" is a category error, and the numbers show it: four of the six are of order $10^{-3}$ to $10^{-1}$, one is $1/3$ at best, and one can be anything — a muon in a storage ring has $\gamma=29.3$, so $v/c=0.99942$ and the relativistic coordinate is not small at all while the quantum one is as small as ever.

They do not move together: $\alpha_s$ grows as the other coordinates shrink, $v/c$ grows with energy while $p/\Lambda$ grows with it too, so an experiment that improves one makes the other worse, and $1/N$ is stuck at $1/3$ and cannot be improved by any experiment — which is the honest reason the mean-field corner is the least predictive of the seven.

What the six have in common is only the origin: each is a ratio of a quantity the process supplies to a quantity the theory supplies — an energy to a mass, a coupling to $4\pi$, a wavelength to a curvature scale — which is why the lattice is finite-dimensional and its corners enumerable.

### 3. Every corner subtracts

Each corner is written $\mathcal{L}_{\mathrm{corner}}=\mathcal{L}^{(4)}-\mathcal{L}_{\text{discarded}}$, with $\mathcal{L}_{\text{discarded}}$ a named set of terms, and the seven corners after the origin are: $h\to0$ giving Klein–Gordon, Proca, Dirac and Madelung–Hamilton–Jacobi; $h\to0$ then $v/c\to0$ giving Pauli and then Schrödinger with the Thomas factor; $v/c\to0$ alone giving NRQED; $h\to0$ with $\partial S$ large giving Hamilton–Jacobi with the BMT equation and Thomas precession; $p/\Lambda\to0$ giving the Fermi theory and then the renormalisable Standard Model; $1/N\to0$ with gradients giving the relativistic spin fluid; and $\alpha_s$ large giving solitons and instantons.

Cases 2 to 8 introduce no new parameter, each being the complete Lagrangian with something discarded; case 8 is the exception in both directions, since it discards the expansion rather than a term and is the only corner whose error bar the section cannot supply.

One case leaves the display untouched, and that is a result: for $h\to0$ nothing is deleted, because a loop is a correction to a coefficient and not a term of $\mathcal{L}$ — the corner is $\mathcal{L}^{(4)}$ evaluated at tree level, and the distinction between deleting a term and dropping a correction is exactly the distinction between a case and a correction.

### 4. The two non-commuting pairs

$\frac{1}{2\pi}$ and $v/c$, which is the Thomas precession: taking $h\to0$ first leaves the spin a relativistic object whose precession is the BMT equation, and expanding that in $v/c$ leaves a spin–orbit term with coefficient $\tfrac12$ of the naive value; taking $v/c\to0$ first makes the spin a Galilean vector that does not precess, and the $\tfrac12$ has nowhere to come from. So the commutator of the two limits is the Thomas term itself: the naive coefficient is the one a scalar's angular momentum would have, the measured coefficient is half of it, and the difference is the Wigner rotation of the frame that carries the spin — a definite, computable term and not a remainder of unknown size.

$\frac{1}{2\pi}$ and $p/\Lambda$, which is the anomalous magnetic moment: taking $p/\Lambda\to0$ first while keeping loops gives the renormalisable Standard Model with full quantum corrections, and the electron's magnetic moment is $g=2(1+\alpha/2\pi+\cdots)=2.00232\ldots$, which is measured; taking $h\to0$ first gives the tree-level theory with $g=2$ exactly and the anomaly zero.

### 5. What a point means

A case is a region, not a point: saying "non-relativistic" states a coordinate and not a distance, and the distance must be given by the expansion parameter's value, the order at which the series was truncated, and the size of the first neglected term.

Errors from independent coordinates add in quadrature and errors from one coordinate do not: a calculation at $\mathcal{O}(\alpha)$ with the non-relativistic expansion at $\mathcal{O}(v^2/c^2)$ has two independent remainders whose sum in quadrature is the error, while a calculation that keeps $\alpha^2$ but drops $\alpha^3$ has one remainder and no quadrature to do. The error bar is the deliverable: a truncation without a size is a claim, and a claim is not a result.

## Five-Sentence Summary

1. The complete Lagrangian is the origin of a six-coordinate lattice, and the seven corners are reached by discarding named parts of it.
2. The six coordinates — action, velocity, momentum over tower scale, couplings, inverse line number and adiabaticity — each suppress a different class of term and do not move together.
3. No corner adds a parameter, and the $h\to0$ case deletes nothing, because a loop corrects a coefficient rather than adding a term.
4. Two pairs of limits fail to commute: action-then-velocity keeps the Thomas half, and velocity-then-action loses it; tower-scale-then-action gives $g=2.00232\ldots$ while action-then-tower gives $g=2$.
5. A case is a region requiring a stated truncation order and error, with independent remainders adding in quadrature and no remainder needed when a single coordinate is truncated.

## One-Sentence Version

Six coordinates, eight corners and two non-commuting limit pairs turn the complete Lagrangian into a lattice of theories whose every point must carry a stated truncation and a quantified error.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the printed origin expression, the corner-by-corner observables column, the remarks on the $\theta$ line and the equation of state, the specialisation-versus-expansion aside, and the cross-references to the census, de-gauging, Thomas-precession, completeness and limit-discipline articles.

Kept: the claim with the boxed count; the lattice-versus-list argument; the no-corner-adds rule with both exceptions and the nineteen count; the six-row coordinate table; every quoted value including $1/137.036$, $0.118$, $7.3\times10^{-3}$, $5.3\times10^{-5}$, $3.2676\times10^{-21}$ and the $10^{-3}$ ratio, $N=3$, $1/3$, $\gamma=29.3$ and $0.99942$; the $\Lambda$-is-not-a-parameter statement; the independence argument; the seven named corner results; the no-new-parameter rule with case 8's two exceptions; the $h\to0$ leaves-the-display-alone result; both non-commuting pairs with $\tfrac12$, $g=2$, $2.00232\ldots$ and $\alpha/2\pi$; and the region, quadrature and error-bar discipline.
