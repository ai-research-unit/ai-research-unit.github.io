# __The Field Equation of the Massless-Scalar Case: Sixteen Zero Modes and a Quartic Only__

----> <a href="../articles_physics_simplified/the-field-equation-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Two terms are gone from the action. What do their absences do to the three field equations,
and what are the linearised equations at the symmetric point?

**The answer.**

$$
\boxed{\;D^{2}\Xi+2\lambda_{1}\Xi^{3}+2\lambda_{2}\operatorname{tr}(\Xi^{2})\Xi
+\lambda_{3}\bigl[\operatorname{tr}\Xi\,\operatorname{tr}(\Xi^{2})\mathbb 1+(\operatorname{tr}\Xi)^{2}\Xi\bigr]
+2\lambda_{4}(\operatorname{tr}\Xi)^{3}\mathbb 1=0,
\qquad
D^{2}\delta\Xi=0\text{ on all sixteen}.\;}
$$

**The three statements.** The connection equation is the parent's, sourced, because $g_{4}\neq0$ and both
currents exist. The scalar equation is the parent's with both quadratic terms gone, so no term in it is linear
in $\Xi$ alone and the linearisation at $\Xi=0$ is a free massless matrix wave equation on all sixteen
components — one block, not two. The fermion equation is the parent's, and its mass matrix vanishes at
$\Xi=0$ because both structures are proportional to the scalar.

**The one structural difference from the sibling case.** In the massless-traceless case the surviving quadratic
left a mass term in the trace direction, and the linearised equation split: fifteen massless, one at
$4\mu_{s}$. Here both quadratics are gone, the linearised equation does not split, and all sixteen components
obey the same free equation. There is no direction in which the equation has a gap.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$. The equations are stated, not re-derived: the
variation is the parent's and the only change is two terms.

**Position.** The equation article of *Biquaternion Universe Primordial Model Massless-Scalar*. It states the
three equations, the linearisation at the symmetric point and the constant-configuration problem; it does not
re-derive the variation and it does not solve the equations, which is *The Solutions*'.

## The Scalar Equation

Varying the action with respect to the Hermitian field gives

$$
D^{2}\Xi+2\lambda_{1}\Xi^{3}+2\lambda_{2}\operatorname{tr}\bigl(\Xi^{2}\bigr)\Xi
+\lambda_{3}\Bigl[\bigl(\operatorname{tr}\Xi\bigr)\operatorname{tr}\bigl(\Xi^{2}\bigr)\mathbb 1+\bigl(\operatorname{tr}\Xi\bigr)^{2}\Xi\Bigr]
+2\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{3}\mathbb 1=0 .
$$

This is the parent's equation with the two terms $+\mu_{\Xi}\Xi$ and $+\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$
struck out. Nothing else changed: the quartic terms carry the coefficients the density gave them, the
covariant d'Alembertian is the parent's, and the overall normalisation is the one that makes the quartic
coefficients match the potential.

**What the deletions did.** The parent's equation has exactly two terms that are linear in the field when the
background is zero. Both are gone. What remains is a sum of a second-derivative term and terms of odd degree
three or higher in the field. A reader can verify the degrees term by term: $\Xi^{3}$ is cubic,
$\operatorname{tr}(\Xi^{2})\Xi$ is cubic, $\operatorname{tr}\Xi\,\operatorname{tr}(\Xi^{2})\mathbb 1$ is cubic,
$(\operatorname{tr}\Xi)^{2}\Xi$ is cubic, $(\operatorname{tr}\Xi)^{3}\mathbb 1$ is cubic. **Every non-derivative
term is cubic.**

**No mass anywhere, and no mixing at linear order.** A mass term in a matrix equation is a term linear in
$\Xi$ with a coefficient that does not vanish at $\Xi=0$; there is none. A mixing term at linear order is a
term that couples the trace to the traceless part in the linearised equation; the only such term in the parent
was $\mu_{s}(\operatorname{tr}\delta\Xi)\mathbb 1$, and it is gone. The linearised equation is therefore
diagonal on the whole sixteen, not block diagonal on $15+1$.

## At the Symmetric Point

Set $\Xi=0$ and keep the first order in $\delta\Xi$. Every non-derivative term is cubic, so all of them vanish
at first order, and

$$
D^{2}\delta\Xi=0\qquad\text{on all sixteen components}.
$$

This is one equation and not two, and that is the case's signature. Project on any basis and it reads
$\Box\,\delta\Xi_{ij}=0$ for each of the sixteen real components: sixteen free massless scalars, with no gap
and no split.

