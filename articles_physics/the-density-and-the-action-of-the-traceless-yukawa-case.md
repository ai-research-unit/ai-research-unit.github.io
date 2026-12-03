# __The Density and the Action of the Traceless-Yukawa Case: The Full $\mathrm{SU}(4)$ Display and the Deleted Trace Structure__

----> <a href="../articles_physics_simplified/the-density-and-the-action-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The case keeps ten rows and deletes one. What is the density those ten rows write, and what does the surviving Yukawa row do to the scalar it couples to?

**The answer.**

$$
\boxed{\;\mathcal L_{y'=0}=\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}\bigl(\text{unchanged}\bigr)+y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}} .\;}
$$

**The one change inside the expression.** The gauge sector is the parent's, the scalar potential is the parent's, the auxiliary rows are the parent's. The Yukawa block loses its second row, and the surviving row couples the fermion pair to the projector $\Xi_{0}$ and not to the matrix $\Xi$. That is the whole difference, and it is one term.

**Position.** The third article of *Biquaternion Universe Particle Primordial Model Traceless-Yukawa*. It writes the action once and compares it row by row with [the parent's display](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). It does not re-derive the rows; it places them.

## The Action Written Once

$$
\begin{aligned}
\mathcal L_{y'=0}={}&-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}\\
&+\sum_{f=1}^{8}\bar\xi_{f}\Bigl(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\Bigr)\xi_{f}\\
&+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi)\\
&+y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.}\\
&-\frac{1}{2\zeta}\sum_{a}\bigl(\partial_{\imath}A_{a,\imath}\bigr)^{2}
-\sum_{a}\partial_{\imath}\bar c_{a}D_{\imath}c_{a}
+\theta_{4}\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda},
\end{aligned}
$$

with

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^{2}+\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
+\lambda_{1}\operatorname{tr}\Xi^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
+\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}
+\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4},
$$

and

$$
F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}-ig_{4}\sum_{b,c}f_{abc}A_{b,\imath}A_{c,\jmath},
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}[t_{a},\Xi].
$$

**What is not in the expression.** No term $y'(\operatorname{tr}\Xi)\bar\xi\xi$. No bare fermion mass. No vector mass. No cubic or linear scalar term. The list of absences is the parent's, with one addition: the trace contraction of the Yukawa block.

## Row by Row

| row | term | at $y'=0$ | change |
| --- | --- | --- | --- |
| $1$ | $-\tfrac14F^{2}$ | kept, $g_{4}\neq0$ | none |
| $2$ | fermion kinetic | kept, $D_{\imath}$ with $g_{4}$ | none |
| $3$ | scalar kinetic | kept, $D_{\imath}$ with $g_{4}$ | none |
| $4$ | $\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | kept | none |
| $5$ | $\mu_{s}(\operatorname{tr}\Xi)^{2}$ | kept | none |
| $6$ | $\lambda_{1}\operatorname{tr}\Xi^{4}$ | kept | none |
| $7$ | $\lambda_{2}(\operatorname{tr}\Xi^{2})^{2}$ | kept | none |
| $8$ | $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ | kept | none |
| $9$ | $\lambda_{4}(\operatorname{tr}\Xi)^{4}$ | kept | none |
| $10$ | $y\,\bar\xi\Xi_{0}\xi$ | kept | none |
| $11$ | $y'(\operatorname{tr}\Xi)\bar\xi\xi$ | deleted | the case's only change |
| gf | fixing with $\zeta$ | kept | none |
| gh | ghost pair | kept | none |
| top | $\theta_{4}$ | kept, no row | none |

**The row count is ten, and the term count is four.** Rows $1$, $2$ and $3$ carry a coefficient of $1$ and are one term each because their carriers are one field each; rows $4$ to $9$ are the potential's six monomials inside the scalar term; row $10$ is the Yukawa term. Written by carrier:

