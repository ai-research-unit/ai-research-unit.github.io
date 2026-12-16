# __The Field Equation of the Degenerate-Scalar Case: Sixteen Degenerate Modes and a Trace Without a Trace Mass__

----> <a
href="../articles_physics_simplified/the-field-equation-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What do the variations of the ten-row display say, and what changes in them when the trace
quadratic is gone?

**The answer.** Three of the four equations are the parent's, letter for letter: the connection equation, the
fermion equation and the Gauss law. The scalar equation is the parent's matrix wave equation with $\mu_{s}=0$,
and the change in it is one number: all sixteen components carry the same mass term $\mu_{\Xi}$, and there is no
separate trace mass. Linearised at $\Xi=0$ the scalar equation has sixteen degenerate modes at $\mu_{\Xi}$, no
zero mode and no flat direction.

**Why the count of equations matters.** A deletion of a row could in principle delete an equation, or change the
number of constraints, or decouple a component. None of those happens, and each has its own reason: the
connection equation does not read a scalar mass; the Gauss law comes from the gauge sector, which $g_{4}\neq0$
keeps; and the scalar equation keeps every component because the trace is still a dynamical mode. The article
states the four equations and then the linearisation, because the linearisation is where the case's physics
first appears.

**The scope and the position.** Above $M_{\mathrm{VR}}$, at $\Xi=0$. Fourth article of *Biquaternion Universe
Primordial Model Degenerate-Scalar*. It cites the parent's variation and the machinery article's derivation, and
it defers the one-loop splitting of the sixteen to *The Effective Theory*.

## The Connection Equation

**The equation.** The variation of the gauge block and of the scalar kinetic block with respect to
$A_{\imath}$ gives the parent's covariant divergence equation,

$$
D_{\imath}F_{\imath\jmath}=J_{\jmath},
$$

with $J_{\jmath}$ the sum of the fermion current and the scalar current
$ig_{4}[\Xi,D_{\jmath}\Xi]$. Nothing in $J_{\jmath}$ reads $\mu_{s}$: the scalar current comes from the kinetic term,
and the kinetic term is row $3$.

**Why the deletion cannot touch it.** The only way a scalar mass enters a gauge equation is through a vacuum
expectation value, which would give the connection a mass and change the left-hand side. The phase has no
expectation value, so the connection is massless and the equation is the parent's. The case is not a de-gauging
and not a partial one.

**The current is conserved.** $D_{\jmath}J_{\jmath}=0$ follows from the antisymmetry of $F_{\imath\jmath}$, and it is the
statement that the scalar and fermion currents are separately conserved under the local group. The conservation
does not depend on the quadratic coefficients.

## The Scalar Equation

**The equation.** Varying the scalar kinetic block and the potential gives

$$
-D_{\imath}D_{\imath}\Xi+\frac{\partial V}{\partial\Xi^{\dagger}}+\bigl(\text{Yukawa bilinear}\bigr)=0,
$$

with $\partial V/\partial\Xi^{\dagger}$ the matrix gradient of the potential. Because $V$ now contains only
$\mu_{\Xi}\operatorname{tr}\Xi^{2}$ and the four quartics, its gradient is

$$
\frac{\partial V}{\partial\Xi^{\dagger}}
=\mu_{\Xi}\Xi+\bigl(\text{the quartic gradient}\bigr),
$$

and the quartic gradient is homogeneous of degree three in $\Xi$. The trace quadratic's contribution,
$2\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$, is absent: that is the whole change.

**What the absent term was.** $2\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$ is the only term in the scalar equation
that points along the identity. It is what gives the trace direction its own restoring force, and its absence is
why the sixteen components now have one frequency instead of two. A reader can see the deletion in the equation
as one term proportional to the unit matrix.

**The Yukawa bilinear.** Both rows are present, so the source term is the parent's,
$2y\,\xi\xi^{\dagger}$-like in the traceless channel plus $2y'(\bar\xi\xi)$-like in the trace channel. The two
channels are distinguishable in the source and indistinguishable in the mass. That is the same split symmetry
the density article states, read in the equation of motion.

**No constraint on the trace.** The trace component of the equation is a genuine equation of motion and not a
constraint: it is second order in time, it has a kinetic term, and it determines $\operatorname{tr}\Xi$ from the
sources. A model with $\operatorname{tr}\Xi=0$ imposed would have replaced this equation with a constraint, and
would have fifteen fields; the case does not.

