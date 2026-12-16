# __The Field Equation of the Massless-Traceless Case: A Massless Traceless Block and a Massive Trace__

----> <a href="../articles_physics_simplified/the-field-equation-of-the-massless-traceless-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The action of the case differs from the parent's by one term. What does that term's absence do
to the three field equations, and what are the linearised equations at the symmetric point?

**The answer.**

$$
\boxed{\;D^{2}\Xi+\mu_{s}(\operatorname{tr}\Xi)\mathbb 1+2\lambda_{1}\Xi^{3}+2\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi+\dots=0,
\qquad
D^{2}\Xi_{0}=0,\qquad \bigl(\square+4\mu_{s}\bigr)\tau=0 .\;}
$$

**The three statements.** The connection equation is the parent's, sourced, because $g_{4}\neq0$ and both
currents exist. The scalar equation is the parent's with the $\mu_{\Xi}$-term gone, so at $\Xi=0$ its traceless
projection is a free massless matrix wave equation and its trace projection is a massive Klein–Gordon equation
at $4\mu_{s}$. The fermion equation is the parent's, and its mass matrix vanishes at $\Xi=0$ because both
structures are proportional to the scalar.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=0$. The equations are stated, not re-derived: the
variation is the parent's and the only change is one term.

**Position.** The equation article of *Biquaternion Universe Primordial Model Massless-Traceless*. It states
the three equations and the linearisation at the symmetric point; it does not re-derive the variation and it
does not solve the equations, which is *The Solutions*'.

## The Scalar Equation

Varying the action with respect to the Hermitian field gives

$$
D^{2}\Xi+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1
+2\lambda_{1}\Xi^{3}+2\lambda_{2}\operatorname{tr}\bigl(\Xi^{2}\bigr)\Xi
+\lambda_{3}\Bigl[\bigl(\operatorname{tr}\Xi\bigr)\operatorname{tr}\bigl(\Xi^{2}\bigr)\mathbb 1+\bigl(\operatorname{tr}\Xi\bigr)^{2}\Xi\Bigr]
+2\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{3}\mathbb 1=0 .
$$

The overall factor $\tfrac12$ of $\partial V/\partial\Xi$ is absorbed in the normalisation of the kinetic term;
in the canonical trace field $\tau=s/\sqrt2$ the mass below comes out $4\mu_{s}$ and not $8\mu_{s}$, which is
the check that the normalisation is right.

**What the deletion did.** The parent's equation carries $+\mu_{\Xi}\Xi$ as its first non-derivative term. It is
absent here, and its absence is the whole difference: no term in the equation is linear in $\Xi$ alone.

**At the symmetric point.** Set $\Xi=0$ and keep the first order in $\delta\Xi$. Every quartic term is second
order or higher, so

$$
D^{2}\delta\Xi+\mu_{s}\bigl(\operatorname{tr}\delta\Xi\bigr)\mathbb 1=0 .
$$

Project on the two blocks, using $\operatorname{tr}\delta\Xi_{0}=0$:

$$
D^{2}\delta\Xi_{0}=0,
\qquad
\bigl(\square+4\mu_{s}\bigr)\delta\tau=0 .
$$

The first is a free massless matrix wave equation on fifteen components — the fifteen zero modes of the
spectrum, written as an equation. The second is a massive Klein–Gordon equation on one component, with mass
$4\mu_{s}$ and not $2\mu_{s}$: the factor four is $\operatorname{tr}\mathbb 1$ and it is the same four that
appears in the parent's $\mu_{\Xi}+4\mu_{s}$.

**Why the blocks do not mix.** The only term that could couple them at linear order is $\mu_{\Xi}\Xi$, and it is
gone. The quartic couplings do couple them, but only at second order in the fluctuation: the mixing is an
interaction, not a mass.

## The Connection Equation

$$
D_{\imath}F_{\imath\jmath}=g_{4}J_{\jmath},
\qquad
J_{\jmath}=J_{\text{fermion},\jmath}+J_{\text{scalar},\jmath},
$$

with the fermion current $\bar\xi iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}t_{a}\xi$ and the scalar current
$i[\Xi,D_{\jmath}\Xi]$ in the adjoint. This is the parent's equation character for character. Two things are worth
saying and neither is a change:

- **The scalar current vanishes at $\Xi=0$.** A background that is zero sources nothing, so the symmetric
  configuration is a solution with $A=0$ and no source.
- **No mass term appears.** A mass for a connection needs a background with $\operatorname{tr}\Xi^{2}\neq0$ and
  a commutator, and above $M_{\mathrm{VR}}$ the background is zero. The fifteen connections are massless, and
  the equation says so: it is $D_{\imath}F_{\imath\jmath}=g_{4}J_{\jmath}$ and not a Proca equation.

