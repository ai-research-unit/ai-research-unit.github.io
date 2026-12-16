# __The Completeness of the Abelian List: Why No Other Dimension-Four Piece Exists__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-completeness-of-the-abelian-list-why-no-other-dimension-four-piece-exists_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The fields slot prints twenty rows. Is that a selection — the rows someone thought worth writing —
or is it the whole list? The difference matters: a selected list invites the question of what was left out, and a
complete list closes the category at dimension four and turns every omission into a statement that can be checked.

**The claim.** It is the whole list. Every local, gauge-invariant, Lorentz-invariant structure of dimension four
built from the abelian content is one of seven:

$$
\boxed{\;
\bigl\{\,F^{2},\ \ F\tilde F,\ -\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)},\ \ \bar{\tilde{Ξ}}\tilde{Ξ},\ \
(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi),\ \ \Xi^{\natural}\Xi,\ \ (\mathrm{Sc}\,\Xi^{\natural}\Xi)^{2}\,\bigr\}
\;}
$$

and six of the seven are the list, the seventh, $F\tilde F$, being a total derivative whose coefficient is the
omitted $\theta$. There is no eighth, because the building blocks are exhausted by dimension, Lorentz character and
gauge charge at once, and because the three redundancies — integration by parts, the equations of motion and the
Bianchi identity — remove exactly the combinations that would otherwise be counted twice.

**What "complete" means and does not mean.** Complete at dimension four, for this content, up to the redundancies.
It does not mean complete at dimension five or six: the tower is infinite and the effective theory's truncation is a
choice of order. It does not mean the coefficients are known: a complete list of structures is a complete list of
*slots*, and a slot may be empty in a given model (the quartic is empty if the scalar is dropped). And it does not
mean complete for another content: a non-abelian factor adds the adjoint's curvature, the self-couplings and the
$\theta$ of every simple factor, and the enumeration changes with the group.

**The method, stated before it is used.** Enumerate the field content by the number of fermion bilinears, then by the
number of derivatives, and discard at each step by the three filters in a fixed order: gauge charge, Lorentz
character, dimension. The enumeration terminates because dimension four bounds both the number of fields and the
number of derivatives, and the redundancies are applied last, because a redundancy can only remove a structure that
survived the filters.

## The Strategy

**The blocks.** $A_{\imath}$, $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, $\tilde{Ξ}_f$,
$\bar{\tilde{Ξ}}_f$, $\Xi$, $\Xi^{\natural}$, $D_{\imath}=\partial_{\imath}+2\pi iqQA_{\imath}$, the constants, and the
algebra's own objects: the product, the conjugation $\natural$, the scalar part $\mathrm{Sc}$, and the norm. A
structure is a polynomial in the blocks with constant coefficients.

**The four constraints.** *Locality*: a polynomial in the fields and finitely many of their derivatives, evaluated at
one point. *Gauge invariance*: invariant under $\tilde{Ξ}\mapsto e^{iq Q\alpha}\tilde{Ξ}$,
$\Xi\mapsto e^{iq\alpha}\Xi$, $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\alpha$. *Lorentz invariance*: a scalar
under the algebra's action, which for the four-vector means every free index contracted. *Dimension*: four, counting
$[A]=[\Xi]=1$, $[\tilde{Ξ}]=\tfrac32$, $[\partial]=1$.

**Why these four and not more.** They are the requirements a term must meet to be integrated into the action of a
local theory whose invariance group is the abelian phase and whose arena is the four-dimensional frame. A term that
fails any one of them cannot appear: a non-local term cannot be varied pointwise, a gauge-dependent term changes under
a redundancy of the description, a non-scalar term breaks the frame's invariance, and a term of dimension other than
four needs a dimensionful coefficient — which is a statement about the tower, not about dimension four.

**The redundancies.** *Integration by parts*: a total derivative integrates to a boundary term and contributes
nothing to the equation of motion, so two structures differing by a total derivative are one structure.
*Equations of motion*: a structure proportional to a field equation vanishes on the solutions the action is varied
to produce, so it is not independent. *Bianchi*: $\partial_{[\imath}F_{\jmath\rho]}=0$ holds identically for
$F=\partial A-\partial A$, so a structure that is the Bianchi identity times something is zero before any variation.
*Fierz*: at dimension six, the four-fermion rearrangements are not independent; at dimension four there are none.

## The Enumeration

The enumeration is organised by the number of fermion bilinears, because a fermion bilinear carries dimension three
and therefore leaves room for at most one derivative.

### No fermions, the connection only

