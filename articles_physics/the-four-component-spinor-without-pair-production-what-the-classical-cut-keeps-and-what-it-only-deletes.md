# __The Four-Component Spinor Without Pair Production: What $\varepsilon_{\mathrm{cls}}\to0$ Keeps and What It Only Deletes__

----> <a href="../articles_physics_simplified/the-four-component-spinor-without-pair-production-what-the-classical-cut-keeps-and-what-it-only-deletes_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the *Fields, Representations and Admissible Terms* slot of the classical corner, and its
question is what becomes of a four-component spinor when the loop coordinate is sent to zero. The naive answer —
that the spinor becomes a two-component object, as it does in the non-relativistic corner — is wrong, and the
article's work is to say exactly which structures of the Dirac field survive $\varepsilon_{\mathrm{cls}}\to0$ and which are removed.

**The claim.** The corner keeps all four components and both signs of the energy, and it deletes only the
*production* of pairs. The negative-energy solutions remain solutions of the same equation; what disappears is the
transition amplitude between the two branches, which is a loop quantity of order $2\pi\alpha_u$. Corner 2 is the
different move: there the small component and the negative-energy states themselves are integrated out. So the
classical corner is not the Dirac theory with the loop switched off; it is the Dirac theory with no pair channel.

**The answer.**

$$
\boxed{\;
\bigl(-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}+i e\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}A_{\imath}-m\bigr)\tilde{Ξ}=0
\ \text{with}\ \tilde{Ξ}\in\mathbb{C}^{4},
\qquad
\sigma_{\mathrm{pair}}\propto(2\pi\alpha_u)^{2}\ \text{deleted},
\qquad
\tilde{Ξ}\ \text{and}\ C\bar{\tilde{Ξ}}^{\mathrm T}\ \text{both kept}
\;}
$$

**What this article is not.** It is not the non-relativistic reduction, which deletes one branch of the spinor and
is the next corner's first article; it is not the quantisation of the Dirac field, which is the promotion slot's;
and it is not a calculation of the pair-production cross section, which the corner cannot have. It is the ledger of
what the four-component object keeps when the loop is removed.

**Standing.** The density is the fixed one, with $D_{\imath}=\partial_{\imath}+ieA_{\imath} Q_f$, and the Dirac field is one
four-component complex spinor per charged species. The charge conjugation matrix $C$ satisfies
$C\bigl(L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)^{\mathsf T}C^{-1}=-L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, and the mass term is the only structure that mixes the two chiral
halves. The pair threshold is $2m_e=3.340\times10^{-23}$, and the field at which the deleted production would become
fast is $B_{\mathrm c}=m_e^{2}/e=5.12\times10^{-44}$, or $E_{\mathrm c}=B_{\mathrm c}=5.12\times10^{-44}$.

## Fields, Representations and Admissible Terms

The representation is fixed before the limit is taken. The spinor is the direct sum of two Weyl spinors,
$\tilde{Ξ}=\tilde{Ξ}_{\mathrm L}\oplus\tilde{Ξ}_{\mathrm R}$, each in the $(1/2,0)$ or $(0,1/2)$ of the Lorentz group, and the
mass term couples them. The Dirac matrices act on the four components; the algebra is $\mathrm{Cl}(1,3)$, and the
only admissible bilinears at dimension four are $\bar{\tilde{Ξ}}\tilde{Ξ}$, $i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)}$ and
$\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_z\vec e_{\mathrm{spt}(\imath)}$ with their antisymmetric partners.

**What the corner keeps.** Every one of these structures. The limit $\varepsilon_{\mathrm{cls}}\to0$ does not change the
representation, does not project onto a value, and does not remove the mass term. The four components are
still four, and the two values are still coupled by $m_f$. The measure of the path integral is what loses
its $1/(2\pi)$, not the field's index structure.

**What the corner deletes.** The pair channel, and only the pair channel. A pair is a transition from a
negative-energy solution to a positive-energy one, and its amplitude is a matrix element of the interaction
Hamiltonian between two states of the quantised field. With no quantisation there are no states to transition
between, and with no loop there is no amplitude. The deletion is therefore of the *rate*, not of the solutions:
the negative-energy mode is still a mode of the same classical equation.

**The two deletions are not the same operation.** Corner 2's $v\to0$ removes the lower two components by the
Foldy–Wouthuysen transformation, and with them the negative-energy branch as a dynamical object. Corner 1's
$\varepsilon_{\mathrm{cls}}\to0$ leaves the branch in place and removes the transition. A reader who conflates the two will think the
classical spinor is two-component, which it is not.