**The consequence for the gauge sector.** Nothing in the case's scalar deletion reaches the connection equation
except through the scalar current, and the scalar current is the parent's. So the classical gauge dynamics —
the eighty brackets, the five connection-carrying vertex types, the asymptotic freedom — is inherited without
modification.

## The Fermion Equation

$$
\bigl(\mathbf{D}+y\,\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1\bigr)\xi=0 .
$$

**At $\Xi=0$ the mass matrix vanishes.** Both structures are proportional to the scalar, so at the symmetric
point the eight Weyl fields are massless and the equation is the massless Dirac equation. This is the parent's
statement and the deletion does not touch it: $\mu_{\Xi}$ is a scalar mass coefficient and appears in no fermion
row.

**At a background the mass matrix is the parent's.** For $\Xi=t\mathbb 1+vD$ it is
$\mathbb M=yvD+4y't\,\mathbb 1$, with eigenvalues $-3yv+4y't$ and $+yv+4y't$. The case does not change it, and
the fermion-sector articles below $M_{\mathrm{VR}}$ are the ones that read it.

**Why the fermion equation is in this article at all.** Because the case's central computation integrates the
fermion determinant, and the determinant is the square of this operator's. The equation is stated here so that
§*The Chain* can use it without restating it.

## Component by Component

**The fifteen.** Projecting the scalar equation on the basis, $\delta/\delta\chi_{a}$ and using
$\partial\operatorname{tr}\Xi^{4}/\partial\chi_{a}=4\operatorname{tr}(\Xi^{3}t_{a})$, the fifteen components obey

$$
\partial^{2}\chi_{a}+\mu_{s}\,s\operatorname{tr}t_{a}+4\lambda_{1}\operatorname{tr}\bigl(\Xi^{3}t_{a}\bigr)
+4\lambda_{2}\operatorname{tr}\bigl(\Xi^{2}\bigr)\operatorname{tr}\bigl(\Xi t_{a}\bigr)
+2\lambda_{3}\bigl[s\operatorname{tr}(\Xi^{2})\operatorname{tr}t_{a}+s^{2}\operatorname{tr}(\Xi t_{a})\bigr]=0 ,
$$

and $\operatorname{tr}t_{a}=0$ kills the two terms that carry an explicit $\mathbb 1$. What remains is

$$
\partial^{2}\chi_{a}+4\lambda_{1}\operatorname{tr}\bigl(\Xi^{3}t_{a}\bigr)
+4\lambda_{2}\operatorname{tr}\bigl(\Xi^{2}\bigr)\operatorname{tr}\bigl(\Xi t_{a}\bigr)
+2\lambda_{3}s^{2}\operatorname{tr}\bigl(\Xi t_{a}\bigr)=0 .
$$

This is the sentence "no term is linear in $\chi$" written as an equation: every non-derivative term is cubic
in the fields, because $\operatorname{tr}(\Xi^{3}t_{a})$ is quadratic in $\Xi$ times one power of $\Xi$, and
$\operatorname{tr}(\Xi^{2})\operatorname{tr}(\Xi t_{a})$ likewise. Setting $\Xi=0$ makes all of them vanish
identically, which is the fifteen zero modes.

**The trace.** The $s$-projection is the one place where the equation is *not* homogeneous:

$$
\partial^{2}s+4\mu_{s}s+2\lambda_{1}\operatorname{tr}\Xi^{3}+2\lambda_{2}s\operatorname{tr}\Xi^{2}
+2\lambda_{3}\Bigl(2s\operatorname{tr}\Xi^{2}+\frac{s^{3}}{2}\Bigr)+4\lambda_{4}s^{3}=0 ,
$$

i.e. $(\partial^{2}+4\mu_{s})s+2\lambda_{1}\operatorname{tr}\Xi^{3}+(\text{terms with }s)=0$: the source is
$2\lambda_{1}\operatorname{tr}\Xi^{3}$ and the homogeneous mass is $4\mu_{s}$.

with $\kappa$ the combination of section *The Potential Expanded in the Basis* of the action article. The
$\lambda_{1}\operatorname{tr}\Xi^{3}$ term is the source: a background with a non-zero cubic invariant **drives
the trace**. That is why the trace cannot be set to zero by fiat when the adjoint is excited, and why the
decoupling argument of the action article produces a $(\operatorname{tr}\Xi_{0}^{3})^{2}$ operator rather than
nothing. At $\Xi_{0}=0$ the source vanishes and $s=0$ is exact.

