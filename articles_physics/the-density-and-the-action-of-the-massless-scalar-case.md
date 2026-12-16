# __The Density and the Action of the Massless-Scalar Case: The Nine-Row Display at $\mu_{\Xi}=\mu_{s}=0$__

----> <a href="../articles_physics_simplified/the-density-and-the-action-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What is the gauge-invariant integrand that the nine rows spell, and what does the functional
built from it conserve that the parent's does not?

**The answer.**

$$
\boxed{\;\mathcal L=\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}\big|_{\imath_{\Xi}=\imath_{s}=0}
+\mathcal L_{1/2\otimes0}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}},
\quad\text{and the action is invariant under dilatations.}\;}
$$

**The two statements.** The first is an assembly: the parent's eleven rows with two quadratic terms removed, and
every other character unchanged. The second is a property of the assembled object: because every coefficient
that survives is dimensionless, the action is invariant under a transformation that rescales the coordinates and
the fields, and $\mathrm{SU}(4)$ does not contain that transformation. The assembly is bookkeeping; the
invariance is the reason the category exists.

**The scope.** Above $M_{\mathrm{VR}}$ only, with the group $\mathrm{SU}(4)$ and the vacuum $\Xi=0$. The action
is the classical object; no loop term is included, and the one-loop potential is a separate article's.

**Position.** The assembly article of *Biquaternion Universe Primordial Model Massless-Scalar*. It writes the
nine rows as one object and reads the potential off it; it does not re-derive the parent's density, which its
sections cite row by row.

## The Expression

$$
\begin{aligned}
\mathcal L_{\imath_{\Xi}=\imath_{s}=0}={}&-\tfrac14\operatorname{tr}F_{\imath\jmath}F_{\imath\jmath}
+\bar\xi\,\mathbf{D}\xi
+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{2}\\
&-\lambda_{1}\operatorname{tr}\Xi^{4}-\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
-\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
-\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}\\
&+y\,\bar\xi\,\Xi_{0}\,\xi+y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi+\text{h.c.}
+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}},
\end{aligned}
$$

with $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_{4}[A_{\imath},A_{\jmath}]$,
$D_{\imath}=\partial_{\imath}-ig_{4}A_{\imath}$ on the adjoint and on the quartet,
$\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, and
$\mathcal L_{\mathrm{gf}}=-\tfrac{1}{2\zeta}\operatorname{tr}(\partial_{\imath}A_{\imath})^{2}$ with its ghost pair
and $\mathcal L_{\theta_{4}}=\theta_{4}\,\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\operatorname{tr}F_{\imath\jmath}F_{\rho\sigma}$.

**The one-line difference from the parent.** The parent's $\mathcal L_{0}$ begins with
$-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}(\operatorname{tr}\Xi)^{2}$; the case's begins with the first
quartic. Every other character of the expression is identical, including the signs of the quartics, the
contractions in the Yukawa rows and the normalisation of the kinetic terms.

**What is deliberately not written.** No bare fermion mass, no cubic, no fifth quartic, and no traceless
constraint. The four absences are the parent's and are not introduced here; the constraint is refused because
the trace is a field.

## The Scalar Potential and the Four Reference Values

The potential is minus the scalar part of the density:

$$
V_{0}(\Xi)=\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

Every term is homogeneous of degree four. On a normalised direction $\Xi=\xi\mathsf U_{\mathrm{dir}}$ with
$\operatorname{tr}\mathsf U_{\mathrm{dir}}^{2}=1$,

$$
V_{0}=\xi^{4}f(\mathsf U_{\mathrm{dir}}),\qquad
f(\mathsf U_{\mathrm{dir}})=\lambda_{1}\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}+\lambda_{2}
+\lambda_{3}\bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)^{2}
+\lambda_{4}\bigl(\operatorname{tr}\mathsf U_{\mathrm{dir}}\bigr)^{4},
$$

and the four reference directions give the values the category uses everywhere:

| direction | $\mathsf U_{\mathrm{dir}}$ | $\operatorname{tr}\mathsf U_{\mathrm{dir}}$ | $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}$ | $f(\mathsf U_{\mathrm{dir}})$ |
| --- | --- | --- | --- | --- |
| $D$ | $\operatorname{diag}(-3,1,1,1)/\sqrt{12}$ | $0$ | $7/12$ | $7\lambda_{1}/12+\lambda_{2}$ |
| even split $E$ | $\operatorname{diag}(1,1,-1,-1)/2$ | $0$ | $1/4$ | $\lambda_{1}/4+\lambda_{2}$ |
| identity $I$ | $\tfrac12\mathbb 1$ | $2$ | $1/4$ | $\lambda_{1}/4+\lambda_{2}+4\lambda_{3}+16\lambda_{4}$ |
| rank one $P$ | $\operatorname{diag}(1,0,0,0)$ | $1$ | $1$ | $\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}$ |

The differences are worth printing because they are what the direction rule reads:

$$
f_{D}-f_{E}=\frac{\lambda_{1}}{3},\qquad
f_{I}-f_{E}=4\lambda_{3}+16\lambda_{4},\qquad
f_{P}-f_{E}=\frac{3\lambda_{1}}{4}+\lambda_{3}+\lambda_{4}.
$$

**The identity, written in $\rho$.** Along $\Xi=\tfrac12\rho\mathbb 1$ the potential is

$$
V_{0}=\frac{\rho^{4}}{4}\bigl(\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}\bigr),
$$

so the identity direction is stationary away from the origin exactly when
$\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}=0$. When the bracket is zero the whole ray is flat, and
when it is positive the quartic alone fixes the amplitude at zero. This is the one reference direction at which
the trace channel is a genuine competitor, and the condition is stated wherever the direction rule is used.

**The bound, for orientation.** On the traceless hyperplane $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,\tfrac{7}{12}]$
with the ends at $E$ and $D$, so $f_{D}\ge f_{E}$ for $\lambda_{1}\ge0$ and the ordering reverses for
$\lambda_{1}<0$. On the full sixteen the trace adds $\lambda_{3}t^{2}+\lambda_{4}t^{4}$ with $t=\operatorname{tr}\mathsf U_{\mathrm{dir}}\in[-2,2]$,
which is what lifts the identity and the rank-one direction above the traceless pair when $\lambda_{3},\lambda_{4}>0$.

## The Block Ledger

| block | rows | constants | at $\mu_{\Xi}=\mu_{s}=0$ |
| --- | --- | --- | --- |
| gauge | $1$ | $g_{4}$ | unchanged |
| fermion | $2$ | $g_{4}$ | unchanged |
| scalar kinetic | $3$ | $g_{4}$ | unchanged |
| scalar potential | $6$–$9$ | $\lambda_{1},\dots,\lambda_{4}$ | the four quartics |
| Yukawa | $10$, $11$ | $y$, $y'$ | unchanged |
| gauge fixing and ghosts | outside the count | $\zeta$ | unchanged |
| topological | no row | $\theta_{4}$ | unchanged |

Nine written rows, seven interaction types, eight constants $8=1+4+3$, three blocks, and the ledger
$13=8+5$. The count of structures stays nineteen: the two deleted rows are still things the group can write.

**Signs.** The density's quartics carry minus signs and the potential's carry plus; the Yukawa rows carry
$+\text{h.c.}$; the kinetic terms are normalised with the factors the parent uses. None of these signs is a
choice of the case, and none moves under the deletions.

## The Dilatation

**The dimensions.** The classical action is a four-dimensional integral of a density of dimension four, and
every field has its canonical dimension:

| object | dimension | under $\omega$ |
| --- | --- | --- |
| $x_{\imath}$ | $-1$ | $x\mapsto e^{-\omega}x$ |
| $A_{\imath}$ | $1$ | $A_{\imath}\mapsto e^{\omega}A_{\imath}$ |
| $\xi$ | $3/2$ | $\xi\mapsto e^{3\omega/2}\xi$ |
| $\Xi$ | $1$ | $\Xi\mapsto e^{\omega}\Xi$ |
| $\partial_{\imath}$ | $1$ | $\partial_{\imath}\mapsto e^{\omega}\partial_{\imath}$ |
| $g_{4}$, $\lambda_{i}$, $y$, $y'$ | $0$ | invariant |

**The statement.** The action is invariant under

$$
x\mapsto e^{-\omega}x,\qquad
\Xi(x)\mapsto e^{\omega}\Xi(e^{\omega}x),\qquad
\xi(x)\mapsto e^{3\omega/2}\xi(e^{\omega}x),\qquad
A_{\imath}(x)\mapsto e^{\omega}A_{\imath}(e^{\omega}x),
$$

for constant $\omega$. The proof is the table: every term has dimension four, every coefficient has dimension
zero, and the measure and the derivatives scale by opposite factors. No term is improved, no total derivative
is added, and no anomaly is invoked — this is the classical statement.

**The current.** The Noether current of the dilatation is $J^{D}_{\imath}=x_{\jmath}\Theta_{\imath\jmath}$ up to the usual
improvement of the stress tensor, and its conservation is the classical Ward identity
$\partial_{\imath}J^{D}_{\imath}=0$. The article prints the current's form and does not compute the improvement
coefficients; the gauge-identity article states the one-loop anomaly.

**Why it is accidental.** $\mathrm{SU}(4)$ has no scale generator. The invariance exists because the two
coefficients that would have carried dimension two were set to zero; a nonzero $\mu_{\Xi}$ or $\mu_{s}$ breaks
it explicitly, and the breaking is proportional to the coefficient. The symmetry is therefore a property of the
*case* and not of the model's group, and a reader who looks for it in the algebra will not find it.

**What the invariance does not say.** It does not say that the quantum theory is scale invariant. It says that
the classical theory has no scale, which is precisely what makes the quantum scale a generated quantity rather
than an input one. The distinction is the subject of *What the Coefficient Is For*.