**Zero derivatives.** $A_{\imath} A_{\imath}$ has dimension two — a mass for the photon, forbidden by gauge invariance:
under the shift it moves by $2A_{\imath}\partial_{\imath}\alpha+(\partial\alpha)^{2}$, which is neither zero nor a total
derivative. $A_{\imath} A_{\imath} A_{\imath}$ has dimension three and is odd under the reflection
$A_0\mapsto-A_0$, $\vec A\mapsto\vec A$ that the abelian phase does not forbid; in a theory with no parity
violation it cannot appear, and in this category there is none. $A^{4}$ has dimension four and is not invariant: the
shift produces cubic and quartic terms in $\partial\alpha$.

**One derivative.** $A_{\imath}\partial_{\jmath} A_{\jmath}$ is not a scalar unless contracted, and the only contractions
are $\partial_{\imath} A_{\imath}$ (dimension two, and gauge-dependent: it shifts by $\Box\alpha$) and
$A_{\imath}\partial_{\imath} A_{\jmath}$ (not a scalar). Nothing survives.

**Two derivatives.** Two structures, and they are $F^{2}$ and $F\tilde F$:

$$
F_{\imath\jmath}F_{\imath\jmath},\qquad
\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}.
$$

Every other two-derivative contraction of $A$ is either $F^{2}$ rewritten (because $\partial A\partial A$ splits into
the antisymmetric part, which is $F^{2}/4$, and the symmetric part, which is $\partial_{\imath} A_{\jmath}\partial_{\imath} A_{\jmath}$
and is not invariant on its own but combines with $(\partial\cdot A)^{2}$ into a total derivative plus
$F^{2}$), or a gauge-dependent quantity. The split is worth writing, because it is where a naive count goes wrong:

$$
\partial_{\imath} A_{\jmath}\,\partial_{\imath} A_{\jmath}
=\tfrac14F_{\imath\jmath}F_{\imath\jmath}+\tfrac12\partial_{\imath} A_{\jmath}\,\partial_{\jmath} A_{\imath}
+\tfrac12\partial_{\imath} A_{\jmath}\,\partial_{\imath} A_{\jmath}-\tfrac12\partial_{\imath} A_{\jmath}\,\partial_{\jmath} A_{\imath},
$$

and the last two terms are a total derivative plus a term proportional to $(\partial\cdot A)$ times a divergence. So
the two-derivative sector is two structures and no more.

**Three or more derivatives.** Dimension grows past four. Nothing.

### Two fermions

With $\tilde{Ξ}$ and $\bar{\tilde{Ξ}}$ the dimension is three, so exactly one more unit is available.

**One derivative.** $-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}\,(D_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}$ — the kinetic term. It is the only one: the derivative
must be contracted with a basis operator to be a Lorentz scalar, and the contraction is unique up to a total derivative
and the equations of motion.

**No derivative.** $\bar{\tilde{Ξ}}\tilde{Ξ}$ with coefficient $m$ — the mass. The second bilinear, $-i\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z$, is
not independent: a chiral rotation $\tilde{Ξ}\mapsto\tilde{Ξ}\,e^{\beta\vec e_z}$ changes it by a total derivative and leaves
the kinetic term invariant, so it is a field redefinition. In the massless case it is a genuine symmetry and forbids
the mass; in the massive case it removes the pseudoscalar from the parameter list.

**Two derivatives.** $\bar{\tilde{Ξ}}\,\Box\tilde{Ξ}$ is dimension five and is removed by the equations of motion (it is
$\bar{\tilde{Ξ}} m^{2}\tilde{Ξ}$ on shell). $\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$ is dimension five and is the
magnetic-moment operator — the first row of the tower, not of this list.

**With the field strength, no derivative.** $\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$ again: dimension
$\tfrac32+\tfrac32+2=5$. Nothing at four.

### Four fermions

$(\bar{\tilde{Ξ}}\tilde{Ξ})^{2}$ has dimension six. Nothing at four, and the Fierz identities are not needed because there is
nothing to reduce.

### The scalar

**Two derivatives.** $(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)$ — the kinetic term, with the charge inside the
covariant derivative.

**No derivative, dimension two.** $\Xi^{\natural}\Xi$ with coefficient $\mu^{2}$ — the mass. It is the only
dimension-two scalar invariant: $\Xi^{2}$ is not invariant for a charged scalar, and $\Xi^{\natural}\Xi$ is the
singlet in $\Xi\otimes\Xi^{\natural}$.

**No derivative, dimension four.** $(\mathrm{Sc}\,\Xi^{\natural}\Xi)^{2}$ — the quartic. The other candidate,
$\Xi^{\natural}\Xi\,\Xi^{\natural}\Xi$, is the same structure by the algebra's composition: the product of two
singlets is the square of the scalar part, and the difference is a total derivative of a singlet. The cubic
$\mathrm{Sc}\,\Xi^{3}$ is not gauge invariant.

### The mixed terms