**What the equation does not do.** It does not select a direction: $\delta\Xi$ may point anywhere in the
sixteen-dimensional space and the equation is satisfied. It does not select an amplitude: any constant
$\Xi=\Xi_{*}$ with $\Xi_{*}$ small enough is a solution of the full equation only if the cubic terms vanish,
and at $\Xi_{*}=0$ they do; but there is no other constant solution, as the section on constant configurations
shows. And it does not produce a scale: the equation is homogeneous of degree one in $\Xi$ at linear order and
of mixed odd degree beyond, with no dimensionful coefficient.

## The Connection Equation

$$
D_{\imath}F_{\imath\jmath}=g_{4}J_{\jmath},
\qquad
J_{\jmath}=J_{\text{fermion},\jmath}+J_{\text{scalar},\jmath},
$$

with the fermion current $\bar\xi iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}t_{a}\xi$ and the scalar current $i[\Xi,D_{\jmath}\Xi]$ in the
adjoint. This is the parent's equation character for character, and neither deleted coefficient appears in it.

- **The scalar current vanishes at $\Xi=0$.** A zero background sources nothing, so $(A,\Xi)=(0,0)$ is a
  solution.
- **No mass term appears.** A connection mass needs a background with $\operatorname{tr}\Xi^{2}\neq0$ and a
  non-zero commutator; above $M_{\mathrm{VR}}$ the background is zero, and the equation is
  $D_{\imath}F_{\imath\jmath}=g_{4}J_{\jmath}$, not a Proca equation.
- **The fifteen constraints are the parent's.** The Gauss law comes from the temporal component of this
  equation, and it is untouched because $g_{4}$ and the currents are untouched.

The classical gauge dynamics — the eighty brackets, the five connection-carrying vertex types, the asymptotic
freedom — is therefore inherited without modification. The case is not a de-gauging.

## The Fermion Equation

