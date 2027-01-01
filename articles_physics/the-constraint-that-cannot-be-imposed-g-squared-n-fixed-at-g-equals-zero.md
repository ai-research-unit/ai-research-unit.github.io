# __The Constraint That Cannot Be Imposed: $g^2N$ Fixed at $g=0$__

----> <a href="../articles_physics_simplified/the-constraint-that-cannot-be-imposed-g-squared-n-fixed-at-g-equals-zero_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The mean-field corner is taken at fixed $g^{2}N$: the coupling shrinks as the number of colours
grows, so the product stays finite and planarity survives. In the free layer the coupling is zero. What happens to a
constraint when the quantity it holds fixed is zero for every value of the variable it is supposed to control?

**The claim.** With every coupling zero the product $g^{2}N$ is zero for every $N$, so the constraint cannot be
imposed and the limit degenerates into a limit of the content. The corner keeps its variable $1/N=0.333$ and loses
the mechanism that once made it small.

**The answer.**

$$
\boxed{\;g^{2}N=\lambda\ \text{fixed};\qquad g=0\ \Longrightarrow\ \lambda=0\ \text{for every}\ N;
\qquad \text{the constraint is vacuous}.\;}
$$

**The four parts.** (1) The corner is $1/N\to0$; the coordinate is the inverse colour number, and in the strong
sector it is tied to the coupling by the planarity constraint. (2) The term it deletes is the quantum potential,
$-\tfrac{1}{8\pi^{2}m}\nabla^{2}\sqrt{\rho}/\sqrt{\rho}$ in the polar form of the free density, which vanishes
in the mean field; the weight it would need in order to delete anything else, $g^{2}N$, is zero. (3) The number it
prints is $0.333$ for $1/N$ at $N=3$, and $0$ for the coupling; the product is $0$. (4) What it refuses is a
topological expansion: with no vertex there is nothing to draw at any order.

**Standing.** The layer's colour is a multiplicity of three on each quark field and multiplies no vertex. The strong
sector's constraint is stated in [the planar-limit
article](../articles_physics/the-planar-limit-and-the-two-small-parameters-at-n-equals-three.html) and its counting in [the
$\alpha_s/\pi$ article](../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html);
this article is the free layer's version, and it is a statement about a degenerate constraint.

## Origin of the Model

The mean-field corner is not a limit of a theory; it is a limit of a theory's *diagrammatic expansion*, and the
expansion has to exist first.

**The double-line notation.** In a gauge theory with $N$ colours, a gluon line carries a pair of colour indices
$(i,\bar j)$, and a diagram becomes a ribbon graph. The ribbon graph can be drawn on a surface of genus $h$; the
weight of the diagram is

$$
N^{2-2h}\,\lambda^{V},\qquad \lambda=g^{2}N,
$$

where $V$ is the number of vertices and $h$ the genus of the surface the ribbon graph is drawn on. The vertex power
is schematic — what matters is that every vertex carries at least one factor of $\lambda$ — while the genus enters
exactly, as the factor $N^{-2h}$. The sum over diagrams organises into a topological expansion in $1/N$.

**The constraint.** Holding $g^{2}N=\lambda$ fixed while $N\to\infty$ keeps the vertex weight finite and suppresses
every non-planar diagram by $N^{-2h}$. Planarity is therefore not an assumption; it is the leading term of a
controlled expansion. That is the whole content of 't Hooft's observation.

**The free layer.** Set $g=0$. The product $g^{2}N$ is zero for every $N$, so there is no $\lambda$ to hold fixed,
and the weight $N^{2-2h}\lambda^{V}$ is zero for every diagram with $V\ge1$. The only surviving diagram is the one
with no vertex, which is the Gaussian determinant. The topological expansion has one term, and the constraint that
was supposed to organise it has nothing to organise.

**The degeneration.** The limit $N\to\infty$ at $\lambda=0$ is the same theory for every $N$: a multiplicity that
multiplies nothing. The limit is therefore a limit of the content — three colours to many — and not a limit of a
coupling. That is the article's title in one sentence.

**The one term it does delete.** A corner with nothing to delete would not be a corner. The free density's polar form
carries one term that the mean field removes,

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\nabla^{2}\sqrt{\rho}}{\sqrt{\rho}},
$$

the quantum potential of the scalar $h$. Its sign is the one the guidance equation carries in [the
trajectory article](../articles_physics/the-force-free-trajectory-the-guidance-equation-with-no-connection.html). It
measures the curvature of the amplitude, and the amplitude's fluctuation about the mean field is $O(N^{-1/2})$, so
$\digamma_{\mathrm{qnt}}$ is suppressed by the same counting and vanishes in the mean-field limit. So the corner's deletion is real: it is $\digamma_{\mathrm{qnt}}$, and it
is the only term the corner can be said to delete. Everything else the strong sector's corner deletes — the
non-planar diagrams, the $1/N^{2}$ weights, the topological series — was never there.

