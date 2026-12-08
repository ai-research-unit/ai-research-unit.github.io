# __The Approximation Lattice: Six Coordinates, Eight Corners, and Why the Limits Do Not Commute__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-approximation-lattice-six-coordinates-eight-corners-and-why-the-limits-do-not-commute_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** [The Complete Lagrangian Density of the Standard Model](../../../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html) writes the complete Lagrangian as five spin blocks and, in the mass eigenbasis, as eight lines. That expression is one point in a space of theories, and every calculable statement in physics is a different point, reached from it by shrinking one or more of six independent expansion parameters. A limit is legitimate when three things are said before the result: which coordinates were moved, how far, and what error the movement incurred.

**The answer.**

$$
\boxed{\;6\ \text{coordinates},\qquad 8\ \text{named corners},\qquad \text{at least }2\ \text{pairs of limits that do not commute}\;}
$$

Why a lattice and not a list. Approximations are usually presented as a list — non-relativistic quantum mechanics, the classical limit, the Fermi theory — with no relation between the entries and no statement of where one stops being usable. A list cannot answer the only question that matters when a calculation is quoted: is this number's error dominated by the approximation I just made, or by one I made three steps earlier? A lattice answers it, because a point in it carries its distance from the origin.

**What the origin is.** The complete Lagrangian, and nothing else. No corner of this section adds a term, with the two exceptions named below: the $\theta$ line unitary gauge had hidden, and the equation of state no row of the census contains. Every other move is a *discarding* — a loop, a component, a derivative, a non-perturbative sector — and discarding is the only operation that keeps the parameter count at nineteen. That is the structural claim of the section, and it is what makes the seven corners below a study of one theory rather than seven theories.

## The Origin, Written Out

Every corner below writes the same expression with a named part deleted, so the mass-eigenbasis expression is printed here once. It is [the census](../../../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html)'s display, eight lines and forty-nine rows, and the row numbers are that article's. The five-block compact writing is the same density and the same corners.

$$
\begin{aligned}
\mathcal L^{(4)}={}&
-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}G_{a,\mu\nu}G_{a,\mu\nu}-\tfrac14\sum_{a}\sum_{\mu}\varepsilon_{\mu}\sum_{\nu}\varepsilon_{\nu}W_{a,\mu\nu}W_{a,\mu\nu}-\tfrac14\sum_{\mu\nu}\varepsilon_{\mu}\varepsilon_{\nu}B_{\mu\nu} B_{\mu\nu}\\
&+\tfrac12\,\partial_\mu h\,\partial_\mu h-\tfrac12m_h^2h^2-\frac{m_h^2}{2v}h^3-\frac{m_h^2}{8v^2}h^4\\
&+M_W^2W_{+,\mu} W^{-\mu}+\tfrac12M_Z^2Z_\mu Z_\mu\\
&+\frac{2M_W^2}{v}h\,W_{+,\mu} W^{-\mu}+\frac{M_Z^2}{v}h\,\sum_{\mu}\varepsilon_{\mu}Z_{\mu}Z_{\mu}+\frac{M_W^2}{v^2}h^2W_{+,\mu} W^{-\mu}+\frac{M_Z^2}{2v^2}h^2\sum_{\mu}\varepsilon_{\mu}Z_{\mu}Z_{\mu}\\
&+\sum_f\bar{\tilde\Xi}_f\,i\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\partial_{\mu}\tilde\Xi_f-\sum_fm_f\bar{\tilde\Xi}_f\tilde\Xi_f-\sum_f\frac{m_f}{v}h\,\bar{\tilde\Xi}_f\tilde\Xi_f\\
&-g_s\,\bar q\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}\sum_{a}G_{a,\mu}T_aq-e\,\bar{\tilde\Xi}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}A_{\mu}Q\tilde\Xi\\
&-\frac{g}{\sqrt2}\bar u_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}V_{\mathrm{CKM}}d_L-\frac{g}{\sqrt2}\bar\nu_L\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}W_{+,\mu}e_L+\mathrm{h.c.}\\
&-\frac{g}{\cos\theta_W}\bar{\tilde\Xi}\sum_{\mu}\varepsilon_{\mu}\gamma_{\mu}Z_{\mu}\Bigl(T_3\frac{1-\gamma_5}{2}-Q\sin^2\theta_W\Bigr)\tilde\Xi .
\end{aligned}
$$

