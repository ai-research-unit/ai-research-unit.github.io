# __The Forms, the Norms and the Mass Shell in the Material Sector__

----> <a href="../articles_physics_simplified/the-forms-the-norms-and-the-mass-shell-in-the-material-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra carries four forms, each read from one of the four general products and each giving one quadratic form when the two arguments are taken equal: the plain form $P$, the quaternionic form $N$, the Hermitian form $H$ and the Krein form $\mathrm{Kr}$. On the complex algebra the four are distinct in two independent ways: they split into two *bilinear* forms $\{P,N\}$ and two *sesquilinear* forms $\{H,\mathrm{Kr}\}$ by the symmetry of the two slots, and into two pairs $\{P,\mathrm{Kr}\}$ and $\{N,H\}$ by the sign of the slot combination that defines them.

A material element is a four-momentum $\tilde P_\Phi=ip_0e_t+\vec p$ on the anti-Hermitian slice $\mathbb{B}_\Phi$. This article asks which of the four forms survive as distinct functions there, which pairs collapse, which is a norm in the strict sense, which is the interval, and how the mass shell is cut out of the slice by one of them.

**The result in one line.** On the material slice the four forms collapse to two real quadratic forms up to sign: the positive-definite Euclidean square $H=p_0^{2}+\lvert\vec p\rvert^{2}$, with $P=-H$, and the Lorentzian norm $N=-p_0^{2}+\lvert\vec p\rvert^{2}$, with $\mathrm{Kr}=-N$. Only $H$ is positive definite; only $N$ is multiplicative; the mass shell is the level set $N=-m^{2}$ of the multiplicative form.

**Why the distinction matters.** Calling $N$ "the norm" and then treating it as a norm is a category error: on the material slice $N$ is indefinite and takes the value $0$ on a non-zero cone. Calling $H$ "the interval" and reading its level sets as mass shells is a second error: the level sets of $H$ are three-spheres, not the hyperboloids of a mass shell. The two functions are exchanged by no symmetry of the slice; the table below separates them.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the four forms and the four algebraic norms | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](../articles_maths/the-table-of-the-four-algebraic-norms.html) |
| the restriction of the four forms and norms to the six subspaces | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the four general products, their symmetries and their relations | [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) |
| the N-null sets and the cones of the four forms | [The N-Norm, the Mass Angle and the Cone](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) |
| the multiplicative norm, Invertibility and the criterion for invertibility | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the sense in which $N$ is and is not a norm | [Comparison of Norms and Invertibility](../articles_maths/comparison-of-norms-and-invertibility.html) |

## The Restriction Rule

A material element has $Q_t=ip_0$ and $Q_x,Q_y,Q_z$ real. Substitution in the four forms gives

$$
P(\tilde P_\Phi)=Q_t^{2}-(Q_x^{2}+Q_y^{2}+Q_z^{2})=-p_0^{2}-\lvert\vec p\rvert^{2}=-H(\tilde P_\Phi),
$$

$$
N(\tilde P_\Phi)=Q_t^{2}+(Q_x^{2}+Q_y^{2}+Q_z^{2})=-p_0^{2}+\lvert\vec p\rvert^{2},
$$

$$
H(\tilde P_\Phi)=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}=p_0^{2}+\lvert\vec p\rvert^{2},
$$

$$
\mathrm{Kr}(\tilde P_\Phi)=\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2}=p_0^{2}-\lvert\vec p\rvert^{2}=-N(\tilde P_\Phi).
$$

The four computations use only two facts: the scalar coefficient is $ip_0$, whose square is $-p_0^{2}$ and whose modulus square is $p_0^{2}$; and the vector coefficients are real, so their squares are $p_k^{2}$ and their modulus squares are $p_k^{2}$.

**The collapse.** On the material slice the four forms are *not* four functions. They are two, each with its sign:

$$
H=P\text{ up to sign }(P=-H),\qquad N=\mathrm{Kr}\text{ up to sign }(\mathrm{Kr}=-N).
$$

The two slots of the general product that distinguish a sesquilinear from a bilinear form act on the slice by a sign only: the coefficient conjugation of a real vector coefficient fixes it, and the coefficient conjugation of $ip_0$ negates it. Once the slot is read on a real form, "bilinear" and "sesquilinear" are the same function of the real coordinates; the distinction is a complex-algebra fact that the slice does not see.