## From the Element to the Fluid Equations

The fluid equations are where the $1/N$ expansion is usually read off, and here the reading is immediate.

**The usual reading.** In the strong sector the colour-singlet four-point function has a $1/N$ series, and each term
is a class of diagrams. The leading term is planar; the next is non-planar; the series' convergence is asymptotic.

**The free reading.** The four-point function is a product of two two-point functions by Wick's theorem, and the
product is exact at finite $N$. There is no series: the coefficient of $1/N^{2}$ is zero because there is no
diagram at that order, and the coefficient of $1/N^{0}$ is the whole answer.

**The fluid limit.** The free layer's fluid equations are the moments of the collisionless Boltzmann equation; there
is no collision term, because a collision is a vertex. The $1/N$ expansion of a fluid with no collisions is the
expansion of a product, and a product has no expansion.

**What the two readings share.** The *variable*: $1/N$. The free layer computes it, $0.333$, and the strong sector
computes it, $0.333$. The *mechanism* is what differs: the strong sector's is a constraint on a coupling, and the
free layer's is a statement about content.

## The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy

The informational sector counts, and the count is where the degeneration is visible as a number.

**The count.** At $N=3$ the variable is $1/N=0.333$. The strong sector reads this as the size of the first
non-planar correction; the free layer reads it as the number of colours' reciprocal, a fact about content.

**What the count is not.** It is not a truncation parameter, because there is no series to truncate. It is not an
error bar, because there is no diagrammatic error. The number is a ratio of two integers, and it would be the same
if the theory had no expansion at all — which it does.

**The comparison the article wants.** The strong sector's $0.333$ is the distance to the planar limit. The free
layer's $0.333$ is the distance to nothing. The same numeral, two different objects: one is a correction's size, the
other is a content's reciprocal. [The informational-sector
article](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html)
makes the second statement; this one makes the contrast.

**The edge.** A corner's discarded piece must be a term or a correction. Here the discarded piece is neither: it is
a mechanism, and the mechanism is absent from the theory rather than small in it. That failure marks the corner's
edge, and the plan's verdict on it is the fourth article's subject.

## The Particular Cases

The particular cases are the values of $N$, and the layer has three of them.

**The quarks.** $N_c=3$, so $1/N=0.333$. The number is exact and has no error.

**The leptons.** A colourless carrier has one colour copy, so $N=1$ and $1/N=1$: the mean-field variable is at its maximum, and the "corner" is not even
approached. The leptons are the layer's demonstration that $1/N$ is content and not a coupling, because a coupling
could be turned up.

**The formal limit.** $N\to\infty$ at fixed content is not a theory; it is a statement about a symbol. The article
uses the phrase "mean-field corner" with that caveat: the layer has the coordinate and not the corner.

**The comparison with the display.** In the display $N_c=3$ is also content, but the display has vertices, so the
planar limit is a limit of its expansion. The free layer has the same $N_c$ and no expansion, and the difference is
the whole of the article.

## The Field Equation

The polar form of the field equation is where the quantum potential appears, and it is also where the mean field's
meaning is clearest.

**The polar substitution.** Write $\tilde{Ξ}=\sqrt{\rho}\,e^{2\pi iS}$. The free equation becomes two real ones: the
continuity equation and the Hamilton–Jacobi equation