**The check on the four.** With $\tau=s/\sqrt2$ the trace equation reads
$(\partial^{2}+4\mu_{s})\tau+\sqrt2\lambda_{1}\operatorname{tr}\Xi^{3}=0$, i.e. a Klein–Gordon equation with
$m^{2}=4\mu_{s}$ and a source. The factor four is $\operatorname{tr}\mathbb 1=4$ acting twice: once in
$\mu_{s}(\operatorname{tr}\Xi)^{2}=\mu_{s}s^{2}$ and once in converting $s$ to the canonical $\tau$. A reader who
finds $2\mu_{s}$ has forgotten the second.

## The Fluctuation Operator and Its Symbol

**Linearisation at a background.** Write $\Xi=\bar\Xi+\delta\Xi$ and keep the terms linear in $\delta\Xi$. The
result is a wave operator with a mass matrix:

$$
\Bigl[-\partial^{2}+H(\bar\Xi)\Bigr]\delta\Xi=0,\qquad
H(\bar\Xi)=\frac{\delta^{2}V}{\delta\Xi\,\delta\Xi}\Big|_{\bar\Xi},
$$

the object whose fifteen-plus-one eigenvalues the coefficient article squares. For a plane wave
$\delta\Xi=\varepsilon\,e^{ikx}$ the symbol is $k^{2}\mathbb 1+H$, and the dispersion relations are
$\omega^{2}=\mathbf k^{2}+h_{i}$ with $h_{i}$ the eigenvalues of $H$.

**Three backgrounds, three symbols.** At $\bar\Xi=0$ the mass matrix vanishes and the symbol is $k^{2}$ on all
sixteen components: the dispersion is $\omega=\lvert\mathbf k\rvert$ fifteen times and $\omega=\sqrt{\mathbf k^{2}+4\mu_{s}}$
once. At $\bar\Xi=\xi D$ the symbol is $k^{2}+H(D)$, whose fifteen eigenvalues are the pattern
of the solutions article; the modes with $h_{i}>0$ have a gap and the ones with $h_{i}=0$ do not. At a
background on an edge of the bounded cone the gap closes on a whole subspace, and $\omega=\lvert\mathbf k\rvert$ on it
— the massless directions are not a point but a manifold, and the fluctuation operator's kernel
has the dimension of that manifold's tangent space.

**Why the symbol is enough for the loop.** The one-loop effective action is
$\tfrac12\operatorname{tr}\ln(-\partial^{2}+H)$, which is a function of the symbol's eigenvalues only. So every
statement about the loop in this category is a statement about the eigenvalues of $H(\mathsf U_{\mathrm{dir}})$, and none of them
needs the eigenvectors — which is why the coefficient article can quote traces and sums of squares and never a
diagonalisation.

## The Equation at a Constant Configuration

**Homogeneity kills the interior.** The potential is a homogeneous quartic in $\Xi$, so
$\Xi\cdot\partial V/\partial\Xi=4V$ identically. A constant solution with $\partial V/\partial\Xi=0$ therefore
has $V=0$, and $V=0$ happens only on the edges of the bounded cone. There is consequently **no constant solution
with $\xi\neq0$ in the interior of the cone** — not "none found", none — and the only interior constant
solution is $\Xi=0$. This is the sharpest form of the statement that the tree has no condensate, and it is a
one-line consequence of homogeneity rather than a computation.

**The directions, at fixed amplitude.** What survives is the *constrained* problem: which directions are
stationary on the sphere $\operatorname{tr}\Xi^{2}=\xi^{2}$? There the constraint relaxes the condition to
$\partial V/\partial\Xi\propto\Xi$ plus a multiple of $\mathbb 1$ over the traceless part, i.e.

$$
4\lambda_{1}\Xi_{0}^{3}+\bigl(4\lambda_{2}\operatorname{tr}\Xi_{0}^{2}-\mu\bigr)\Xi_{0}=\nu\,\mathbb 1 ,
$$

and multiplying by $\Xi_{0}$ shows $\Xi_{0}^{4}\in\operatorname{span}\{\Xi_{0}^{2},\Xi_{0}\}$: the minimal
polynomial of $\Xi_{0}$ has degree at most two, so **every stationary direction has at most two distinct
eigenvalues**. The condition is satisfied by both two-value patterns for every $(\lambda_{1},\lambda_{2})$, so
stationarity of the direction is generic and the *choice* among the stationary directions is what the couplings
decide.

**The amplitude, at fixed direction.** Along the ray the potential is $\xi^{4}f(\mathsf U_{\mathrm{dir}})$, whose derivative is
$4\xi^{3}f$; so the amplitude is stationary at $\xi=0$ or where $f$ vanishes. Combining the two statements:
the equation's constant solutions are $\Xi=0$ everywhere in the interior, and the flat manifolds
$\{\,U\mathsf U_{\mathrm{dir},0}U^{\dagger}\}$ on the edges.

