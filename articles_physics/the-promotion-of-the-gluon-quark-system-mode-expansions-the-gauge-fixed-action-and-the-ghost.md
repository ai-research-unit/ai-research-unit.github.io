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
mode expansion is written with two transverse polarisation vectors $\varepsilon^{(\lambda)}_{\imath}$, $\lambda=1,2$,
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
integral, where $f$ is the representative condition — $\sum_{\imath}\partial_{\imath} G_{a,\imath}=0$ for the Lorenz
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
constant and there is no ghost. Here the variation produces $D_{\imath} c$, which contains the connection, so the
determinant depends on $A$ and the ghost couples to the gluon through the structure constants. The ghost's existence is
a direct measure of the group's non-abelianity.

## The Gauge-Fixed Action

**The terms.**

$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\zeta}\sum_{a,\imath}\Big(\frac{\partial G_{a,\imath}}{\partial R_{\imath}}\Big)^2,
\qquad
\mathcal L_{\mathrm{gh}}=\sum_{a}\bar c_a\Big(-\frac{\partial^2}{\partial R_{\imath}\partial R_{\imath}}\Big)c_a
+g_s\sum_{a,b,c}f_{abc}\Big(\frac{\partial\bar c_a}{\partial R_{\imath}}\Big)G_{b,\imath}c_c .
$$

**What each term is.** The first is the representative condition squared, weighted by $\zeta$; $\zeta=1$ is Feynman,
$\zeta=0$ is Landau. The second is the ghost kinetic term; the third is the ghost–gluon vertex, which exists for the
same reason the three-gluon vertex does.

**The parameter is unphysical.** No observable depends on $\zeta$. The statement is the Ward–Slavnov–Taylor identity of
the gauge-identity article, and it is the reason $\zeta$ is not counted among the eight parameters.

**BRST, and why the action is closed.** With $sG_{a,\imath}=D_{\imath} c_a$, $sc_a=-\tfrac12g_sf_{abc}c_bc_c$,
$s\bar c_a=B_a$ and $sB_a=0$, where $B_a$ is the auxiliary field the Gaussian of the fixing term eliminates and whose
equation of motion is $B_a=-\tfrac1\zeta\sum_{\imath}\partial_{\imath} G_{a,\imath}$, the operator $s$ is nilpotent,
$s^2=0$ — off shell while $B_a$ is kept, and on the antighost's equation of motion once it is eliminated — and the
gauge-fixed action is $s$-exact up to the curvature term: $\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}=s(\cdots)$.
A physical state is a class of the cohomology of $s$ at ghost number zero, and that definition is what replaces the
Gupta–Bleuler condition of the abelian theory. Concretely: the longitudinal and timelike gluons and the ghosts form
quartets and cancel out of every physical amplitude.

## The Gribov Ambiguity

**The statement.** The representative condition $\sum_{\imath}\partial_{\imath} G_{a,\imath}=0$ does not have a unique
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

## The Mode Expansion, Written Out

**The gluon's modes.** In a box of volume $V$ and at fixed time,

$$
G_{a,\imath}(x)=\int\!\frac{\mathrm d^3k}{(2\pi)^3}\frac{1}{\sqrt{2\omega_k}}\sum_{\lambda=\pm}
\Bigl[\epsilon^{(\lambda)}_{\imath}(\vec k)\,a_{a,\lambda}(\vec k)\,e^{-ikx}
+\epsilon^{(\lambda)*}_{\imath}(\vec k)\,a^\dagger_{a,\lambda}(\vec k)\,e^{ikx}\Bigr],
$$