$$
\partial_tS+\frac{(\nabla S)^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0 .
$$

**The mean field.** $\digamma_{\mathrm{qnt}}$ is the only term carrying the factor $1/(2\pi)^{2}$, and it vanishes when $\rho$ is smooth on
the scale $1/(2\pi p)$. The large-$N$ reading is the same statement: the collective field's fluctuation about its mean is
$O(N^{-1/2})$, $\digamma_{\mathrm{qnt}}$ is built from that fluctuation's derivatives, and the term disappears in the limit.

**What the equation becomes.** Without $\digamma_{\mathrm{qnt}}$ the equation is the classical Hamilton–Jacobi equation and the
fluid is the classical one. The corner's deletion is visible as the disappearance of one term from one equation, and
the rest of the equation is untouched.

**What the corner refuses.** A back-reaction of the quantum potential on the mean field. $\digamma_{\mathrm{qnt}}$ is a
correction to the potential, not a source: it does not appear in the continuity equation, so it cannot change the
flow's divergence. The refusal is structural.

## Neighbouring Objects

The neighbour is the master field, and its absence is the sharpest way to see what the corner has lost.

**The master field.** In the strong sector the large-$N$ limit is a classical limit of a *different* theory: the
colour-singlet sector is described by a single master matrix $M$, and the quantum average of any singlet is its value
on $M$ at leading order. The object exists because the diagrammatic expansion organises into a saddle of an effective
action for $M$ — a collective field whose equation of motion is a gap equation.

**What the free layer has instead.** With no vertex there is no collective field to integrate in, no gap equation to
solve, and no saddle to sit on. The master field of the free layer is the field itself: the singlet average is the
Wick pairing, which is a two-point function and not the solution of any equation. A reader who expects a gap equation
will find an identity, and the identity is [the next article's](../articles_physics/wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram.html)
subject.

**The two things $N$ can be.** There is a difference between a theory with a *parameter* $N$ and a theory with an
*expansion* in $1/N$, and the corner's failure is the collapse of the first onto the second:

| reading of $N$ | where it lives | what varies with it |
|---|---|---|
| a parameter of the algebra | the colour index's range | the matrix sizes, $N^{2}-1$ generators |
| a coordinate of a corner | the ratio of a correction to a leading term | the weight of a diagram |

At $N=3$ the first reading gives $8$ generators and $9$ matrix entries; the second gives $1/3$ as the relative weight
of a non-planar diagram. In the free layer the second reading has nothing to weigh, because the diagram it would
weigh has weight $\lambda^{V}=0$.

**The algebraic shadow of the corner.** The one place the ratio survives is the counting of independent components:
the adjoint has $N^{2}-1=8$ entries and the singlet $1$, and $8/9$ of the matrix's entries are not colour neutral.
That ratio is content and not a correction, and it does not tend anywhere as $N\to\infty$ — it tends to $1$, which is
the statement that colour becomes classical.

**What the neighbour refuses.** A large-$N$ limit of a *layer*. A limit of a theory's content is a limit of the
content's bookkeeping, and bookkeeping has no saddle. That is why the article can state the corner's coordinate and
deny the corner in one breath: the number is a ratio of matrix sizes, and no matrix in the layer is being summed
over.

## Checks

1. The product. $g^{2}N=0\times3=0$; the constraint $\lambda=\text{const}$ is satisfied by every $N$ at $\lambda=0$.
2. The variable. $1/N=1/3=0.333$.
3. The strong sector's suppression. A non-planar diagram is suppressed by $1/N^{2}=0.111$ relative to the planar
   one.
4. The free layer's suppression. The same ratio is $0$, because the diagram does not exist.
5. The vertex weight. $N^{2-2h}\lambda^{V}$ with $g=0$, so $\lambda=0$, is zero for every $h$, every $N$ and every $V\ge1$.
6. The content. Three colours per quark field; six quark fields $\times3=18$ one-colour copies, and no vertex multiplies them.

## Summary

The mean-field corner is a constraint on a coupling: $g^{2}N$ fixed while $N$ grows. In the free layer the coupling
is zero, so the product is zero for every $N$ and the constraint imposes nothing.

What remains is the variable, $1/N=0.333$, which is a statement about content and not about a truncation. The corner
keeps the number and loses the mechanism.

That is the degeneration the article records: a limit of the content where the display has a limit of the expansion.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | the number of colours, $3$ |
| $g$ | the gauge coupling, zero here |
| $\lambda$ | $g^{2}N$, the 't Hooft coupling |
| $h$ | the genus of the ribbon graph |
| $V$ | the number of vertices |
| $1/N$ | the corner's coordinate, $0.333$ |

## Further Reading

- [The Planar Limit and the Two Small Parameters at $N=3$](../articles_physics/the-planar-limit-and-the-two-small-parameters-at-n-equals-three.html). The constraint in its own setting.
- [Wick's Theorem Is the Master Field: Factorisation at Large $N$ Without a Diagram](../articles_physics/wick-s-theorem-is-the-master-field-factorisation-at-large-n-without-a-diagram.html). What survives of the expansion.
- [What the Counting Counts: When There Is Nothing to Count](../articles_physics/what-the-counting-counts-when-there-is-nothing-to-count-one-third-and-no-diagrams.html). The variable without the mechanism.
- [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). The content count.
- [Asymptotic But Not Convergent: Why $\alpha_s/\pi$ Is a Weight and Not a Remainder](../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html). The expansion the free layer lacks.
- [The Planar Limit and the Two Small Parameters at $N=3$](../articles_physics/the-planar-limit-and-the-two-small-parameters-at-n-equals-three.html). The weight $N^{2-2h}$ in its natural habitat.