$$
\mathcal L_{y'=0}=15\,\mathcal L_{\mathrm{conn}}+16\,\mathcal L_{\mathrm{Weyl}}+\mathcal L_{\Xi}+\mathcal L_{Y}
+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\mathcal L_{\theta_{4}} .
$$

The fifteen counts adjoint labels and the sixteen counts states of $\mathbf4\oplus\bar{\mathbf4}$. The two numbers count different things, and their difference is the helicity doubling.

**Why the multiplicities are legitimate here.** In the parent, the fifteen connections are distinguishable because the commutator couples them, and the eight Weyl fields are distinguishable because the covariant derivative couples them to the connection. Neither coupling is removed by the case: $g_{4}\neq0$, so the curvature keeps its commutator and both covariant derivatives keep their connections. The multiplicities are therefore not a collapse of the interactions; they are the standard way of writing a kinetic term for a field with labels. The case writes them the same way the parent does.

## The Yukawa Term and the Projector

The surviving row is

$$
\mathcal L_{10}=y\,\bar\xi\,\Xi_{0}\,\xi+\text{h.c.},
\qquad
\Xi_{0}=\Xi-\tfrac14\bigl(\operatorname{tr}\Xi\bigr)\mathbb 1 .
$$

**The projector removes one direction and keeps fifteen.** $\Xi$ has sixteen real components. The trace is one real number, and subtracting $\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ removes it from the diagonal. The result is Hermitian and traceless, with fifteen real components. Row $10$ couples the fermion pair to those fifteen and to nothing else.

**The exact identity.** From the definition,

$$
y\,\bar\xi\,\Xi_{0}\,\xi
=y\,\bar\xi\,\Xi\,\xi-\frac{y}{4}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\,\xi .
$$

The identity is the cleanest statement of what the case does. Row $10$ is the matrix coupling minus a quarter of the trace coupling. The parent writes both pieces as separate rows; the case writes the difference as one row and deletes the other. The tie $y'=\tfrac14y$ is the value at which the difference becomes the matrix coupling alone, and that is why the tie and the case agree at $\tau=0$ and differ elsewhere.

**The trace direction is fermion-blind.** Shift the scalar by a multiple of the identity, $\Xi\to\Xi+c\,\mathbb 1$. The projector is unchanged, so row $10$ is unchanged. The trace direction therefore carries no fermion coupling at all: not a small one, not a cancelled one, none. This is a statement about the action, and it holds at every value of $y$.

**What the trace direction still does.** It has a kinetic term, a mass $\mu_{\Xi}+4\mu_{s}$ and quartic self-interactions through $\lambda_{3}$ and $\lambda_{4}$. It couples to the fermions not at all. The case does not delete the trace direction; it deletes its Yukawa contraction.

## The Gauge Sector Is Untouched

The case keeps $g_{4}\neq0$, so every gauge structure of the parent is present.

**The curvature.** $F_{a,\imath\jmath}$ keeps the commutator $f_{abc}A_{b}A_{c}$. The eighty nonzero structure constants are all there.

**The covariant derivatives.** $D_{\imath}\xi$ and $D_{\imath}\Xi$ keep their connections. The fermion current and the scalar current both exist, so the connection equation is sourced.

**The interaction types.** The five types that carry a connection, $AAA$, $AAAA$, $\bar\xi A\xi$, $A\Xi\Xi$ and $AA\Xi\Xi$, are all present. The quartic is present. The Yukawa type is present through row $10$.

**The auxiliary sector.** Fifteen connections need a gauge slice, so the fixing with $\zeta$ stays. The Faddeev–Popov determinant depends on the connection, so the ghost pair stays. The angle $\theta_{4}$ multiplies a total derivative and no row.

**The anomaly.** The fermion content is the parent's, vector-like, and the cubic anomaly cancels. Deleting a Yukawa row changes no representation.

## The Scalar Potential Unchanged

The potential has two mass parameters and four quartics, and the case changes none of them.

**The split.** Write $\Xi=\Xi_{0}+\tfrac14(\operatorname{tr}\Xi)\mathbb 1$. The quadratic part separates:

$$
V_{2}=\mu_{\Xi}\operatorname{tr}\Xi_{0}^{2}+\bigl(\mu_{\Xi}+4\mu_{s}\bigr)\bigl(\tfrac14\operatorname{tr}\Xi\bigr)^{2}\cdot 4 .
$$

In terms of the trace coordinate, the fifteen traceless modes have mass $\mu_{\Xi}$ and the trace mode has mass $\mu_{\Xi}+4\mu_{s}$. The four is $\operatorname{tr}\mathbb 1$, and it comes from taking the trace of the quadratic form, not from a convention.

**The quartic part.** The four monomials $\operatorname{tr}\Xi^{4}$, $(\operatorname{tr}\Xi^{2})^{2}$, $(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{4}$ mix the trace and the traceless parts. The case keeps the mixing. It is the reason the trace component is not a closed sector once the quartic is present, and the reason the trace *direction* is the only closed reduction the model has.

**Why the potential matters to this case.** The potential decides where the scalar sits. The case's number is stated on the direction $D$. Whether the minimum lies on that direction is the potential's question, and [the trace-direction article](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html) answers it: the minimum does not lie on the traceless line. The action written here is what that article varies.

## The Fixing, the Ghosts and the Angle

**The fixing.** $-\frac{1}{2\zeta}\sum_{a}(\partial_{\imath}A_{a,\imath})^{2}$. It carries $\zeta$, which is not one of the ten constants: it selects a representative and no physical quantity depends on it.

**The ghosts.** $-\sum_{a}\partial_{\imath}\bar c_{a}D_{\imath}c_{a}$. The ghosts are fifteen, in the adjoint, and they are the parent's. They do not decouple, because the connection does not decouple.

**The angle.** $\theta_{4}$ multiplies the topological density and no row. Above $M_{\mathrm{VR}}$ every fermion is massless, so a chiral rotation shifts $\theta_{4}$ and changes no correlation function. The angle is removable at this stage, and the case inherits that.

## The Constants and the Counts

$$
8=\underbrace{1}_{g_{4}}+\underbrace{2}_{\mu_{\Xi},\,\mu_{s}}+\underbrace{4}_{\lambda_{1}\dots\lambda_{4}}+\underbrace{1}_{y} .
$$

The four blocks are the gauge block, the scalar-mass block, the quartic block and the Yukawa block. The Yukawa block keeps one complex coefficient, which the axial rotation reduces to one modulus.

**The model ledger.** $15=10+5\to9=8+1$. The parent's ten phase parameters are the eight above plus $\lvert y'\rvert$ and $\arg(y'/y)$. The parent's five doubling numbers are the Yukawa pair's broken-phase excess. The deletion removes two phase numbers and four doubling numbers. The phase count is eight, the ledger is nine, and the broken-phase count of the pair, $16-8=8$, is a third object.

**The term count.** Ten rows, four physical terms and two auxiliary structures. The four are the connection term, the Weyl term, the scalar term and the Yukawa term. The two auxiliary are the fixing and the ghost pair. The angle is a third auxiliary structure with no row.

## What the Action Is Not

**Not the force-free action.** $g_{4}\neq0$: the curvature keeps its commutator, both covariant derivatives keep their connections, and five interaction types survive.

**Not the free action.** The scalar potential, the quartic and the Yukawa are all present. The case has interactions, and it has a gauge sector.

**Not a truncation.** The action is the parent's with one row deleted, exactly. No term is dropped in an approximation, and no error bar is owed.

**Not the trace-Yukawa action.** That case deletes row $10$ and keeps row $11$, so its Yukawa term is $y'(\operatorname{tr}\Xi)\bar\xi\xi$ and its mass matrix is proportional to the identity.

**Not the tie.** The tie keeps both contractions through the coefficient relation $y'=\tfrac14y$. The case sets $y'$ to zero and keeps the projector.

**Not a different display.** The eleven row numbers, the five blocks, the coefficient-$1$ convention and the auxiliary rows are the parent's. A reader who knows the parent's action knows this one after one deletion.

## Checks

1. The action is the parent's with row $11$ deleted; no other term changes.
2. The row count is ten; the term count is four physical plus two auxiliary.
3. The multiplicities are $15$ for the connections and $16$ for the Weyl states; their difference is the helicity doubling.
4. $\Xi_{0}$ is Hermitian and traceless, with fifteen real components.
5. $y\bar\xi\Xi_{0}\xi=y\bar\xi\Xi\xi-\tfrac{y}{4}(\operatorname{tr}\Xi)\bar\xi\xi$.
6. A shift $\Xi\to\Xi+c\mathbb 1$ leaves row $10$ unchanged, so the trace direction is fermion-blind.
7. The gauge sector is unchanged: commutator, both covariant derivatives, the eighty brackets, the five connection types, the ghosts and the anomaly.
8. The potential is unchanged, and the trace mode has mass $\mu_{\Xi}+4\mu_{s}$.
9. The constants are $8=1+2+4+1$; the ledger is $9=8+1$; the three counts are not added.
10. $\zeta$ and $\theta_{4}$ are not among the eight, and $\theta_{4}$ multiplies no row.

## Summary

The action of the traceless-Yukawa case is the parent's display with row $11$ deleted. The gauge sector, the scalar potential, the fixing, the ghosts and the angle are unchanged; the Yukawa block keeps one row, which couples the fermion pair to the projector $\Xi_{0}$ and therefore to fifteen scalar directions and not to the trace. The identity $y\bar\xi\Xi_{0}\xi=y\bar\xi\Xi\xi-\tfrac{y}{4}(\operatorname{tr}\Xi)\bar\xi\xi$ is the case in one line. Ten rows, four physical terms and two auxiliary structures, eight constants, four blocks, and a ledger of nine stated on its own line. The trace direction is fermion-blind and still carries a kinetic term, a mass and quartic interactions.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal L_{1},\mathcal L_{1/2},\mathcal L_{0}$ | the gauge, fermion and scalar blocks, unchanged |
| $\mathcal L_{Y}$ | the surviving Yukawa term, $y\bar\xi\Xi_{0}\xi+\text{h.c.}$ |
| $F_{a,\imath\jmath}$ | the $\mathrm{SU}(4)$ curvature with its commutator |
| $D_{\imath}$ | the covariant derivative with $g_{4}\neq0$ |
| $\Xi_{0}$ | the traceless part, $\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ |
| $\mu_{\Xi},\mu_{s}$ | the two scalar masses; the trace mode has $\mu_{\Xi}+4\mu_{s}$ |
| $\lambda_{1},\dots,\lambda_{4}$ | the four quartic couplings |
| $\zeta$ | the gauge-fixing parameter |
| $\theta_{4}$ | the vacuum angle, a total derivative |

## Further Reading

- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The parent display this action deletes one row from.
- [The Fields and Admissible Terms of the Traceless-Yukawa Case](the-fields-and-admissible-terms-of-the-traceless-yukawa-case.html). The roster and the ten rows.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). The two structures and the three numbers.
- [The Trace Direction of the Condensate Above $M_{\mathrm{VR}}$](the-trace-direction-of-the-condensate-above-m-vr-kappa-and-why-the-factor-three-is-not-exact.html). What the potential does with the trace direction.
- [Biquaternion Universe Particle Primordial Model Traceless-Yukawa](../physics.html). The category.