What a corner does to it is subtraction. Each is written $\mathcal L_{\mathrm{corner}}=\mathcal L^{(4)}-\mathcal L_{\text{discarded}}$, with $\mathcal L_{\text{discarded}}$ a named set of terms, and each of the eight articles prints its own $\mathcal L_{\mathrm{corner}}$. Two rows need a sentence that their own articles supply: the large-coupling corner makes the $\theta$ line visible where unitary gauge had hidden it, and the mean-field corner must supply an equation of state that no row of the display contains.

One case leaves the display untouched, and that is a result. For $h\to0$ nothing is deleted from the expression, because a loop is a correction to a coefficient and not a term of $\mathcal L$: the corner is $\mathcal L^{(4)}$ evaluated at tree level. The distinction between deleting a term and dropping a correction is the one [de-gauging](../../../articles_physics/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) turns into the difference between an expansion and a specialisation.

## The Six Coordinates

Each is an independent small (or large) quantity, and each suppresses a different class of term.

| # | Coordinate | Small when | What vanishes with it | Sectors touched |
|---|---|---|---|---|
| 1 | $\frac{1}{2\pi}$, or the loop order | tree level | loops, running, anomalies, vacuum polarisation, every width that is a loop effect | all |
| 2 | $v/c$, or $p^2/m^2$ | non-relativistic | antiparticles, pair production, and every relativistic correction including spin–orbit | $\tfrac12$, $0$, $1$ |
| 3 | $p/\Lambda$ | low energy | operators of dimension five and above, hence every contact term and every non-renormalisable coupling | all |
| 4 | $\alpha$, $\alpha_s$, $y$ | perturbative | solitons, instantons, monopoles, confinement, the whole non-perturbative sector | all |
| 5 | $1/N$ and the gradient | mean field | the quantum potential, fluctuations, the discrete spectrum | fluids, large-$N$ |
| 6 | $\frac{1}{2\pi\partial S}$, or $\partial S$ large | adiabatic, eikonal | interference, the fringe contrast between separated amplitudes | $\tfrac12$ (WKB $\to$ BMT) |

The numbers, so that the coordinates are not abstractions. $\alpha=1/137.036$; $\alpha_s(m_Z)=0.118$ and rising below it; $v/c=Z\alpha=7.3\times10^{-3}$ for the electron in hydrogen, so $(v/c)^2=5.3\times10^{-5}$; $p/\Lambda$ equal to $1$ at the scale of the completions the corpus does not have a name for, and $10^{-3}$ at the electroweak scale in a process at $3.2676\times10^{-21}$; $N=3$ for colour, which is why the large-$N$ coordinate is the weakest of the six here.

The coordinate that is not a parameter of the list. $\Lambda$ appears in no row of the forty-nine and in none of the nineteen. It is the scale at which the eight-line Lagrangian stops being the whole story, and the theory is silent about its value. Sending $p/\Lambda\to0$ therefore states something about the *process* and nothing about the theory — which is why [The Completeness of the List](../../../articles_physics/the-completeness-of-the-list-why-no-other-dimension-four-piece-exists.html) can exclude the dimension-six operators by dimension alone while [The Loop-Induced Pieces](../../../articles_physics/the-loop-induced-pieces-the-tree-level-census-omits.html) still has to generate three of them.

A move of another kind exists and is not a coordinate of this lattice. Every one of the six is an *expansion*: a ratio is taken small, a series is truncated, and the error is a power of the ratio. There is a second kind of move, a *specialisation*, in which a parameter is set to a value rather than a series stopped — and it differs from the six in the one respect that defines this lattice, because it changes the parameter count. The instance is de-gauging, the couplings taken to zero along the ray that holds the masses, which carries the general display to *Biquaternion Universe Particle Standard Model Force-Free* and takes nineteen parameters to ten. It is stated in [De-Gauging: Nineteen Parameters to Ten](../../../articles_physics/the-de-gauging-nineteen-parameters-to-ten-and-the-free-layer-as-a-particular-case.html) and it is not a ninth corner: what it adds is the other axis, along which the display is specialised rather than expanded. The six, the eight corners and the two non-commutations below are unaffected, and the free layer is where the two axes meet. The display itself is $\mathcal L^{(4)}$, the leading term of the SMEFT Lagrangian — this section's own subject — so a specialisation of it is a particular case of SMEFT at that order, which [A Particular Case of the SMEFT Lagrangian](../../../articles_physics/a-particular-case-of-the-smeft-lagrangian-dimension-four-the-coupling-blind-tower-and-why-the-truncation-comes-first.html) states and shows to be the only reading that works: the tower above dimension four is blind to the couplings, so the derivative cut has to be taken before the de-gauging and not after it.