## What the Quartic Does and Does Not Do

**It stabilises.** Away from the origin the quartic grows as $\xi^{4}$ in every direction inside the
boundedness cone, so the potential is bounded below and the sixteen are confined to a compact region at any
finite energy. Masslessness at the origin is not flatness at infinity.

**It does not choose a scale.** A homogeneous quartic has no dimensionful parameter, so its stationary points
are either the origin or, on the boundary of the cone, whole rays. In the interior of the cone the only
stationary point is $\Xi=0$, and at that point the potential is scale invariant — every $\xi$ is equivalent
because there is no $\xi$ to compare with.

**It does not choose a direction, except on the cone's boundary.** Inside the cone $\mathsf U_{\mathrm{dir}}$ is selected only if
$f$ is degenerate on the sphere, which requires a relation among the four quartics. On the boundary $f$ has
zeros and the degenerate family appears. The generic situation is therefore no direction and no scale, which is
the case's starting point.

**The four ray inequalities.** Boundedness requires

$$
\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}\ge0,\qquad
\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}\ge0,
$$

and on the two-quartic slice $\lambda_{1}+\lambda_{2}\ge0$, $\lambda_{1}+4\lambda_{2}\ge0$. These are necessary
conditions at the reference directions; the sufficient condition is a copositivity property of the quartic form
on the sixteen-dimensional cone, which this article states as the object to be analysed and does not claim to
settle by four inequalities.

## Checks

1. Every term of the density has dimension four, and every coefficient has dimension zero.
2. The four reference values reproduce $f(D)-f(E)=\lambda_{1}/3$, $f(I)-f(E)=4\lambda_{3}+16\lambda_{4}$ and
   $f(P)-f(E)=3\lambda_{1}/4+\lambda_{3}+\lambda_{4}$.
3. At $\lambda_{3}=\lambda_{4}=0$ the identity value collapses to $f(E)$, as it must: without the trace
   quartics the identity is indistinguishable from the even split.
4. The identity ray is stationary iff $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}=0$.
5. The nine rows, seven types, eight constants and three blocks are the counts *Origin* fixed, and the ledger is
   $13=8+5$.
6. The action is invariant under the dilatation with the dimensions of the table, term by term.
7. The action is not the massless-traceless action (row $5$ present), not the no-potential action (rows $4$–$9$
   absent), and not the broken-phase action.

## Five-Sentence Summary

1. The case's density is the parent's eleven rows with $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$ and
   $-\mu_{s}(\operatorname{tr}\Xi)^{2}$ removed, and nothing else changed.
2. The potential is the four quartics alone, homogeneous of degree four, with the four reference values
   $7\lambda_{1}/12+\lambda_{2}$, $\lambda_{1}/4+\lambda_{2}$, $\lambda_{1}/4+\lambda_{2}+4\lambda_{3}+16\lambda_{4}$
   and $\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}$.
3. The identity ray is stationary exactly when $\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}=0$, and
   otherwise the quartic fixes the amplitude at zero.
4. Every coefficient is dimensionless, so the action is invariant under the dilatation
   $x\mapsto e^{-\omega}x$, $\Xi\mapsto e^{\omega}\Xi$, $\xi\mapsto e^{3\omega/2}\xi$,
   $A_{\imath}\mapsto e^{\omega}A_{\imath}$.
5. The invariance is accidental — two coefficient deletions buy it — and it is classical: the quantum scale is
   what the one-loop potential must generate.

## One-Sentence Version

Nine rows, all of dimension four and all with dimensionless coefficients, spell an action that $\mathrm{SU}(4)$
does not make scale invariant and two deletions do, whose quartic stabilises the sixteen and chooses neither a
scale nor, generically, a direction.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal L_{1}$, $\mathcal L_{1/2}$, $\mathcal L_{0}$ | gauge, fermion and scalar blocks |
| $\mathcal L_{\mathrm{gf}}$, $\mathcal L_{\mathrm{gh}}$ | gauge fixing and ghosts |
| $\mathcal L_{\theta_{4}}$ | the topological angle's term |
| $\Xi_{0}$ | $\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ |
| $f(\mathsf U_{\mathrm{dir}})$ | the quartic shape on the unit sphere |
| $\omega$ | the dilatation parameter |

## What This Article Does Not Do

It does not re-derive the parent's density, the variation or the boundedness cone. It does not compute the
one-loop potential or the anomaly coefficient; the effective-theory and gauge-identity articles do. It does not
take the vacuum. It does not present the four ray inequalities as the cone.

## Further Reading

- [The Fields and Admissible Terms of the Massless-Scalar Case](the-fields-and-admissible-terms-of-the-massless-scalar-case.html). The roster and the nine rows.
- The Field Equation of the Massless-Scalar Case — the variation of this action, to follow.
- The Solutions of the Massless-Scalar Case — the spectrum and the flat directions, to follow.
- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The parent's eleven rows.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