## The Density and the Action from the Force

The action is the Dirac action with the external field fixed,

$$
S_{\mathrm D}=\int\mathrm d^{4}x-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)} - m\bar{\tilde{Ξ}}\tilde{Ξ} ,
$$

and it is real for the Hermitian $\gamma$ convention. Its variation gives the field equation, and its
energy–momentum tensor is the Dirac stress tensor. Nothing in this paragraph changes at $\varepsilon_{\mathrm{cls}}=0$: the action is
a classical functional of a commuting (or anticommuting) spinor, and it is the same functional for every value of
the constant.

**The energy's sign.** The energy density of a plane-wave mode of momentum $\mathbf p$ is $\pm\sqrt{\mathbf p^{2}+m^{2}}$,
and the sign is the sign of the mode. A classical field built from both signs therefore has an
energy that is not bounded below: the negative-energy modes can be excited without limit, because there is no
Pauli principle to fill them and no Fermi sea to make the vacuum stable. That is the corner's real price, and it
is not the pair-production rate. The quantised theory pays it by filling the sea; the classical corner either
accepts an unstable energy or restricts the field to positive-energy modes.

**The restriction and what it costs.** Restricting to positive-energy modes makes the energy positive and the
theory consistent as a one-particle classical field. It also destroys charge conjugation as an involution of the
admissible field space, because $C$ maps the positive-energy subspace onto the negative-energy one. The corner
therefore faces a choice: keep four components and both signs and inherit an unbounded energy, or keep positivity
and lose the antiparticle as a solution. The article states the choice and does not resolve it, because the
resolution is the promotion's.

## The Field Equation

The field equation is the Dirac equation in the fixed external field,

$$
\bigl(-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}+i e\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}A_{\imath}-m\bigr)\tilde{Ξ}=0 ,
$$

and it is first order, so the initial data are four complex functions on a spacelike surface, subject to no
constraint in the massive case. The equation is $C$-invariant: if $\tilde{Ξ}$ solves it in the potential $A$, then
$C\bar{\tilde{Ξ}}^{\mathrm T}$ solves it in $-A$. Charge conjugation is therefore a symmetry of the corner's equation,
which is the precise sense in which the antiparticle survives as a solution while its production does not.

**The chiral decomposition.** Writing $\tilde{Ξ}=\tilde{Ξ}_{\mathrm L}\oplus\tilde{Ξ}_{\mathrm R}$ turns the equation into two
coupled first-order equations, the coupling being $m_f$. In the massless case the two decouple and each chiral
current is conserved; with mass the axial current is not conserved, and its divergence is $2im\left(-i\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right)$.
The corner keeps that identity, because it is an identity of the classical equation and carries no loop.

**The second-order form.** Squaring the equation gives
$\bigl(D^{2}+\tfrac{e}{2}S_{\imath\jmath}F_{\imath\jmath}+m^{2}\bigr)\tilde{Ξ}=0$, the Pauli–Dirac equation. The
$S_{\imath\jmath}F_{\imath\jmath}$ term is the magnetic moment at tree level, $g=2$, and it is present at $\varepsilon_{\mathrm{cls}}=0$. The
corner's moment is exactly two, with no anomaly, because the anomaly is the loop correction the corner deletes.

## The Solutions

The solutions are the plane waves of both signs and the bound states of the Coulomb problem. Both are present at
$\varepsilon_{\mathrm{cls}}=0$ and neither is a pair.

**The plane waves.** For a free field, $u_s(\mathbf p)e^{-ipx}$ and $v_s(\mathbf p)e^{+ipx}$ with
$p_{0}=+\sqrt{\mathbf p^{2}+m^{2}}$. The $u$'s are the positive-energy solutions and the $v$'s the negative-energy
ones; the two sets are exchanged by $C$. The completeness relation sums over both, and the sum is the statement
that the four components are all needed.

**The Coulomb solutions.** In a $1/r$ potential the equation separates and gives the hydrogen spectrum with the
fine structure at order $(2\pi Z\alpha_u)^{2}$. The negative-energy solutions are the states that continue the spectrum
below $-m$; they are square-integrable for $2\pi Z\alpha_u<1$ and become pathological at $2\pi Z\alpha_u>1$, where the
point-Coulomb problem loses its self-adjointness. That pathology is the classical shadow of the pair channel, and
the corner inherits it without being able to cure it.