## The Fermion Equation and the Gauss Law

**The fermion equation.** Eight Weyl fields, minimally coupled, with the Yukawa mass matrices proportional to
$\Xi$:

$$
-\sum_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}(D_{\imath}\xi)-\bigl(y\,\Xi_{0}+y'(\operatorname{tr}\Xi)\bigr)\xi=0,
$$

in the two-component notation the corpus uses, with the second structure acting on the trace channel. Both
couplings are kept, so the equation is the parent's. At $\Xi=0$ the mass term vanishes and the fields are
massless.

**The Gauss law.** The $A_{0}$ equation is a constraint, and it is the parent's: fifteen generators, fifteen
constraints, the same charge densities. The number of constraints is a property of the gauge group and of the
representation of the matter, and neither moved.

**Why these two equations certify the deletion.** If the case had removed a field or changed a
representation, one of these two equations would show it: the fermion equation would lose a channel, or the
Gauss law would lose a constraint. Neither does. The deletion is a term in the scalar potential, and it shows
up only in the scalar equation.

## The Linearised Equation at the Origin

**The fluctuation.** Write $\Xi=0+\delta\Xi$ and keep terms linear in $\delta\Xi$. The quartic gradient is
order three and drops; the Yukawa bilinear is order two in the fermions and drops at the level of the free
scalar; the connection is set to zero. The equation is

$$
\bigl(-\Box+\mu_{\Xi}\bigr)\delta\Xi=0,
$$

component by component, in the signature where the on-shell condition is $k^{2}+\mu_{\Xi}=0$.

**Sixteen degenerate modes.** The operator is $\mu_{\Xi}$ times the identity on the sixteen real components, so
the spectrum is sixteen modes with one mass. There is no zero mode, because $\mu_{\Xi}>0$; there is no flat
direction, because the quadratic form is positive definite; and there is no mixing between the trace and the
traceless part, not because they decouple but because they have the same mass and no quadratic cross term
exists at all.

**What the degeneracy is not.** It is not a symmetry of the equation: the quartic terms, kept in the full
equation and dropped in the linearisation, distinguish the trace. It is not the parent's spectrum read at
$\mu_{s}=0$ with the trace mass dropped by hand; it is the spectrum of the model with the row deleted. And it is
not a statement about the pole masses at one loop, which split, as *The Effective Theory* shows.

**What the linearisation does not show.** It does not show whether the degeneracy survives interactions. The
full equation's quartic terms are $\mathrm{U}(4)$-invariant and not $\mathrm{O}(16)$-invariant, so the
degeneracy is a property of the free theory at the symmetric point. The one-loop question is whether the
interaction regenerates a mass difference, and that is a computation, not a reading of the equation.

## The Potential Along a Ray

**One function of one variable.** Writing $\Xi=\xi\mathsf U_{\mathrm{dir}}$ with $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=\tfrac12$, the
potential along the ray through $\mathsf U_{\mathrm{dir}}$ is

$$
V(\xi\mathsf U_{\mathrm{dir}})=\frac{\mu_{\Xi}}{2}\xi^{2}+\xi^{4}\Bigl[\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\frac{\lambda_{2}}{4}+\frac{\lambda_{3}}{2}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}+\lambda_{4}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{4}\Bigr],
$$

so every statement about the scalar equation's radial content is a statement about one quartic polynomial per
direction. For $\mathsf U_{\mathrm{dir}}$ the normalised identity direction the bracket is
$(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4})/16$, which is the trace line's quartic coefficient.

**The static equation along the ray.** $\mathrm dV/\mathrm d\xi=0$ gives

$$
\xi\Bigl[\mu_{\Xi}+4f(\mathsf U_{\mathrm{dir}})\xi^{2}\Bigr]=0,
\qquad
f=\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\frac{\lambda_{2}}{4}+\frac{\lambda_{3}}{2}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}+\lambda_{4}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{4},
$$

So a nonzero static amplitude exists only where $f<0$, and on the boundedness cone $f>0$ for every direction.
That is the scalar equation's own proof of the uniqueness statement of *The Solutions*: the second root is
outside the cone or absent, and the origin is the only static homogeneous solution inside it.

**Why the identity is worth writing.** It turns "the potential has one minimum" into an algebraic statement
about one bracket, and it shows that the deletion's effect is entirely in the quadratic term: $\mu_{s}$ would
have added $2\mu_{s}(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}\xi^{2}$ to the first bracket, changing the mass along the
ray and not the quartic at all. A reader who wants to see the deletion in one formula has it here.