## Why Six and Not One

A single "small parameter" is a category error, and the numbers show it. Four of the six are of order $10^{-3}$ to $10^{-1}$, one is $1/3$ at best, and one can be anything: a muon in a storage ring has $\gamma=29.3$, so $v/c=0.99942$ and the relativistic coordinate is not small at all while the quantum one is as small as ever. A calculation that quotes one error and means "the expansion parameter" has silently assumed that the six move together.

**They do not.** $\alpha_s$ grows as the other coordinates shrink; $v/c$ grows with energy while $p/\Lambda$ grows with it too, so an experiment that improves one makes the other worse; $1/N$ is stuck at $1/3$ and is not improvable by any experiment, which is the honest reason the mean-field corner is the least predictive of the seven.

What the six have in common is only the origin. Each coordinate is a ratio of a quantity the process supplies to a quantity the theory supplies — an energy to a mass, a coupling to $4\pi$, a wavelength to a curvature scale. That is why the lattice is finite-dimensional and why its corners can be enumerated.

## The Lattice Is Not a Line

Two pairs of limits do not commute, and each non-commutation is a piece of physics rather than a technicality.

### First pair: $\frac{1}{2\pi}$ and $v/c$, which is the Thomas precession

**The two orders.** Take $h\to0$ first and then $v/c\to0$: the spin is still a relativistic object, its precession is the BMT equation, and expanding that equation in $v/c$ leaves a spin–orbit term whose coefficient is $\tfrac12$ of the value a naive substitution would give. Take $v/c\to0$ first and then $h\to0$: the spin is a Galilean vector, it does not precess, and the $\tfrac12$ has nowhere to come from, because there is no comoving frame to rotate.

So the commutator of the two limits is the Thomas term itself. The naive coefficient is the one a scalar's angular momentum would have; the measured coefficient is half of it; and the difference is the Wigner rotation of the frame that carries the spin. A reader who takes the non-relativistic limit first and then wonders where the factor went has taken the limits in the wrong order, and no amount of care in the later step recovers it.

This is the section's one exact demonstration. It is exact in the sense that the two orders differ by a definite, computable term, not by a remainder of unknown size, and it is why [Thomas Precession as a Biquaternion Rotor Effect](../Standard Model Approximations/thomas-precession-as-a-biquaternion-rotor-effect.html) is cited from both corners rather than from one.

### Second pair: $\frac{1}{2\pi}$ and $p/\Lambda$, which is the anomalous magnetic moment

**The two orders.** Take $p/\Lambda\to0$ first, keeping loops: the theory is the renormalisable Standard Model with its full quantum corrections, and the electron's magnetic moment is $g=2(1+\alpha/2\pi+\cdots)=2.00232\ldots$, which is measured. Take $h\to0$ first: the tree-level theory, and $g=2$ exactly, with the anomaly zero.

So the commutator is $a=(g-2)/2$ in its entirety. The anomaly is a loop effect that exists in exactly one order of the two limits, and this is why it is quoted as an $\mathcal{O}(\alpha)$ quantity and never as a correction to a tree-level value: at tree level there is nothing to correct. The same structure produces the whole of the running of $\alpha$ and the whole of the $\mathrm{U}(1)$ anomaly, which is why coordinate 1 and coordinate 3 must be moved in the stated order whenever a coefficient is matched between them.

The lesson in one line. A limit is a path, not a projection, and the path is part of the result.

## The Eight Corners

Case 1 is the origin and the other seven are the corners.

| Case | Coordinates moved | Resulting theory | Observable that tests it |
|---|---|---|---|
| 1 | none | the complete Lagrangian | everything |
| 2 | $h\to0$ | Klein–Gordon, Proca, Dirac, Madelung–Hamilton–Jacobi | Proca and KG polarisation; $g=2$ |
| 3 | $h\to0$, then $v/c\to0$ | Pauli, then Schrödinger, with the Thomas factor | fine structure, partial |
| 4 | $v/c\to0$ alone | NRQED | Lamb shift, hyperfine, $a_e$ |
| 5 | $h\to0$, $\partial S$ large | Hamilton–Jacobi with BMT and Thomas | spin precession in storage rings |
| 6 | $p/\Lambda\to0$ | Fermi theory, then the renormalisable Standard Model | muon lifetime, $\beta$ decay |
| 7 | $1/N\to0$, gradients | the relativistic spin fluid | the fluid equations |
| 8 | $\alpha_s$ large | solitons, instantons | none measured |