**The Klein step.** A potential step of height $V_{0}>2m$ over a width of order the Compton wavelength
transmits a wave into the negative-energy branch. The classical equation has a transmitted solution, and the
transmission coefficient is computable without a loop. What the corner cannot compute is the *rate* at which a
physical pair appears, because that rate is the loop amplitude. The distinction is the article's sharpest
statement: the corner has the kinematics of the Klein step and not the dynamics of pair creation.

## The Chain

**The density.** Maxwell plus Dirac, four components, both signs of the energy, and no other field. Every link the
corner needs is a link of this density, and none is added.

**The reduction the corner does not perform.** Corner 2 writes the spinor as two components and eliminates the small
one through the field equation. That elimination is a truncation in $v$, and it removes the negative-energy
solutions as a by-product. The classical corner performs no elimination, which is why the two corners are siblings
and not a chain: one cannot be reached from the other by taking a limit at fixed field content, because the field
content itself differs.

**The link that is missing.** A chain from the density to a measured rate runs density, propagator, vertex,
amplitude, rate. Every link is present at $\varepsilon_{\mathrm{cls}}\to0$ except the last: a rate is a squared amplitude summed over
final states, and a sum over the states of a pair is a closed fermion line. The corner's chain ends at the amplitude,
and its cross sections are the tree cross sections for that reason alone.

**What the chain does close.** Thomson scattering, the Coulomb scattering amplitude and the Liénard–Wiechert field
are each a complete chain from the density through the tree amplitude to an observable. The corner's predictive
content is exactly the set of such chains, and the set is large: it contains every classical electrodynamic
measurement, and it is missing only those whose observable is a pair.

## The Applications

The corner's applications are the ones that do not need the pair channel: the hydrogen fine structure at
$(2\pi Z\alpha_u)^{2}$, the tree-level magnetic moment, the classical current and its radiation, and the spin precession
in an external field. Each is a solution of the same four-component equation, and each is computed from it without
a loop.

**What is lost in each.** The fine structure loses its radiative corrections, which are the Lamb shift's; the
magnetic moment loses its anomaly, $\alpha_u$; the radiation loses its loop-induced corrections, which are
smaller than the classical Liénard–Wiechert field by $2\alpha_u$; and the precession loses the anomalous part of
$g$. In each case the loss is a loop, and in each case the loop is what the corner's remainder prices.

**The one place the loss is qualitative.** At fields of order $B_{\mathrm c}$ or gradients of order
$m_e^{2}/e$, the deleted pair channel ceases to be a correction: the vacuum becomes unstable and the classical
solution is no longer the leading description. The corpus's $B_{\mathrm c}=5.12\times10^{-44}$ is the scale, and
it is the corner's own statement of where its deletion stops being small. No laboratory field is within twelve
orders of magnitude of it.

**The critical field's meaning.** $B_{\mathrm c}=m_e^{2}/(e/(2\pi))=5.12\times10^{-44}$ is the field at
which the cyclotron energy of the lowest Landau level equals the rest energy, and it is the corner's own number: it
is built from $e$, $m_e$ and $1/(2\pi)$, and it marks where the four-component description's negative-energy
solutions can no longer be treated as inert. Below it the corner's deletion of the pair channel is exact; above it
the deletion is still exact as a statement about the corner, but the corner is no longer a description of what a
laboratory field does.

**The Klein step read as a scattering problem.** A potential step of height above $2m_e$ transmits a wave in
the classical solution with a coefficient below one, and the deficit has nowhere to go: in the quantised theory it is
the pair-production amplitude, and in the corner it is a third channel the solution set does not contain. The
corner's reflection coefficient is therefore correct as a solution of the equation and incomplete as physics, and
the difference between the two readings is the deleted link stated as a number.

**Zitterbewegung as a remainder.** The interference of a positive-energy and a negative-energy solution of the same
momentum oscillates at $4\pi m_e$, and the oscillation survives the corner because both solutions do. What
does not survive is any transition between them, so the corner's Zitterbewegung is a property of the four-component
description and not of a process: a classical artefact of keeping four components without a pair channel.

## Neighbouring Objects, Deformations and Branches Not Taken

The two neighbours are the non-relativistic reduction, which is the next corner, and the quantised field, which is
the promotion. A third neighbour is the classical spinor of the non-quantum literature, which restricts to
positive energy and is therefore not this corner's object.