**The orbit directions are flat at every configuration.** Because $V(U\Xi U^{\dagger})=V(\Xi)$, the potential is
constant along the curve $\Xi(\epsilon)=e^{\epsilon t}\Xi e^{-\epsilon t}$ for any generator $t$. So its first
*and second* derivatives along the orbit tangent $[t,\Xi]$ vanish identically, at every $\Xi$ and not only at a
stationary point. At a stationary point, where the Hessian is positive semidefinite, that statement upgrades to
"the orbit directions are zero modes", and their number is the dimension of the orbit. At a non-stationary point
the Hessian can be indefinite and the quadratic form vanishes on the orbit without the eigenvalues doing so;
both statements are true and they are not the same statement. The distinction matters at the edges of the cone,
where the potential is flat but the Hessian is not semidefinite in every direction.

**The amplitude directions.** What the orbit argument does not give is flatness in the amplitude. Along the ray
$\xi\mapsto\xi\mathsf U_{\mathrm{dir}}$ the potential is $\xi^{4}f(\mathsf U_{\mathrm{dir}})$, whose second derivative is $12f(\mathsf U_{\mathrm{dir}})\xi^{2}$:
flat in amplitude exactly where $f$ vanishes, i.e. on the edges. So the zero set of the equation at a constant
configuration is "orbit times amplitude" on the edges and "a point times an amplitude" elsewhere, and the
constant solutions of the case are classified by which of the two they are.

## What the Equations Do Not Say

**They do not select a vacuum.** $\Xi=0$ solves them, and so does every constant configuration with
$V'(\Xi)=0$. At $\mu_{\Xi}=0$ and $\lambda$'s in the bounded region the only constant solution of the
*potential* is $\Xi=0$; at the boundary of the region a whole orbit of constant configurations solves it, which
is *The Solutions*' subject.

**They do not fix a scale.** The equations are scale invariant at $\mu_{\Xi}=0$: if $\Xi(x)$ solves them, so
does $\Xi(\lambda x)$ with the couplings held fixed. A classical solution therefore comes with a free
amplitude, and the amplitude is fixed only by the one-loop potential.

**They do not make the fifteen Goldstones.** A Goldstone is a flat direction of a potential *after* a vacuum is
chosen and a symmetry is broken. Here no vacuum is chosen and no symmetry is broken: the fifteen are flat
directions of a symmetric phase, and their equation is $D^{2}\Xi_{0}=0$ and not a constraint.

## Checks

1. The scalar equation has no term linear in $\Xi$ alone: the parent's $\mu_{\Xi}\Xi$ is absent.
2. At $\Xi=0$ the linearised equation is $D^{2}\delta\Xi+\mu_{s}(\operatorname{tr}\delta\Xi)\mathbb 1=0$.
3. Its traceless projection is $D^{2}\delta\Xi_{0}=0$; its trace projection is $(\square+4\mu_{s})\delta\tau=0$.
4. The trace mass is $4\mu_{s}$, which fixes the normalisation $\tau=s/\sqrt2$.
5. The connection equation is the parent's, sourced, with no mass term and a vanishing scalar current at the
   origin.
6. The fermion mass matrix is $y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$ and vanishes at $\Xi=0$.
7. The equations are invariant under $x\mapsto\lambda x$ at $\mu_{\Xi}=0$.

## Summary

The case's field equations are the parent's with one term removed. The scalar equation loses its only linear
term, so at the symmetric point the fifteen satisfy a free massless matrix wave equation and the trace satisfies
a massive one at $4\mu_{s}$; the connection equation is untouched and has no mass term because the background is
zero; the fermion equation keeps both Yukawa structures and is massless at the origin. The equations are scale
invariant, they select no vacuum, and they do not make the fifteen Goldstones — three statements that the rest
of the category depends on.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $D^{2}$ | $D_{\imath}D_{\imath}$ in the representation of the field it acts on |
| $\delta\Xi_{0}$, $\delta\tau$ | the traceless and canonical-trace fluctuations about $\Xi=0$ |
| $\mathbb M$ | the fermion mass matrix $y\Xi_{0}+y'(\operatorname{tr}\Xi)\mathbb 1$ |

## Further Reading

- [The Field Equation of the Traceless-Yukawa Case](the-field-equation-of-the-traceless-yukawa-case.html). The same equations one deletion over.
- [The Two Masses Above $M_{\mathrm{VR}}$](the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). Where the $4\mu_{s}$ comes from.
- [The Solutions of the Massless-Traceless Case](the-solutions-of-the-massless-traceless-case.html). The equations solved.