**Fermion and scalar.** $\bar{\tilde{Ξ}}\tilde{Ξ}\,\Xi$ has dimension four and is the Yukawa term — and it is gauge-forbidden for
a charged $\Xi$, because $\bar{\tilde{Ξ}}\tilde{Ξ}$ carries charge $-Q_f$ and $\Xi$ carries $+1$, and the two vanish only if
$Q_f=-1$ for every species. $\bar{\tilde{Ξ}}\tilde{Ξ}\,\Xi^{\natural}\Xi$ has dimension five. So the charged singlet's Yukawa is
absent, and that absence is the projection's: in the full display the Higgs is a doublet and the Yukawa is a
different structure.

**Fermion and field strength.** $\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$ — dimension five, again.

**Scalar and field strength.** $(\Xi^{\natural}\Xi)F_{\imath\jmath}$ is dimension four and has a free index pair, so
it is not a scalar; contracting it with itself gives $(\Xi^{\natural}\Xi)^{2}F^{2}$, dimension six. Nothing at four.

**The total.** $2+2+0+3+0=7$: two curvature structures, two fermion bilinears per species, no four-fermion, three
scalar structures, no mixed. The list is the seven minus $F\tilde F$.

## The Redundancies

**Integration by parts, and the one that matters.** The abelian Chern–Simons current is

$$
K_{\imath}=4\,\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\,\partial_\rho A_\sigma,
\qquad
F\tilde F=\partial_{\imath} K_{\imath},
$$

which follows in two lines: writing $F=2\partial A$ and using the antisymmetry of $\epsilon$,

$$
\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}
=4\,\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\partial_{\imath} A_{\jmath}\,\partial_\rho A_\sigma
=4\,\sum_{\imath}\partial_{\imath}\bigl(\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma\bigr),
$$

the second equality because the term with the derivatives on $A_{\jmath}$ carries $\partial_{\imath}\partial_\rho$, which
is symmetric, against $\epsilon_{\imath\jmath\rho\sigma}$, which is antisymmetric, and therefore vanishes. A total
derivative contributes nothing to the variation with the fields fixed on the boundary, so its coefficient is
unobservable in perturbation theory and is a boundary datum — the $\theta$ angle, and the projection omits it.

**The equations of motion.** $D_{\imath} F_{\imath\jmath}=j_{\jmath}$ and $-\sum_{\imath}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} D_{\imath}\tilde{Ξ}=m\tilde{Ξ}$ remove the
structures that vanish on shell. The count that matters is the on-shell one: two structures differing by a term
proportional to a field equation describe the same physics, and a complete list is a list of *inequivalent* rows.

**The Bianchi identity.** $\partial_{[\imath}F_{\jmath\rho]}=0$ is an identity for $F=\partial A-\partial A$ and not
an equation. A structure built as $\partial_{[\imath}F_{\jmath\rho]}$ times anything is therefore zero, and the
structures with a derivative of $F$ are not independent of the ones without.

**The Fierz identities.** At dimension four there is nothing to reduce. At dimension six they reduce the four-fermion
sector from five structures to the ones the completeness article for the tower counts; the reduction is quoted here
only to mark where the method changes.

## Why No Eighth Exists

Suppose a structure $O$ of dimension four, local, gauge invariant, Lorentz invariant, not one of the seven. Then $O$
is a monomial in the blocks with total dimension four and total charge zero.

*Charge.* The abelian charge of a monomial is the sum of its constituents' charges: $A$ carries none, $\tilde{Ξ}_f$
carries $Q_f$, $\bar{\tilde{Ξ}}_f$ carries $-Q_f$, $\Xi$ carries $+1$, $\Xi^{\natural}$ carries $-1$. So the monomial must
have as many $\Xi$ as $\Xi^{\natural}$, and its fermions must pair with opposite charges. That restricts the shape to
the five families enumerated above.

*Dimension.* Within each family the total dimension is fixed by the field count, and the derivative count is what is
left. For the connection family the derivative count is at most two, and the two-derivative sector was enumerated in
full. For the fermion family the derivative count is at most one. For the scalar family it is at most two. For the
mixed families the counts were exhausted one by one.

*Lorentz.* Within each shape, the free indices must all be contracted, and the contractions are the ones listed.
There is no leftover contraction: the four-vector has one index, $F$ has two antisymmetric ones, and the fermion
bilinears have none after the basis operator is contracted.

The three arguments together exhaust the possibilities, and the redundancies remove the duplicates. Nothing is left
for an eighth structure to be.

**A remark on the style of the argument.** This is a proof by exhaustion and not by classification. It does not say
"the invariant ring is generated by ..."; it lists, and the listing is short enough to check. The price is that the
argument is tied to this content and this dimension; the gain is that every step is a count a reader can repeat.

## The Loophole, and Why It Is Closed Here