**The branch not taken.** One could keep the four components and impose the Dirac sea by hand, filling the
negative-energy states with a Fermi distribution at zero temperature. That move is available, but it is not a limit
of this density: it is a choice of state in a quantised theory, and it presupposes $1/(2\pi)\neq0$. The corner
therefore does not take it, and the article records it as the nearest consistent completion of the classical
spinor.

## Checks

1. The components. Four complex, unchanged by $\varepsilon_{\mathrm{cls}}\to0$.
2. The branches. Two, $E=\pm\sqrt{\mathbf p^{2}+m^{2}}$, both retained as solutions.
3. The pair threshold. $2m_e=3.340\times10^{-23}$.
4. The deleted object. The transition amplitude between branches, of order $2\pi\alpha_u$, not the states.
5. The $C$-invariance. $C\bar{\tilde{Ξ}}^{\mathrm T}$ solves the equation in $-A$; the antiparticle survives as a solution.
6. The squared equation. $D^{2}+\tfrac{e}{2}S_{\imath\jmath}F_{\imath\jmath}+m^{2}=0$, with $g=2$ at tree level.
7. The axial divergence. $2im\left(-i\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right)$, a classical identity, no loop.
8. The critical field. $B_{\mathrm c}=m_e^{2}/e=5.12\times10^{-44}$, $E_{\mathrm c}=B_{\mathrm c}=5.12\times10^{-44}$.
9. The Klein step. Height $V_{0}>3.340\times10^{-23}$ over a Compton wavelength $5.988\times10^{22}$.
10. The Coulomb breakdown. $2\pi Z\alpha_u>1$ loses self-adjointness; the classical shadow of the pair channel.
11. The energy's sign. Unbounded below for a field with both branches; the corner's price.
12. The restriction. Positive energy only costs $C$ as an involution.
13. The anomalous moment. Absent: the corner's $g$ is exactly two.
14. The corner-2 contrast. Two components and no negative-energy states there; four components and no production here.

## Summary

The classical corner keeps the whole Dirac structure and deletes one amplitude. The four components, both energy
signs, the mass term, $C$ as a symmetry of the equation and the tree moment $g=2$ all survive; the pair channel
and the anomaly do not.

| structure | at $\varepsilon_{\mathrm{cls}}\to0$ |
|---|---|
| four components | kept |
| negative-energy solutions | kept |
| charge conjugation | kept as a solution map |
| pair production | deleted, order $2\pi\alpha_u$ |
| anomalous moment | deleted, order $2\alpha_u$ |
| Dirac sea | not available (requires quantisation) |

The price is an energy unbounded below unless the field is restricted to positive energy, and the restriction costs
the antiparticle as a solution. The corner is therefore internally split between a consistent one-particle theory
and a $C$-symmetric one, and the promotion is what resolves the split.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde{Ξ}$ | the four-component Dirac spinor |
| $\tilde{Ξ}_{\mathrm L},\tilde{Ξ}_{\mathrm R}$ | the two values |
| $C$ | the charge-conjugation matrix |
| $D_{\imath}$ | $\partial_{\imath}+ieA_{\imath} Q_f$ |
| $B_{\mathrm c}$ | $m_e^{2}/e=5.12\times10^{-44}$ |
| $E_{\mathrm c}$ | $B_{\mathrm c}=5.12\times10^{-44}$ |
| $u_s,v_s$ | positive- and negative-energy plane-wave spinors |
| $S_{\imath\jmath}F_{\imath\jmath}$ | the tree-level moment term |

## Further Reading

- [The Dirac Equation in the Non-Quantum Limit](the-dirac-equation-in-the-non-quantum-limit.html). The equation with $h$ removed from the gradient.
- [The Dirac Pair and the Mass Term](the-dirac-pair-and-the-mass-term.html). The two branches and what couples them.
- [The Fields and Admissible Terms of Electrodynamics](the-fields-and-admissible-terms-of-electrodynamics.html). The census this slot's field belongs to.
- [The Lagrangian and the Pauli Equation](the-lagrangian-and-the-pauli-equation.html). The reduction that deletes the small component, which is corner 2's move.
- [The Four Coefficients at the Electron Mass](four-coefficients-at-the-electron-mass-c-f-c-d-c-s-and-the-contact-term.html). Where the deleted branch goes when the reduction is taken.