$$
\bigl(\mathbf{D}+y\,\Xi_{0}+y'\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1\bigr)\xi=0 .
$$

**At $\Xi=0$ the mass matrix vanishes.** Both structures are proportional to the scalar, so at the symmetric
point the eight Weyl fields are massless and the equation is the massless Dirac equation. Neither deletion
touches a fermion row: $\mu_{\Xi}$ and $\mu_{s}$ are scalar coefficients and appear in no fermion term.

**At a background the mass matrix is the parent's.** For $\Xi=t\mathbb 1+vD$ it is
$\mathbb M=yvD+4y't\,\mathbb 1$ with eigenvalues $-3yv+4y't$ and $+yv+4y't$, and the pairing above
$M_{\mathrm{VR}}$ is exact. The case does not change it.

**Why the fermion equation is here.** Because the category's central computation integrates the fermion
determinant, and the determinant is the square of this operator's. The equation is stated once so that the
chain article can use it without restating it.

## Component by Component

**The fifteen.** Contract the matrix equation with $t_{a}$ and use $\operatorname{tr}t_{a}=0$. The three terms
that carry an explicit $\mathbb 1$ die, and what remains is

$$
\partial^{2}\chi_{a}+4\lambda_{1}\operatorname{tr}\bigl(\Xi^{3}t_{a}\bigr)
+\Bigl(4\lambda_{2}\operatorname{tr}\bigl(\Xi^{2}\bigr)+2\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\Bigr)\operatorname{tr}\bigl(\Xi t_{a}\bigr)=0 ,
$$

the factor four coming from $\operatorname{tr}(\Xi t_{a})=\tfrac12\chi_{a}$. Every non-derivative term is
cubic in the fields, so $\Xi=0$ makes them vanish identically: the fifteen zero modes, written as an equation.

**The trace.** Multiply the matrix equation by $\mathbb 1$ and take the trace (an overall factor four does not
matter):

$$
\partial^{2}s+2\lambda_{1}\operatorname{tr}\Xi^{3}
+\bigl(2\lambda_{2}+4\lambda_{3}\bigr)s\operatorname{tr}\Xi^{2}
+\bigl(\lambda_{3}+8\lambda_{4}\bigr)s^{3}=0,\qquad s=\operatorname{tr}\Xi .
$$

**The one place the equation is not homogeneous — and even there it is cubic.** The term
$2\lambda_{1}\operatorname{tr}\Xi^{3}$ is a source that a non-zero traceless background drives: it survives
when $s=0$ and $\Xi_{0}\neq0$. In the massless-traceless case the same source sat beside a linear mass term
$4\mu_{s}s$; here it sits alone, so the trace is driven by the fifteen and not restored by a mass. That is the
statement "the trace is a dynamical direction coupled to the fifteen through $\lambda_{3}$", read as an
equation.

**The check on the chart.** The canonical normalisation of the trace direction is $s/2$ and not $s$, because
$\operatorname{tr}\mathbb 1=4$ makes $\operatorname{tr}\Xi^{2}=\operatorname{tr}\Xi_{0}^{2}+s^{2}/4$. In this
case no number depends on that normalisation, because there is no mass to normalise; the remark is kept so that
a reader who compares with an article that quotes a trace mass knows which chart it was quoted in.

## The Fluctuation Operator and Its Symbol

**Linearisation at a background.** Write $\Xi=\bar\Xi+\delta\Xi$ and keep the terms linear in $\delta\Xi$. The
result is a wave operator with a mass matrix,

$$
\Bigl[-\partial^{2}+H(\bar\Xi)\Bigr]\delta\Xi=0,\qquad
H(\bar\Xi)=\frac{\delta^{2}V}{\delta\Xi\,\delta\Xi}\Big|_{\bar\Xi},
$$

and its symbol at a plane wave $\delta\Xi=\varepsilon e^{ikx}$ is $k^{2}\mathbb 1+H$, with dispersions
$\omega^{2}=\mathbf k^{2}+h_{i}$.

**Three backgrounds, three symbols.**

| background | $H$'s spectrum | dispersion |
| --- | --- | --- |
| $\bar\Xi=0$ | sixteen at $0$ | $\omega=\lvert\mathbf k\rvert$, sixteen times |
| $\bar\Xi=\xi\mathsf U_{\mathrm{dir}}$ inside the cone | sixteen values, four blocks at the reference directions | gapped where $h_{i}>0$, gapless where $h_{i}=0$ |
| $\bar\Xi$ on the cone's edge | zero on a subspace | gapless on that subspace |

The middle row is the one that matters for the loop: the eigenvalues of $H(\mathsf U_{\mathrm{dir}})$ are what the coefficient
article squares, and the operator is diagonalisable in the trace basis at the reference directions.

**Why the symbol is enough.** The one-loop effective action is $\tfrac12\operatorname{tr}\ln(-\partial^{2}+H)$,
a function of the symbol's eigenvalues. So every statement about the loop is a statement about
$\operatorname{tr}H^{2}$, $\operatorname{tr}H^{3}$ and the fermion and gauge determinants, and none needs the
eigenvectors.

## The Equation at a Constant Configuration

**Homogeneity kills the interior.** The potential is a homogeneous quartic, so
$\Xi\cdot\partial V/\partial\Xi=4V$ identically. A constant solution with $\partial V/\partial\Xi=0$ therefore
has $V=0$, and in the interior of the boundedness cone $V$ vanishes only at $\Xi=0$. Hence **the only constant
solution in the interior is $\Xi=0$** — not "none found", none — and the tree has no condensate. The argument
is one line and it does not depend on which quartics are present.

**The constrained problem.** What survives is the question of which *directions* are stationary at fixed
amplitude. On $\operatorname{tr}\Xi^{2}=\xi^{2}$ the condition is $\partial V/\partial\Xi=\nu\Xi$, i.e.

$$
4\lambda_{1}\Xi^{3}+\Bigl(4\lambda_{2}\operatorname{tr}\Xi^{2}+2\lambda_{3}(\operatorname{tr}\Xi)^{2}-\nu\Bigr)\Xi
+\Bigl(2\lambda_{3}\operatorname{tr}\Xi\,\operatorname{tr}\Xi^{2}+4\lambda_{4}(\operatorname{tr}\Xi)^{3}\Bigr)\mathbb 1=0 .
$$

This is one polynomial relation in the matrix, of degree three, with two scalar coefficients. In an eigenbasis
every eigenvalue $x_{i}$ satisfies the *same* cubic $4\lambda_{1}x^{3}+\alpha x+\beta=0$, so **every stationary
direction has at most three distinct eigenvalues**, and the reference directions are the natural members of
that family: $D$ and $E$ with two values, the identity and the rank-one direction with one. The statement is an
algebraic consequence of the equation and not a numerical finding; a reader can check it by multiplying the
display by an eigenvector.

**The amplitude, at fixed direction.** Along a ray the potential is $\xi^{4}f(\mathsf U_{\mathrm{dir}})$, stationary at $\xi=0$
or where $f$ vanishes. Combining the two statements: the equation's constant solutions are $\Xi=0$ inside the
cone and the flat manifolds $\{\,U\mathsf U_{\mathrm{dir},0}U^{\dagger}\}$ on its edges.

**The orbit is flat at every configuration.** Because $V(U\Xi U^{\dagger})=V(\Xi)$, the potential is constant
along $\Xi(\epsilon)=e^{\epsilon t}\Xi e^{-\epsilon t}$ for any generator $t$. Its first and second derivatives
along the orbit tangent $[t,\Xi]$ therefore vanish identically, at every $\Xi$. The consequence is used in the
solutions article: the directions along the gauge orbit never cost anything, so the sixteen are not
sixteen independent curvatures but the curvature of a shape plus the zero cost of rotating it.

## The Dilatation, as a Family of Solutions

The equation is invariant under the classical dilatation: if $\Xi(x)$ is a solution then so is
$e^{\omega}\Xi(e^{\omega}x)$, for every real $\omega$. The invariance is visible term by term — the
d'Alembertian scales as $e^{3\omega}$ and every cubic term as $e^{3\omega}$ — and it has a consequence that
belongs to this article rather than to the symmetry section: **the solution set is a one-parameter family with
no preferred amplitude**. A solution does not come with a scale attached, because rescaling it gives another
solution. Only a term with a dimensionful coefficient could pick one out, and there is none. The condensate's
scale, when the loop supplies it, is therefore not a property of any classical solution: it is a property of
the chosen one.

## Checks

1. Every non-derivative term of the scalar equation is cubic: $\Xi^{3}$, $\operatorname{tr}(\Xi^{2})\Xi$,
   $\operatorname{tr}\Xi\operatorname{tr}(\Xi^{2})\mathbb 1$, $(\operatorname{tr}\Xi)^{2}\Xi$,
   $(\operatorname{tr}\Xi)^{3}\mathbb 1$.
2. The linearised equation at $\Xi=0$ is $D^{2}\delta\Xi=0$ on all sixteen, with no split and no gap.
3. The connection equation is the parent's, and the scalar current vanishes at $\Xi=0$.
4. The fermion mass matrix vanishes at $\Xi=0$ and equals $yvD+4y't\,\mathbb 1$ at $t\mathbb 1+vD$.
5. The fifteen-component equation is homogeneous; the trace equation's only inhomogeneous term is the cubic
   source $2\lambda_{1}\operatorname{tr}\Xi^{3}$.
6. Homogeneity gives $\Xi\cdot\partial V/\partial\Xi=4V$, so no constant solution with $\xi\neq0$ exists inside
   the cone.
7. The constrained stationarity condition is a cubic matrix equation, so every stationary direction has at most
   three distinct eigenvalues.
8. The equation is dilatation covariant, so solutions come in one-parameter families and no classical solution
   carries a scale.

## Five-Sentence Summary

1. The scalar equation is the parent's with $+\mu_{\Xi}\Xi$ and $+\mu_{s}(\operatorname{tr}\Xi)\mathbb 1$
   removed, so every non-derivative term is cubic.
2. At $\Xi=0$ it linearises to $D^{2}\delta\Xi=0$ on all sixteen components, giving sixteen zero modes with no
   gap and no $15+1$ split.
3. The connection and fermion equations are the parent's, and the fermion mass matrix vanishes at the symmetric
   point.
4. Homogeneity of the quartic forbids any constant solution with $\xi\neq0$ inside the cone, so the tree has no
   condensate, and the constrained stationarity condition is a cubic matrix equation admitting at most three
   distinct eigenvalues per direction.
5. The equation is dilatation covariant, so its solutions form a one-parameter family and the amplitude must
   come from the loop.

## One-Sentence Version

Two deleted quadratics leave a scalar equation whose every non-derivative term is cubic, so it linearises to a
free massless equation on all sixteen components, has no constant solution inside the cone, and admits no
preferred scale.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $D_{\imath}$ | the gauge-covariant derivative on the adjoint, $[\cdot]$ for $\Xi$ |
| $D^{2}$ | $D_{\imath}D_{\imath}$ |
| $H(\bar\Xi)$ | the Hessian of $V$ at the background, the fluctuation mass matrix |
| $\chi_{a}$ | the fifteen traceless coefficients, $\operatorname{tr}\Xi^{2}=\tfrac12\chi^{2}+\tfrac14 s^{2}$ |
| $s$ | $\operatorname{tr}\Xi$ |
| $J_{\jmath}$ | the total current, fermion plus scalar |

## What This Article Does Not Do

It does not re-derive the variation, which is the scalar-matrix article's. It does not solve the equations or
give the spectrum, which the solutions article does. It does not compute the fluctuation determinants, which
the chain and coefficient articles do. It does not assert a dilaton mass.

## Further Reading

- [The Solutions of the Massless-Scalar Case](the-solutions-of-the-massless-scalar-case.html). The spectrum, the flat directions and the zero-mode problem.
- [The Density and the Action of the Massless-Scalar Case](the-density-and-the-action-of-the-massless-scalar-case.html). The action this equation varies.
- [The Lagrangian and the Scalar Matrix: One Field, One Commutator, Four Quartics](the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.html). The variation and the parent's equation.
- [The Machinery Under the Primordial Action](the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html). The trace, the curvature and the one-loop determinant.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