A topological term is not a local structure in the same sense: it depends on the bundle's topology and not on the
field's value at a point. On a four-manifold the integral of $F\tilde F$ is $8\pi^{2}$ times an integer — the
instanton number — and a coefficient multiplying it is a parameter that no local variation can reach.

**Why the category closes it.** The abelian field strength on a topologically trivial background has $F=\mathrm dA$
globally, so $\int F\tilde F=0$ on every configuration and the $\theta$ angle multiplies zero. The projection also
removes the monopole: with $\mathrm dF=0$ exact and no magnetic charge in the content, the bundle is trivial and the
loophole has nothing to act on.

**Where it would reopen.** A magnetic monopole makes the abelian bundle non-trivial, $\int F\tilde F\neq0$, and
$\theta$ becomes a parameter. The category has no monopole because the content has none — the statement
$\mathrm dF=0$ is an identity here and not an equation — so the reopening is not available. A reader who adds a
monopole by hand adds a structure the enumeration would then have to count, and the count would change.

## Completeness at Higher Dimension

The list is complete at four and silent above it. The tower's first rows, recorded so that the silence is not
mistaken for emptiness:

| dimension | the first structures | coefficient |
|---|---|---|
| $5$ | $\bar{\tilde{Ξ}}S_{\imath\jmath}F_{\imath\jmath}\tilde{Ξ}$; $(\Xi^{\natural}\Xi)^{2}$ times a derivative | $1/\Lambda$ |
| $6$ | $(i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)})^{2}$ and its Fierz relatives; $F^{3}$-type | $1/\Lambda^{2}$ |
| $8$ | $F^{4}$, $(F\tilde F)^{2}$ | $1/\Lambda^{4}$ |

**Why $F^{3}$ is absent even here.** In four dimensions a wedge product of three two-forms is a six-form, and there
is no six-form on a four-dimensional arena: $F\wedge F\wedge F=0$ identically. The first purely electromagnetic
nonlinearity is therefore $F^{4}$, dimension eight, and that is why light-by-light scattering is a dimension-eight
effect and not a dimension-six one.

**The truncation's status.** Stopping at four is a choice, and the choice is the derivative cut's: the corpus keeps
the renormalisable rows and treats the rest as the effective theory's. The completeness theorem is what makes the
choice statable — one can say exactly what is being dropped.

## Checks

1. The structures. Seven; six are the list, $F\tilde F$ the total derivative.
2. The total derivative. $F\tilde F=\partial_{\imath} K_{\imath}$ with $K_{\imath}=4\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma$.
3. The gauge-forbidden. $A^{2}$ (mass), $A^{4}$ (shift), the cubic scalar.
4. The dimension-five. $\bar{\tilde{Ξ}}\sigma F\tilde{Ξ}$; $(\Xi^{\natural}\Xi)$ times a derivative.
5. The dimension-six. The four-fermion operators.
6. The scalar's quartic. One structure, not two.
7. The redundant operators. Removed by the equations of motion.
8. The Bianchi identity. Removes the derivative-of-$F$ structures.
9. The $F^{3}$ statement. A six-form in four dimensions; identically zero.
10. The first nonlinearity. $F^{4}$, dimension eight.
11. The loophole. Topological; closed on the trivial bundle.
12. The tower. Infinite; the truncation is a choice.

## Summary

Seven structures at dimension four: $F^{2}$, $F\tilde F$, the two fermion bilinears per species, and the scalar's
three. Six are the list; $F\tilde F$ is a total derivative whose coefficient is the omitted $\theta$.

No eighth exists: the building blocks are exhausted by charge, dimension and Lorentz character at once, and the
redundancies remove the duplicates. Completeness is a statement about structures at one dimension, not about
coefficients and not about the tower. The one loophole is topological, and the category closes it because its content
has no monopole and its field strength is exact.

## Summary of Notation

| symbol | meaning |
|---|---|
| $F\tilde F$ | $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$, the total derivative |
| $K_{\imath}$ | the abelian Chern–Simons current, $4\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}\partial_\rho A_\sigma$ |
| $D_{\imath}$ | the covariant derivative |
| $\Xi$ | the optional charged scalar |
| $\theta$ | the coefficient of $F\tilde F$ |
| $\Lambda$ | the scale of the tower's coefficients |

## Further Reading

- [The Fields and Admissible Terms of Electrodynamics](the-fields-and-admissible-terms-of-electrodynamics.html). The list this article proves exhaustive.
- [The Census Rule of Electrodynamics](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html). The counting rule.
- [The Completeness of the List](the-completeness-of-the-list-why-no-other-dimension-four-piece-exists.html). The general proof.
- [The Electrodynamic Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The tower's first terms.
- [The Index Theorem and the Zero-Mode Count](the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form.html). The topological side.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). Why $\theta$ is omitted.
- [The Lagrangian of a Model](the-lagrangian-of-a-model-four-declarations-fix-one-density.html). The general construction.