Cases 2 to 8 introduce no new parameter. Each is the complete Lagrangian with something discarded, and each of the seven articles that follow shows the discarded piece explicitly. Case 8 is the exception in both directions: it discards the expansion rather than a term, and it is the only corner whose error bar this section cannot supply.

## What a Point Means

A case is a region, not a point. Saying "non-relativistic" states a coordinate and not a distance. The distance must be given, and the three quantities that give it are the expansion parameter's value, the order at which the series was truncated, and the size of the first neglected term.

Errors from independent coordinates add in quadrature; errors from one coordinate do not. A calculation at $\mathcal{O}(\alpha)$ with the non-relativistic expansion at $\mathcal{O}(v^2/c^2)$ has two independent remainders and their sum in quadrature is the error; a calculation that keeps $\alpha^2$ but drops $\alpha^3$ has one remainder and no quadrature to do. The rule matters because the coordinates differ in size by orders of magnitude, and a budget that adds them linearly will be dominated by whichever is largest, correctly or not.

The error bar is the deliverable. [The Discipline of a Limit](the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html) states the four requirements a corner must satisfy, and the first of them is this one: a truncation without a size is a claim, and a claim is not a result.

## Checks

1. The count of coordinates. Six, and each suppresses a different class of term.
2. The count of corners. Eight, one of them the origin.
3. The first non-commutation. $\frac{1}{2\pi}$ before $v/c$ keeps the Thomas factor; the reverse order loses it, and the difference is the term.
4. The second non-commutation. $p/\Lambda$ before $\frac{1}{2\pi}$ gives $a=\alpha/2\pi$; the reverse gives $a=0$, and the difference is the anomaly.
5. The parameter count. No corner adds a number; case 8 adds none either, it only removes the expansion.
6. The values. $\alpha=1/137.036$; $(Z\alpha)^2=5.3\times10^{-5}$; $\alpha_s(m_Z)=0.118$; $N=3$.
7. The coordinate outside the list. $\Lambda$ is a scale of a completion and not a parameter of the forty-nine.
8. The independence. A muon at $\gamma=29.3$ has $v/c=0.99942$ while $\frac{1}{2\pi}$ is as small as ever, so the six do not move together.
9. The direction of every move. Each corner discards; none adds.
10. The deliverable. Every corner states its truncation and its error, and a corner that cannot is named as such.

## Summary

The complete Lagrangian is the origin of a six-dimensional lattice of approximation parameters: loop order, velocity, momentum over the cutoff, coupling, $1/N$ with gradients, and the adiabatic ratio. Eight named corners sit in it, and seven of them are reached from the origin by discarding something, which is why the parameter count does not move.

At least two pairs of limits do not commute, and each non-commutation is a measured quantity: the Thomas precession is the difference between taking the classical limit before and after the non-relativistic one, and the anomalous magnetic moment is the difference between taking the derivative cut before and after the loop cut. A limit is therefore a path, and a path must be stated.

The rest of this section is one article per corner, each with the four requirements of the discipline: the truncation with its error, the explicit arrow from the eight-line Lagrangian, the known result it must reproduce, and the statement of what it fails to reproduce.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| coordinate | one of the six expansion parameters |
| corner or case | a point of the lattice, specified by which coordinates moved |
| origin | case 1, the complete Lagrangian with nothing discarded |
| commutator of two limits | the difference between the two orders, which is a physical quantity |
| truncation | the order at which a series was stopped, with the size of the first neglected term |

## Further Reading

- [The Discipline of a Limit](the-discipline-of-a-limit-truncation-error-bar-arrow-and-check.html). The four requirements, applied to every corner.
- [The Complete Lagrangian Density of the Standard Model](../../../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The origin: the eight-line Lagrangian.
- [The Eight Corners in One Table](the-eight-corners-in-one-table.html). The whole lattice on one page, with errors.
- [Thomas Precession as a Biquaternion Rotor Effect](../Standard Model Approximations/thomas-precession-as-a-biquaternion-rotor-effect.html). The first non-commutation, computed.
- [The Non-Relativistic Limit of Relativistic Mechanics](../../../articles_physics/the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.html). The second coordinate, in the corpus's variables.