**The two independent quadratics.** What remains is the pair

$$
H(\tilde P_\Phi)=p_0^{2}+\lvert\vec p\rvert^{2},\qquad N(\tilde P_\Phi)=-p_0^{2}+\lvert\vec p\rvert^{2}.
$$

They are related by

$$
H(\tilde P_\Phi)+N(\tilde P_\Phi)=2p_0^{2},\qquad H(\tilde P_\Phi)-N(\tilde P_\Phi)=2\lvert\vec p\rvert^{2},
\qquad P+N=2(\mathrm{Sc}\,\tilde P_\Phi)^{2}.
$$

So $H$ and $N$ together recover the energy square and the momentum square separately; neither alone does. This is the algebraic reason both are needed: one is the Euclidean amplitude, the other the interval.

**Polarizations.** The two surviving forms have the polarizations

$$
H(\tilde P_\Phi,\tilde P'_\Phi)=p_0q_0+\vec p\cdot\vec q,\qquad
N(\tilde P_\Phi,\tilde P'_\Phi)=-p_0q_0+\vec p\cdot\vec q,
$$

and correspondingly $P(\tilde P_\Phi,\tilde P'_\Phi)=-(p_0q_0+\vec p\cdot\vec q)$, $\mathrm{Kr}(\tilde P_\Phi,\tilde P'_\Phi)=p_0q_0-\vec p\cdot\vec q$. On the material slice the Hermitian and quaternionic pairings are real symmetric bilinear forms; the "conjugate" in the Hermitian slot has become a sign, so the pairing is symmetric. The factor of two between the bracket and the norm is the polarization convention of the source.

## The Gram Matrices and the Inertias

In the real basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ the matrices are diagonal:

| form | value | diagonal | inertia | null set in $\mathbb{B}_\Phi$ |
| --- | --- | --- | --- | --- |
| $H$ | $p_0^{2}+\lvert\vec p\rvert^{2}$ | $(1,1,1,1)$ | $(4,0)$ | $\{0\}$ |
| $P=-H$ | $-p_0^{2}-\lvert\vec p\rvert^{2}$ | $(-1,-1,-1,-1)$ | $(0,4)$ | $\{0\}$ |
| $N$ | $-p_0^{2}+\lvert\vec p\rvert^{2}$ | $(-1,1,1,1)$ | $(3,1)$ | the light cone $\mathcal N_\Phi$ |
| $\mathrm{Kr}=-N$ | $p_0^{2}-\lvert\vec p\rvert^{2}$ | $(1,-1,-1,-1)$ | $(1,3)$ | the light cone $\mathcal N_\Phi$ |

The N-null sets are read off the inertia: a definite form vanishes only at the origin, and the two forms with inertia $(3,1)$ and $(1,3)$ vanish on the same cone,

$$
\mathcal N_\Phi=\bigl\{\tilde P_\Phi\in\mathbb{B}_\Phi\setminus\{0\}\ :\ N(\tilde P_\Phi)=0\bigr\}
=\bigl\{i p_0e_t+\vec p\ :\ p_0^{2}=\lvert\vec p\rvert^{2}\bigr\},
$$

the light cone of the material sector. It is a three-dimensional double cone in the four-dimensional slice. The null set of $P$ and that of $H$ are the origin alone: the one negative-definite and the one positive-definite form have no non-trivial cone.

**The sign pattern is the signature.** The four diagonal patterns are exactly the four inertias of a real quadratic form in four variables: $(4,0)$, $(0,4)$, $(3,1)$ and $(1,3)$. The material slice therefore carries, in the four forms, all four signature types on $\mathbb{R}^{4}$; the choice of form is the choice of signature. The two "physical" forms are the indefinite pair; the two definite forms are its Euclidean companion and its negative.

## Which Form Is a Norm

**The strict sense.** A norm in the analytic sense is a real non-negative function on a real vector space, positive on non-zero elements, homogeneous of degree one and subadditive. A quadratic form defines a norm by $\lVert x\rVert=\sqrt{F(x)}$ exactly when $F$ is positive definite. Among the four forms on the material slice only one qualifies:

$$
H(\tilde P_\Phi)=p_0^{2}+\lvert\vec p\rvert^{2}>0\quad(\tilde P_\Phi\ne0),\qquad
\lVert\tilde P_\Phi\rVert_H=\sqrt{p_0^{2}+\lvert\vec p\rvert^{2}},
$$

the Euclidean four-norm of the coordinates $(p_0,p_1,p_2,p_3)$. It is the amplitude norm: it is the square root of a sum of four real squares, and its unit sphere is the three-sphere $p_0^{2}+\lvert\vec p\rvert^{2}=1$.

**$P$ is not a norm, and neither is $N$ or $\mathrm{Kr}$.** $P=-H$ is negative definite and so its square root is not real on non-zero elements. $N$ and $\mathrm{Kr}=-N$ are indefinite: $N(ie_t)=-1$ and $N(\vec e_x)=+1$, so neither is non-negative. The presence of a non-zero N-null cone $\mathcal N_\Phi$ alone excludes both from being norms: a norm vanishes only at the origin.

**$H$ is not multiplicative.** The multiplicative property of the quaternionic norm is special to $N$; the Euclidean form does not share it. Take $\tilde P_\Phi=ie_t+\vec e_x$. Then

$$
H(\tilde P_\Phi)=1+1=2,\qquad \tilde P_\Phi^{2}=-2e_t+2i\vec e_x, 
$$

so $H(\tilde P_\Phi)=2$ but $H(\tilde P_\Phi^{2})=4+4=8\ne 4=H(\tilde P_\Phi)^{2}$. With the unit written $1$ the same numbers are $H(i+\vec e_x)=2$ and $H(-2+2i\vec e_x)=8$. The failure is structural: $H$ fails multiplicativity on the slice already for the square of one element, and it fails it for the same reason $N$ succeeds: the cancellation between the scalar square and the vector square does not occur in a sum of squares.

**$N$ is multiplicative but not a norm.** The quaternionic norm satisfies $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ for all elements of the algebra, hence on the slice. The example above gives $N(ie_t+\vec e_x)=-1+1=0$ and its square has $N=0$ as well, consistent with $0^{2}=0$. Multiplicativity is the property that makes $N$ the *quadratic form of the algebra*: it is the norm in the algebraist's sense (the composition form of the algebra), not in the analyst's sense (a positive-definite norm on the vector space). The two uses of the word are both in the corpus, and the phrase "the norm is indefinite" is the collision between them.

**Two different questions, two different forms.** The analyst's question — is multiplication continuous, is the algebra normed? — is answered by $H$: the material slice with $H$ is a Euclidean space on which the product is not continuous in the operator-norm sense of a Banach algebra, and in fact the product does not land in the slice. The algebraist's question — what is the multiplicative quadratic form whose vanishing is the zero-divisor locus? — is answered by $N$: $N$ is multiplicative, and $N(\tilde Q)=0$ is exactly the condition that $\tilde Q$ is a zero divisor. The two questions are not rival readings of one form; they are different forms. The algebra is not a normed division algebra, and the material slice is not a normed algebra.

**The zero-divisor reading of $N$.** $N(\tilde P_\Phi)=0$ means $-p_0^{2}+\lvert\vec p\rvert^{2}=0$, so $p_0=\pm\lvert\vec p\rvert$: the N-null elements are the lightlike four-momenta. On the complex algebra the same equation $N(\tilde Q)=0$ is the zero-divisor locus; on the material slice it is the light cone. This is the algebraic identity that makes "lightlike" and "non-invertible" the same predicate on a four-momentum.

## The Mass Shell

**Definition.** Fix a real number $m\ge0$ and cut the material slice by the level set of the multiplicative form:

$$
\mathcal S_m=\bigl\{\tilde P_\Phi\in\mathbb{B}_\Phi\ :\ N(\tilde P_\Phi)=-m^{2}\bigr\}
=\bigl\{i p_0e_t+\vec p\ :\ p_0^{2}-\lvert\vec p\rvert^{2}=m^{2}\bigr\}.
$$

**The three types of level.** The sign of the level fixes the topology:

- $N=-m^{2}$ with $m>0$: $p_0^{2}-\lvert\vec p\rvert^{2}=m^{2}$, a two-sheeted hyperboloid, with sheets $p_0=+\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$ and $p_0=-\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$. This is the **mass shell** of a particle of mass $m$.
- $N=0$: $p_0^{2}-\lvert\vec p\rvert^{2}=0$, the light cone $\mathcal N_\Phi$: the **massless shell**, the apex included in the algebraic cone and excluded from the momentum space of a travelling massless particle.
- $N=+s^{2}$ with $s>0$: $p_0^{2}-\lvert\vec p\rvert^{2}=-s^{2}$, a one-sheeted hyperboloid, the **spacelike** level. It is not a mass shell: its points have $p_0^{2}<\lvert\vec p\rvert^{2}$.

**The shells are levels of $N$, not of $H$.** The level sets of $H$ are three-spheres $p_0^{2}+\lvert\vec p\rvert^{2}=R^{2}$, which are compact. A mass shell is non-compact: on the positive sheet $p_0$ grows like $\lvert\vec p\rvert$. The two families are transverse; $H$ and $N$ are independent coordinates on the slice. This is the geometric content of the identities $H+N=2p_0^{2}$, $H-N=2\lvert\vec p\rvert^{2}$: the pair $(H,N)$ is a coordinate system on the slice, and a mass shell is a line of constant $N$ in that system.

**The energy on the shell.** The scalar ledger on the shell is $2i p_0$; on the positive sheet $p_0=+\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$, on the negative sheet the opposite. The value of $p_0$ is not a function of $N$ alone: it depends on $\lvert\vec p\rvert$ as well. What the shell fixes is the relation between energy and momentum, not the energy.

**Invariance of the shell.** A congruence $\tilde P_\Phi\mapsto\tilde Q\tilde P_\Phi\tilde Q^{*}$ by an element with $N(\tilde Q)=\pm1$ preserves $N$:

$$
N(\tilde Q\tilde P_\Phi\tilde Q^{*})=N(\tilde Q)\,N(\tilde P_\Phi)\,N(\tilde Q^{*})=N(\tilde Q)^{2}N(\tilde P_\Phi)=N(\tilde P_\Phi),
$$

because $N(\tilde Q^{*})=\overline{N(\tilde Q)}=N(\tilde Q)$ for real $N(\tilde Q)$. So the congruence group with $N(\tilde Q)=\pm1$ acts on the slice preserving $N$ and hence preserving every mass shell. The unitary subgroup $Q^{*}Q=e_t$ preserves $H$ instead. The two groups are different; the level sets of $N$ are permuted by the first and not by the second in general. The orbit statement — that a mass shell is an orbit of the Lorentz group — belongs to the relativity category and is read there; here the shell is a level set, and the level set is invariant under the congruence group.

**The N-null cone as the exceptional shell.** At $m=0$ the two sheets meet at the apex. The congruence by an N-null element ($N(\tilde Q)=0$) does not preserve $N$; it collapses it, and the image of the cone is the apex or a ray. This is the degenerate orbit, and it is why the massless shell is treated separately in the relativity category.

**What the mass shell is not.** It is not a subalgebra (it is a three-dimensional level set, not a linear subspace), it is not a group orbit in the pure algebra (the orbit statement needs the group and is read in the relativity category), and it is not a level of $H$. It is a hyperboloid cut out of the slice by one equation, and its two sheets are distinguished by the sign of the imaginary scalar $p_0$.

## The Four Forms on the Slice Against the Four Forms on the Algebra

| complex form | type on $\mathbb{B}$ | restriction to $\mathbb{B}_\Phi$ | type after restriction |
| --- | --- | --- | --- |
| $P$ | bilinear | $-H=-p_0^{2}-\lvert\vec p\rvert^{2}$ | bilinear, negative definite |
| $N$ | bilinear | $-p_0^{2}+\lvert\vec p\rvert^{2}$ | bilinear, indefinite, multiplicative |
| $H$ | sesquilinear | $p_0^{2}+\lvert\vec p\rvert^{2}$ | real symmetric, positive definite |
| $\mathrm{Kr}$ | sesquilinear | $p_0^{2}-\lvert\vec p\rvert^{2}$ | real symmetric, indefinite |

Two things are lost in the restriction and one is gained. Lost: the distinction between bilinear and sesquilinear (the list is four real quadratics, not two of each type), and the independence of the $N$-pair from the $H$-pair (there are two functions, not four). Gained: the definite signature of the Hermitian form becomes a Euclidean norm, and the sign of the scalar square becomes the signature of the Lorentzian norm. The informational sector is the other restriction: there $H=P$ with a *plus* sign and $N=\mathrm{Kr}$, and the state slice is the affine hyperplane $2\mathrm{Sc}=1$, not a linear form level. The two restriction tables are compared in [The Forms, the Norms and the State Slice in the Informational Sector](the-forms-the-norms-and-the-state-slice-in-the-informational-sector.html).

## The Limits

- The forms are algebraic functions of an element. They carry no dynamics, no equation of motion, no stress tensor and no coupling. $N=-m^{2}$ is a constraint on an element, not a derivation of a dispersion relation.
- The mass shell here is the level set of $N$ in the four-dimensional material slice. The statement that it is an orbit of the Lorentz group, the sign of the energy and the invariance of the orientation belong to *Biquaternion Universe Relativity*; they are not proved by a level set computation.
- The word "norm" is used in two senses in the corpus, and the article keeps them apart: $H$ is a positive-definite norm, $N$ is the multiplicative quadratic form. Neither statement implies the other.
- The values of the forms are coordinate expressions. Only the sign of the level ($-m^{2}$, $0$, $+s^{2}$) and the invariant $N$ are independent of the basis; the split into energy and momentum depends on the chosen central line.
- The restriction to the material slice is a restriction on elements, not on functions. A function defined on the whole algebra restricts to the slice by substitution, and the four forms of a general element are still four independent functions; the collapse of the pairs happens only when the element lies in the slice.

## The Interpretations

### I.15.ad — $H$ Is the Amplitude Norm and $N$ Is the Interval

On the material slice the Hermitian form $H=p_0^{2}+\lvert\vec p\rvert^{2}$ is positive definite and the quaternionic form $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ is indefinite. $H$ is the square of the Euclidean length of the four coordinates: the amplitude norm, whose unit sphere is a three-sphere. $N$ is the interval: the unique multiplicative quadratic form, whose level sets are hyperboloids and whose zero set is the light cone. Reading $H$ as the interval gives spheres where the physics has hyperboloids; reading $N$ as the norm gives a norm that is negative on $ie_t$ and zero on a non-zero lightlike element.

### I.15.ae — On the Material Slice the Four Forms Are Two, With Their Signs

Because a material element has an imaginary scalar coefficient and real vector coefficients, the coefficient conjugation acts on it by a sign only. The bilinear/sesquilinear distinction collapses, and the four forms become $P=-H$, $N$, $H$, $\mathrm{Kr}=-N$. The table of the four inertias $(4,0)$, $(0,4)$, $(3,1)$, $(1,3)$ is then the complete list of signature types on $\mathbb{R}^{4}$: the algebra's four forms are the four signatures, and the choice of form is the choice of signature. On the informational slice the collapse is with a plus sign ($H=P$, $N=\mathrm{Kr}$), so the phenomenon is a property of real forms, not of the material slice alone.

### I.15.af — Only $N$ Is Multiplicative and Only $H$ Is a Norm

The two properties that the word "norm" can mean are carried by two different forms. $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ holds for all elements and is what makes $N$ the composition form of the algebra; it does not make $N$ non-negative. $H>0$ on non-zero elements of the slice is what makes $H$ a norm; it does not make $H$ multiplicative, as $H((ie_t+\vec e_x)^{2})=8\ne 4=H(ie_t+\vec e_x)^{2}$ shows. The algebra is not a normed algebra in either reading, and the material slice is not a normed subalgebra.

### I.15.ag — The Mass Shell Is a Level of $N$ and Its Sheets Are the Sign of the Central Coordinate

The equation of the shell is $N=-m^{2}$, that is $p_0^{2}-\lvert\vec p\rvert^{2}=m^{2}$. Its two sheets are $p_0=+\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$ and $p_0=-\sqrt{m^{2}+\lvert\vec p\rvert^{2}}$; the sign of the imaginary scalar $p_0$ distinguishes them. The level $N=0$ is the light cone, the massless shell; the level $N=+s^{2}$ is the spacelike one-sheeted hyperboloid and is not a mass shell. The mass shell is non-compact, while the level sets of $H$ are compact three-spheres; the two are transverse and $(H,N)$ is a coordinate chart on the slice.

### I.15.ah — The N-Null Cone Makes "Lightlike" and "N-Null" the Same Predicate

$N(\tilde P_\Phi)=0$ is both the zero-divisor condition of the algebra and the light-cone condition of the four-momentum. On the material slice the equivalence reads $p_0^{2}=\lvert\vec p\rvert^{2}$, and it says the non-invertible four-momenta are exactly the null ones. This is the form-level version of the statement that the characteristic set of the d'Alembertian is the zero-divisor cone; the operator reading is in [The Analysis, the Transform and the Singular Sets in the Material Sector](the-analysis-the-transform-and-the-singular-sets-in-the-material-sector.html).

### I.15.ai — The Congruence Group Preserves $N$ and the Unitary Group Preserves $H$

A congruence $\tilde P_\Phi\mapsto\tilde Q\tilde P_\Phi\tilde Q^{*}$ with $N(\tilde Q)=\pm1$ preserves $N$ because $N$ is multiplicative and $N(\tilde Q^{*})=N(\tilde Q)$; it permutes the mass shells. The unitary subgroup $Q^{*}Q=e_t$ preserves $H$; it does not in general preserve $N$. The two invariances are not two descriptions of one group: they are two groups, one attached to the interval and one attached to the Euclidean amplitude.

## Summary

- On the material slice the four forms collapse to two: $H=p_0^{2}+\lvert\vec p\rvert^{2}$, with $P=-H$; and $N=-p_0^{2}+\lvert\vec p\rvert^{2}$, with $\mathrm{Kr}=-N$.
- The Gram matrices in $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ are diagonal with inertias $(4,0)$, $(0,4)$, $(3,1)$, $(1,3)$; the N-null cone is the light cone for the two indefinite forms and $\{0\}$ for the two definite ones.
- $H$ is the only positive-definite form and the only norm in the analytic sense; it is not multiplicative.
- $N$ is the unique multiplicative quadratic form; it is indefinite and vanishes on the light cone, so it is not a norm in the analytic sense.
- The mass shell is the level $N=-m^{2}$, i.e. $p_0^{2}-\lvert\vec p\rvert^{2}=m^{2}$; $m=0$ is the light cone, and positive levels are spacelike hyperboloids.
- The congruence group with $N(\tilde Q)=\pm1$ preserves $N$ and permutes the shells; the unitary group preserves $H$.
- $H+N=2p_0^{2}$ and $H-N=2\lvert\vec p\rvert^{2}$, so $(H,N)$ are coordinates on the slice.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $P,N,H,\mathrm{Kr}$ | the four forms: plain, quaternionic, Hermitian, Krein |
| $\tilde P_\Phi=ip_0e_t+\vec p$ | a material element, four-momentum $(p_0,\vec p)$ |
| $H=p_0^{2}+\lvert\vec p\rvert^{2}$ | the Hermitian form, positive definite |
| $N=-p_0^{2}+\lvert\vec p\rvert^{2}$ | the quaternionic norm, Lorentzian, multiplicative |
| $\mathrm{Kr}=-N$, $P=-H$ | the Krein and plain forms on the slice |
| $\mathcal N_\Phi$ | the light cone $\{N=0\}$, the zero-divisor cone in the slice |
| $\mathcal S_m$ | the mass shell $N=-m^{2}$ |
| $\mathcal S_0$ | the massless shell, the light cone |

## Further Reading

[The Forms, the Norms and the State Slice in the Informational Sector](the-forms-the-norms-and-the-state-slice-in-the-informational-sector.html) gives the other restriction, where $H=P$ and $N=\mathrm{Kr}$ with a plus sign. [The N-Norm, the Mass Angle and the Cone](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) treats the norm and the cone on the whole algebra in detail. [The Element and the Conjugations in the Material Sector](the-element-and-the-conjugations-in-the-material-sector.html) sets up the slice and its two ledgers. [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html) reads the N-null cone as the singular locus of the two-sided action. [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html) states the passage between the two sectors by multiplication by $i$.

*The series this group reads.* [The Forms, the Polarizations and the Norms in the Material Sector](../articles_maths/material-theory-forms-polarizations-and-norms.html) is the mathematics article this entry reads.