**The convention-free check.** The two statements — the trace line's quartic coefficient and the identity
direction's bracket — agree, and they agree because $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}=\tfrac1{16}$,
$(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{2}=2$ and $(\operatorname{tr}\mathsf U_{\mathrm{dir}})^{4}=4$ at $\mathsf U_{\mathrm{dir}}=\mathbb 1/(2\sqrt2)$. The
arithmetic is a check on the normalisation and not a new result.

## The Equation's Four Projections

**The trace projection.** Projecting the scalar equation onto the identity gives the equation for
$\operatorname{tr}\Xi$, and the quadratic part of that projection is $\mu_{\Xi}\operatorname{tr}\Xi$ — the
same coefficient as the fifteen's, which is the equation's version of the degeneracy. The quartic part of the
projection involves $\operatorname{tr}\Xi^{3}$ and the trace-channel quartics, so it is the part that
distinguishes the direction.

**The traceless projection.** Projecting onto the traceless part gives fifteen equations whose quadratic part
is $\mu_{\Xi}$ times the traceless field. The two projections have the same quadratic coefficient and
different quartic ones, which is a compact way of saying that the split is a representation split at tree
level and a dynamical one at one loop.

**The off-diagonal projection.** Nothing couples the trace to the traceless part at the quadratic level: every
quartic is at least cubic in the fields, so its second derivative at the origin vanishes in every direction,
including the mixed ones. So the quadratic form is block-diagonal with equal blocks, and "no mixing" and
"equal masses" are two statements about the same absence.

**The Yukawa projection.** The fermion bilinear couples to the trace through $y'$ and to the traceless part
through $y$, and the two couplings are independent. So the scalar equation's source distinguishes what the
mass term does not, which is why the leaf $y'=0$ and the leaf $y=0$ are different neighbours of the same case.

## What the Article Does Not Do

It does not derive the equations from the action; the variation is the parent's and is cited. It does not
solve them in a background, which is the chain's and the effective theory's. It does not include the ghost and
gauge-fixing sectors in the linearisation, which the parent's Faddeev–Popov article does. It does not state
the one-loop corrected equations of motion, only the tree ones, and it is explicit that the sixteenfold
degeneracy is a property of the tree equation.

## Checks

1. The connection equation is the parent's: $D_{\imath}F_{\imath\jmath}=J_{\jmath}$, with no scalar mass in $J_{\jmath}$.
2. The scalar equation is the parent's with $2\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$ absent.
3. The fermion equation keeps both Yukawa structures; the Gauss law keeps fifteen constraints.
4. The linearised scalar operator is $-\Box+\mu_{\Xi}$ on all sixteen components.
5. The on-shell condition is $k^{2}+\mu_{\Xi}=0$ for every component; no zero mode, no flat direction.
6. No constraint on $\operatorname{tr}\Xi$ is imposed anywhere.

## Summary

The case's equations are the parent's with one term removed from the scalar equation: the piece proportional to
the identity, $2\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$. The connection equation, the fermion equation and the
Gauss law are unchanged, because none of them reads a scalar mass and because the gauge sector is untouched.
Linearised at $\Xi=0$ the scalar equation is $(-\Box+\mu_{\Xi})\delta\Xi=0$ on sixteen components: sixteen
degenerate massive modes, no zero mode, no flat direction, no mixing. The equation does not choose a direction,
and the symmetric point is its solution; the direction and the split are the loop's business, not the
variation's.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $D_{\imath}$ | the $\mathrm{SU}(4)$ covariant derivative, coupling $g_{4}$ |
| $J_{\jmath}$ | the sum of the fermion and scalar currents |
| $\partial V/\partial\Xi^{\dagger}$ | the matrix gradient of the scalar potential |
| $\delta\Xi$ | the fluctuation about $\Xi=0$ |
| $k^{2}+\mu_{\Xi}=0$ | the on-shell condition, sixteen times |

## Further Reading

- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). Trace, curvature, ghosts and the determinant.
- [The Lagrangian and the Scalar Matrix](the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.html). One field, one commutator, four quartics.
- [The Solutions of the Degenerate-Scalar Case](the-solutions-of-the-degenerate-scalar-case.html). The equation solved.
- [The Effective Theory of the Degenerate-Scalar Case](the-effective-theory-of-the-degenerate-scalar-case.html). Where the sixteen split.