with $\omega_k=|\vec k|$, two transverse polarisation vectors per colour, and the commutator
$[a_{a,\lambda}(\vec k),a^\dagger_{b,\lambda'}(\vec k')]=(2\pi)^3\delta_{ab}\delta_{\lambda\lambda'}
\delta^{(3)}(\vec k-\vec k')$.

**What the expansion shows.** Two things at once: the eight colour states are a label on the ladder operators and not a
spacetime structure, and the two polarisations are the transverse directions of the momentum. The colour index does
nothing to the mode functions, which is the canonical-road version of the dictionary's boundary.

**The quark's modes.** $q_f(x)=\int\!\frac{\mathrm d^3p}{(2\pi)^3}\frac{1}{\sqrt{2E_p}}\sum_s
\bigl[b_{f,i,s}(\vec p)u_{i,s}(p)e^{-ipx}+d^\dagger_{f,i,s}(\vec p)v_{i,s}(p)e^{ipx}\bigr]$ with the triplet index
$i$ carried by the operators and the spinors carrying the spin. The anticommutators are the standard ones, and the
colour index is inert.

**The ghost's modes.** A scalar field in the adjoint with the wrong statistics:
$\{c_a(\vec k),c^\dagger_b(\vec k')\}=(2\pi)^3\delta_{ab}\delta^{(3)}(\vec k-\vec k')$. Its modes are the ones the
determinant's expansion produces, and the wrong statistics is what makes the loop's sign come out right.

**The Fock space.** The vacuum is annihilated by every $a$, $b$ and $c$; states are built by applying creation
operators; and the physical states are the classes of the BRST cohomology at ghost number zero. The last clause is
what removes the longitudinal gluons and the ghosts from the spectrum, and it is the precise statement of what the
canonical road's "two physical polarisations" means.

**Why the expansion is legitimate at all.** Because the equal-time commutators are those of a free field, and the
interaction is in the Hamiltonian. The promotion's content is that the bracket's substitution produces exactly these
commutators when the action is the gauge-fixed one, and the check is that the canonical momentum of $G_{a,\imath}$
reproduces the electric field.

## The Ghost: What It Is Not, and What It Is

**It is not a particle.** No asymptotic state carries a ghost; the cohomology removes it. The ghost is a
bookkeeping device with a propagator and a vertex, and its loops cancel the unphysical gluon loops.

**It is not a negative-norm state in the physical subspace.** The ghost's norm is indefinite, but the physical
subspace is defined by a cohomological condition and not by a norm, so the indefiniteness never reaches an observable.

**It is the Jacobian.** The determinant $\det(\delta f/\delta\alpha)$ is rewritten as a Grassmann integral, and the
ghost field is the Grassmann variable of that integral. Every property of the ghost — its statistics, its coupling, its
propagator — follows from the rewriting and not from a choice.

**It is nilpotent's partner.** With $sc_a=-\tfrac12g_sf_{abc}c_bc_c$ and $s\bar c_a=B_a$, $sB_a=0$, the BRST operator
satisfies $s^2=0$. The ghost is the field that carries the transformation's parameter, and the nilpotency is what makes
the cohomology the right state space.

**Why it vanishes in the abelian limit.** $f_{abc}=0$ makes $sc_a=0$, and the ghost decouples because the Jacobian is
field-independent: $\det(\partial\cdot\partial)$ is a constant. The electromagnetic category therefore has no ghost, and
the difference is the structure constants.

**Why the ghost's sign matters.** The ghost loop contributes with the opposite sign to the gluon loop and with the same
sign as the quark loop in the beta function. The one-loop article's arithmetic, $b_0=\tfrac{11}{3}C_A-\tfrac23T_RN_f$,
is exactly the statement.

## BRST, and Why the Gauge-Fixed Action Is Closed

**The transformation.** On the fields,
$sG_{a,\imath}=D_{\imath} c_a=\partial_{\imath} c_a+g_sf_{abc}G_{b,\imath}c_c$,
$sq_f=-ig_sc_aT_aq_f$, $sc_a=-\tfrac12g_sf_{abc}c_bc_c$, $s\bar c_a=B_a$, $sB_a=0$.

**Nilpotency.** $s^2G=D_{\imath}(sc_a)+\dots=0$ because the curvature's Bianchi identity and the Jacobi identity cancel
the two orderings; $s^2q=0$ because $T_aT_b-T_bT_a=if_{abc}T_c$; $s^2c=0$ by the Jacobi identity. Three checks, all
using the algebra's associativity.

**The action's closure.** $sS_{\mathrm{gf}}=0$ is the statement that the gauge-fixing and ghost terms are themselves
BRST-exact: $S_{\mathrm{gf}}=s\Psi$ for a gauge-fixing fermion $\Psi$. The exactness is why the physical content does not
depend on the gauge choice.

**What follows.** The physical states are $\mathrm{Ker}\,s/\mathrm{Im}\,s$ at ghost number zero, the observables are
the operators that commute with $s$, and the $\zeta$-independence of every observable is a corollary. This is the
precise version of the article's "no observable depends on $\zeta$".

**The anomaly, in this language.** The measure is not BRST invariant when the fermion content is chiral, and the
obstruction is the anomaly. For QCD the fermion content is vector-like and the obstruction vanishes; for the full
Standard Model it does not, and the cancellation is a constraint on the content.

## The Gribov Region, Quantified

**The horizon.** The representative condition $\partial_{\imath} G_{a,\imath}=0$ defines a hyperplane; the orbit intersects
it more than once when the Faddeev–Popov operator $M=-D_{\imath}\partial_{\imath}$ develops a zero mode. The set where the
lowest eigenvalue vanishes is the Gribov horizon $\partial\Omega$.

**The first region.** The Gribov region $\Omega$ is the set of configurations with $M>0$; it is bounded, convex, and
contains the origin. It is the natural domain of the gauge-fixed integral, and it cuts every orbit at least once but not
exactly once.

**The fundamental modular region.** The set of absolute minima of the orbit's norm cuts every orbit exactly once, and it
lies inside $\Omega$. Its boundary is where two copies are degenerate, and it is the correct domain.

**What the restriction changes.** The restriction to $\Omega$ modifies the infrared behaviour of the propagators and
produces a gluon propagator that vanishes at zero momentum rather than diverging. That behaviour is what the lattice
sees, and the coincidence is the category's one quantitative statement about the ambiguity.

**What it does not change.** Anything perturbative. The horizon is at field strengths of order $1/g_s$, which the loop
expansion never reaches, so the perturbative series is unaffected and the coefficient article needs no correction.

**Why the question is stated and not solved.** Because a complete definition of the restriction requires a
non-perturbative construction the category does not have. The lattice regulates it implicitly, and the article says
so rather than presenting a solution it does not possess.

## What Changes on the Lattice

**The variables.** Links $U_{\imath}(x)=\exp\bigl(iag_sG_{a,\imath}(x)T_a\bigr)$ in the fundamental, with the gauge
field recovered in the limit $a\to0$. The link is the parallel transporter over one spacing, and the choice is forced
by gauge invariance on a discrete set of points.

**The measure.** The Haar measure on each link, which is the unique invariant measure on a compact group. The measure's
compactness is what makes the integral finite and what the continuum's gauge fixing is trying to imitate.

**No ghost.** The lattice integral is over the links and not over the algebra, so there is no orbit to divide by and no
Jacobian. The ghost appears only when the continuum limit is taken, and its appearance is the statement that the
gauge fixing is a continuum artefact.

**The action.** The Wilson plaquette, $\beta\sum_{\square}\bigl(1-\tfrac1{N_c}\mathrm{Re}\,\mathrm{Tr}\,U_\square\bigr)$
with $\beta=2N_c/g_s^2$. Its expansion in $a$ reproduces the curvature square plus irrelevant terms, and the expansion's
first correction is the smallest lattice artefact.

**Reflection positivity.** The Euclidean correlation functions satisfy it, which is what makes the lattice theory a
quantum theory rather than a statistical model. The check is the lattice's version of the axioms, and it is the one
property that must hold at every $a$.

**What the lattice supplies the category.** The non-perturbative numbers: the condensate, the transition temperature,
the hadron masses, $\chi_t$, and the running at low scales. Every "measured" number in the category that is not
measured in an experiment is measured on the lattice, and the two kinds of measurement are kept apart in the notation.

## The Measure, and Why It Is the Whole Story

**The claim.** Three of the category's central statements are statements about the measure rather than about the
integrand: the anomaly, the ghost, and the theta term's physicality.

**The anomaly.** A symmetry of the integrand that is not a symmetry of the measure is anomalous. The axial rotation is
the example: it leaves the density invariant when the quarks are massless and changes the measure by a Jacobian that is
the topological density.

**The ghost.** The measure over connections is not a measure over orbits, and the division by the orbit's volume
produces the determinant. The determinant is the measure's correction, and the ghost is its representation.

**The theta term.** The measure's sum over winding sectors is what makes the total derivative physical. The integrand's
total derivative integrates to zero on a contractible configuration space and to $32\pi^2Q$ on the compactified one, and
the compactification is a statement about the measure's domain.

**Why this belongs in the promotion article.** Because the promotion is where the integrand becomes an integral, and
the integral's domain and measure are the promotion's own. A reader who thinks of the promotion as a formal
substitution will miss that it is the step at which these three statements become available.

**What the category does not do with it.** It does not compute the measure's Jacobian for a general configuration; the
anomaly's coefficient is computed by the triangle diagram instead, and the two computations agree. The agreement is the
check that the measure's story and the diagram's story are the same story.

## Checks

**The commutator check.** $[G_{a,\imath}(\vec x),\Pi_{b,\jmath}(\vec y)]=i\delta_{ab}\delta_{\imath\jmath}
\delta^{(3)}(\vec x-\vec y)$ with $\Pi$ the canonical momentum, which the gauge-fixed action produces. The check is
that the interaction does not change the equal-time bracket, which it does not because it contains no time derivatives
of the connection.

**The polarisation count.** Four components, one constraint, one gauge freedom, two physical, times eight colours. The
canonical road's count and the functional road's ghost count agree, and both agree with the thermodynamic article's
$2(N_c^2-1)=16$.

**The nilpotency check.** $s^2=0$ on $G$, $q$, $c$, $\bar c$ and $B$. Four applications, each using a different
identity: Bianchi, the algebra, Jacobi, and the definition.

**The $\zeta$-independence check.** The gluon propagator's $\zeta$-dependent piece is longitudinal and cancels against
the ghost's contribution in every physical amplitude. The check is the Ward–Slavnov–Taylor identity's simplest case.

**The ghost-sign check.** The ghost loop enters the self-energy with the opposite sign to the gluon loop and the same
sign as the quark loop. The resulting $b_0$ matches the splitting-function moment, and the two computations are the
article's consistency check.

**The lattice-limit check.** The Wilson action's expansion reproduces $-\tfrac14G^2$ plus terms of order $a^2$, and
the coefficient of the leading term is one. The check is dimensional and it fixes $\beta=2N_c/g_s^2$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $a_{a,\lambda}$, $a^\dagger_{a,\lambda}$ | gluon ladder operators |
| $b$, $d$ | quark and antiquark operators |
| $c_a$, $\bar c_a$ | ghost and antighost |
| $B_a$ | Nakanishi–Lautrup field |
| $s$ | BRST operator |
| $\zeta$ | gauge parameter |
| $\Omega$, $\partial\Omega$ | Gribov region and horizon |
| $U_{\imath}(x)$ | lattice link variable |
| $\beta$ | $2N_c/g_s^2$ |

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
