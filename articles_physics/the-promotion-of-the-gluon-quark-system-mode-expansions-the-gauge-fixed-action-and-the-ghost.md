# __The Promotion of the Gluon–Quark System: Mode Expansions, the Gauge-Fixed Action, and the Ghost__

----> <a href="../articles_physics_simplified/the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The promotion is one substitution — the bracket becomes a commutator or an anticommutator, with the
sign read from the bracket — applied to the field content of the previous two articles. Applied to the gluon–quark
system it has one structural complication that the abelian case does not have: the quadratic kernel of the connection
is not invertible on the gauge orbit, so a representative must be chosen, and choosing one costs a determinant that is
written as a ghost field. This article performs the substitution, builds the gauge-fixed action, and states what the
promotion adds and what it does not.

**The one-line statement.** One substitution, two roads to the same Fock space, one unphysical parameter, one
unphysical field, and no new physics.

**What the promotion is not.** It is not a new Lagrangian. The gauge-fixed action of this article differs from the
density of the previous one by two terms that are not physical: the fixing term, which depends on $\zeta$, and the
ghost term, which is a Jacobian. A reader who treats either as a physical addition has mistaken a computational device
for a field.

## The Bracket and the Substitution

**The classical bracket.** The Peierls bracket of the gluon and quark fields, read from the retarded-minus-advanced
Green function of the gauge-fixed quadratic operator. It is a bracket on the space of solutions, and on the constrained
system it is not the naive Poisson bracket: Gauss's law is a first-class constraint, and the Dirac bracket is what
remains once it is imposed. The constraint's own content is in
[The Hamiltonian and the Constraints of Electrodynamics](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html),
and the non-abelian version differs only in that the constraint algebra closes with structure constants rather than
with zero.

**The substitution.** $\{F,G\}\mapsto\frac1i[\hat F,\hat G]$ for the gluon, and
$\{F,G\}\mapsto\frac1i[\hat F,\hat G]_{+}$ for the quark, with the sign fixed by the bracket's and the
anticommutator carrying a subscript so that it is not confused with the Poisson bracket it replaces. The postulate adds no
parameter, no field, no symmetry and no dynamics; it changes what a field *is*, from a function to an operator, and
nothing else. It cannot be derived from the classical theory, and the corpus states it as a postulate rather than as a
theorem.

**Why two roads are available.** The substitution can be implemented canonically, by writing mode expansions and
imposing equal-time brackets, or functionally, by writing a path integral over the fields weighted by $e^{iS}$ and
computing its moments. The two agree term by term; the functional road is the one that makes the ghost's origin
visible, and the canonical road is the one that makes the Fock space visible.

## The Canonical Road

**The gluon's modes.** A massless vector in four dimensions has four components and two physical polarisations. The
mode expansion is written with two transverse polarisation vectors $\varepsilon^{(\lambda)}_\imath$, $\lambda=1,2$,
and the two creation operators per momentum satisfy
$[a_\lambda(k),a^\dagger_{\lambda'}(k')]=\delta_{\lambda\lambda'}\delta(k-k')$. The colour index rides along: each
mode carries an adjoint index, so a gluon state is labelled by $(k,\lambda,a)$.

**The quark's modes.** The Dirac field expands in $b$ and $d$ operators with anticommutation relations, one set per
flavour and per colour. The anticommutator is the substitution's sign, and it is what produces the exclusion
principle: the two-particle state is antisymmetric, so no two quarks occupy the same mode.

**The Fock space.** The vacuum is annihilated by every $a$ and $b$; states are built by application; and the space is
the tensor product of the gluon's bosonic Fock space with the quark's fermionic one, with the colour index carried as
an internal label. It is this space that the thermodynamic section traces over.

**The one honest tension.** Perturbation theory has coloured asymptotic states — a single gluon, a single quark — and
confinement says that no such state is asymptotic. The resolution is not that the perturbative states are wrong, but
that they are not asymptotic: the Fock space is the space of the *ultraviolet* description, and the physical spectrum
is its colour-singlet sector. This is the same statement the informational article of the category makes about the
observable algebra, and it is worth having in view here, at the point where the coloured states are created.

## The Functional Road

**The obstruction, stated as an integral.** The Gaussian integral over the connection requires the inverse of the
quadratic operator. That operator has a zero mode along every gauge orbit: two connections related by a gauge
transformation have the same curvature, so the integrand is constant along the orbit and the integral diverges. The
divergence is not a physical infinity; it is an over-counting.

**Faddeev–Popov, in three steps.** Insert $1=\Delta[A]\int\mathcal D\alpha\,\delta\big(f(A^\alpha)\big)$ into the
integral, where $f$ is the representative condition — $\sum_\imath\partial_\imath G_{a,\imath}=0$ for the Lorenz
family — and $A^\alpha$ is the gauge transform of $A$. Change variables to $A^\alpha$, factor out the volume of the
gauge group, and what remains is an integral over the slice with weight $\Delta[A]$. Then multiply by a Gaussian in
$f$ with width $\zeta$, which is the fixing term, and write $\Delta$ as a fermionic integral, which is the ghost.

**The determinant and the ghost.** $\Delta[A]=\det(\delta f/\delta\alpha)$ depends on $A$, so it cannot be pulled out
of the integral. Writing a determinant as a Grassmann integral introduces a scalar field in the adjoint, $c_a$, with
the wrong statistics — commuting boundary conditions, anticommuting operators. That field is the ghost. It is not a
physical particle: it never appears as an external state, and the quartet mechanism of BRST removes it from the
cohomology.

**Why the ghost couples through $f_{abc}$ and the electromagnetic one does not exist.** In the abelian theory the
representative condition's variation with respect to the gauge parameter is field-independent, so the determinant is a
constant and there is no ghost. Here the variation produces $D_\imath c$, which contains the connection, so the
determinant depends on $A$ and the ghost couples to the gluon through the structure constants. The ghost's existence is
a direct measure of the group's non-abelianity.

## The Gauge-Fixed Action

**The terms.**

$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\zeta}\sum_{a,\imath}\Big(\frac{\partial G_{a,\imath}}{\partial R_\imath}\Big)^2,
\qquad
\mathcal L_{\mathrm{gh}}=\sum_{a}\bar c_a\Big(-\frac{\partial^2}{\partial R_\imath\partial R_\imath}\Big)c_a
+g_s\sum_{a,b,c}f_{abc}\Big(\frac{\partial\bar c_a}{\partial R_\imath}\Big)G_{b,\imath}c_c .
$$

**What each term is.** The first is the representative condition squared, weighted by $\zeta$; $\zeta=1$ is Feynman,
$\zeta=0$ is Landau. The second is the ghost kinetic term; the third is the ghost–gluon vertex, which exists for the
same reason the three-gluon vertex does.

**The parameter is unphysical.** No observable depends on $\zeta$. The statement is the Ward–Slavnov–Taylor identity of
the gauge-identity article, and it is the reason $\zeta$ is not counted among the eight parameters.

**BRST, and why the action is closed.** With $sG_{a,\imath}=D_\imath c_a$, $sc_a=-\tfrac12g_sf_{abc}c_bc_c$,
$s\bar c_a=B_a$ and $sB_a=0$, where $B_a$ is the auxiliary field the Gaussian of the fixing term eliminates and whose
equation of motion is $B_a=-\tfrac1\zeta\sum_\imath\partial_\imath G_{a,\imath}$, the operator $s$ is nilpotent,
$s^2=0$ — off shell while $B_a$ is kept, and on the antighost's equation of motion once it is eliminated — and the
gauge-fixed action is $s$-exact up to the curvature term: $\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}=s(\cdots)$.
A physical state is a class of the cohomology of $s$ at ghost number zero, and that definition is what replaces the
Gupta–Bleuler condition of the abelian theory. Concretely: the longitudinal and timelike gluons and the ghosts form
quartets and cancel out of every physical amplitude.

## The Gribov Ambiguity

**The statement.** The representative condition $\sum_\imath\partial_\imath G_{a,\imath}=0$ does not have a unique
solution on an orbit. For large fields there are several, related by transformations that are not infinitesimal. The
Faddeev–Popov procedure assumed uniqueness, so its derivation is valid only inside a region where the condition cuts
each orbit once — the Gribov region — and the boundary of that region is the Gribov horizon.

**Why this matters and why it does not stop the calculation.** In perturbation theory the fields are small and the
region is not reached, so every number computed from the gauge-fixed action is unaffected. The ambiguity becomes
physical at the confinement scale, where the fields are large, and it is one of the reasons the perturbative
description cannot be continued to low momentum. The lattice formulation avoids the whole question by not fixing a
representative at all: it integrates over the compact link variables, and the over-counting is finite and divided out.

## What the Promotion Adds

**Nothing physical.** No parameter, no field of the theory, no symmetry, no dynamics. The gauge-fixed action differs
from the density by terms that are either $\zeta$-dependent or ghost-valued, and neither is an observable.

**Three things that are real.** A Fock space, which is what a cross section is computed in; a ghost, which is what
makes the loop calculations of the one-loop article correct; and a horizon, which is a genuine statement about where
the perturbative description ends.

## Summary

The promotion is one substitution, implemented by mode expansions or by a path integral. Its non-abelian complication
is that the quadratic kernel is not invertible along an orbit; the representative condition lifts the flat direction,
the determinant of the condition is written as an adjoint scalar with the wrong statistics, and the resulting action
is BRST-closed. The ghost exists because the group is non-abelian, it couples through $f_{abc}$, and it is removed
from the physical spectrum by the quartet mechanism. Gribov's ambiguity limits the derivation but not the perturbation
series.

## Further Reading

- [The Density and the Action of QCD: The Gauge-Invariant Terms and the Theta Term](the-density-and-the-action-of-qcd-the-gauge-invariant-terms-and-the-theta-term.html) — the classical density this promotion acts on, and the boundary stated from the other side.
- [The Yang–Mills Path Integral and the Faddeev–Popov Procedure in Biquaternionic Form](the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form.html) — the functional road in full.
- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html) — the nilpotent operator and its cohomology.
- [The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) — the substitution without the gauge complication.
- [The Gluon: An Octet Outside the Biquaternion Algebra](the-gluon-an-octet-outside-the-biquaternion-algebra.html) — why the ghost is transcribed with the octet.
