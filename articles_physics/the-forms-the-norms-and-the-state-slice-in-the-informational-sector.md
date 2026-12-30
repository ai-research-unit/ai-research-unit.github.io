# __The Forms, the Norms and the State Slice in the Informational Sector__

----> <a href="../articles_physics_simplified/the-forms-the-norms-and-the-state-slice-in-the-informational-sector_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion algebra carries four forms, each read from one of the four general products and each giving one quadratic form when the two arguments are taken equal: the plain form $P$, the quaternionic form $N$, the Hermitian form $H$ and the Krein form $\mathrm{Kr}$. On the complex algebra the four are distinct in two independent ways: they split into two *bilinear* forms $\{P,N\}$ and two *sesquilinear* forms $\{H,\mathrm{Kr}\}$ by the symmetry of the two slots, and into two pairs $\{P,\mathrm{Kr}\}$ and $\{N,H\}$ by the sign of the slot combination that defines them.

An informational element is a Hermitian biquaternion $\tilde Q_\Psi=s_0e_t+i\vec s$ on the Hermitian slice $\mathbb{B}_\Psi$. This article asks which of the four forms survive as distinct functions there, which pairs collapse, which is a norm in the strict sense, which is the purity, and how the state slice is cut out of the slice by one of them.

**The result in one line.** On the informational slice the four forms collapse to two real quadratic forms up to sign: the positive-definite Euclidean square $P=H=s_0^{2}+\lvert\vec s\rvert^{2}$, and the indefinite quaternionic norm $N=s_0^{2}-\lvert\vec s\rvert^{2}$ with $\mathrm{Kr}=-N$. Only $H$ is positive definite; only $N$ is multiplicative; the state slice is the affine hyperplane $2\,\mathrm{Sc}=1$ of the additive ledger, not a level set of $N$, and on it the norm reads as the purity $4N=1-\lvert\vec s_{\mathrm B}\rvert^{2}$.

**Why the distinction matters.** Calling $N$ "the norm" and then treating it as a norm is a category error: on the informational slice $N$ is indefinite and takes the value $0$ on the pure-state sphere. Calling $H$ "the purity" and reading its level sets as state slices is a second error: the level sets of $H$ are three-spheres, not the affine hyperplane $s_0=\tfrac12$. The two functions are exchanged by no symmetry of the slice; the table below separates them. The material counterpart is [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html); there the definite pair is $H$ and the indefinite pair $N$ too, but the signs of the collapse are opposite and the special level is a level of $N$, not of the scalar ledger.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the four forms and the four algebraic norms | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](../articles_maths/the-table-of-the-four-algebraic-norms.html) |
| the restriction of the four forms and norms to the six subspaces | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the four general products, their symmetries and their relations | [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) |
| the norm defined by a form | [The Norm Defined by a Form](../articles_maths/the-norm-defined-by-a-form.html) |
| the multiplicative norm, Invertibility and the criterion for invertibility | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the Krein partition and the indefinite geometry | [Kr-Regularity and Degeneracy in the Biquaternion Algebra](../articles_maths/kr-regularity-and-degeneracy-in-the-biquaternion-algebra.html) |
| the sense in which $N$ is and is not a norm | [Comparison of Norms and Invertibility](../articles_maths/comparison-of-norms-and-invertibility.html) |

## The Restriction Rule

An informational element has $Q_t=s_0$ and $Q_x,Q_y,Q_z$ purely imaginary. Write the vector coefficient as $i\vec s$ with $\vec s$ real. Substitution in the four forms gives

$$
P(\tilde Q_\Psi)=Q_t^{2}-(Q_x^{2}+Q_y^{2}+Q_z^{2})=s_0^{2}+\lvert\vec s\rvert^{2}=H(\tilde Q_\Psi),
$$

$$
N(\tilde Q_\Psi)=Q_t^{2}+(Q_x^{2}+Q_y^{2}+Q_z^{2})=s_0^{2}-\lvert\vec s\rvert^{2},
$$

$$
H(\tilde Q_\Psi)=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2}=s_0^{2}+\lvert\vec s\rvert^{2},
$$

$$
\mathrm{Kr}(\tilde Q_\Psi)=\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2}=s_0^{2}-\lvert\vec s\rvert^{2}=-N(\tilde Q_\Psi).
$$

The four computations use only two facts: the scalar coefficient is real, so its square is $s_0^{2}$ and its modulus square is $s_0^{2}$; and the vector coefficients are purely imaginary, so $Q_k^{2}=(is_k)^{2}=-s_k^{2}$ while their modulus squares are $Q_k\bar Q_k=s_k^{2}$.

**The collapse.** On the informational slice the four forms are *not* four functions. They are two, each with its sign:

$$
P=H,\qquad N=-\mathrm{Kr}.
$$

The two slots of the general product that distinguish a sesquilinear from a bilinear form act on the slice by a sign only: the coefficient conjugation of a real scalar coefficient fixes it, and the coefficient conjugation of $is_k$ negates it. Once the slot is read on a real form, "bilinear" and "sesquilinear" are the same function of the real coordinates; the distinction is a complex-algebra fact that the slice does not see. The collapse has the opposite sign on the material slice, where $P=-H$ and $\mathrm{Kr}=-N$.

**The two independent quadratics.** What remains is the pair

$$
H(\tilde Q_\Psi)=s_0^{2}+\lvert\vec s\rvert^{2},\qquad N(\tilde Q_\Psi)=s_0^{2}-\lvert\vec s\rvert^{2}.
$$

They are related by

$$
H(\tilde Q_\Psi)+N(\tilde Q_\Psi)=2s_0^{2},\qquad H(\tilde Q_\Psi)-N(\tilde Q_\Psi)=2\lvert\vec s\rvert^{2},
\qquad P-\mathrm{Kr}=2s_0^{2}.
$$

So $H$ and $N$ together recover the scalar square and the vector square separately; neither alone does. This is the algebraic reason both are needed: one is the Euclidean amplitude and the Hilbert–Schmidt square, the other the determinant and the purity.

**Polarizations.** The two surviving forms have the polarizations

$$
H(\tilde Q_\Psi,\tilde Q'_\Psi)=s_0t_0+\vec s\cdot\vec t,\qquad
N(\tilde Q_\Psi,\tilde Q'_\Psi)=s_0t_0-\vec s\cdot\vec t,
$$

and correspondingly $P(\tilde Q_\Psi,\tilde Q'_\Psi)=s_0t_0+\vec s\cdot\vec t$, $\mathrm{Kr}(\tilde Q_\Psi,\tilde Q'_\Psi)=-s_0t_0+\vec s\cdot\vec t$. On the informational slice the Hermitian and quaternionic pairings are real symmetric bilinear forms; the "conjugate" in the Hermitian slot has become a sign, so the pairing is symmetric. The factor of two between the bracket and the norm is the polarization convention of the source.

## The Four Forms on the Slice

| form | value on $s_0e_t+i\vec s$ | diagonal in $(e_t,ie_x,ie_y,ie_z)$ | inertia | null set in $\mathbb{B}_\Psi$ |
| --- | --- | --- | --- | --- |
| $P$ | $s_0^{2}+\lvert\vec s\rvert^{2}$ | $(1,1,1,1)$ | $(4,0)$ | $\{0\}$ |
| $N$ | $s_0^{2}-\lvert\vec s\rvert^{2}$ | $(1,-1,-1,-1)$ | $(1,3)$ | the cone $\mathcal N_\Psi$ |
| $H$ | $s_0^{2}+\lvert\vec s\rvert^{2}$ | $(1,1,1,1)$ | $(4,0)$ | $\{0\}$ |
| $\mathrm{Kr}=-N$ | $-s_0^{2}+\lvert\vec s\rvert^{2}$ | $(-1,1,1,1)$ | $(3,1)$ | the cone $\mathcal N_\Psi$ |

The N-null sets are read off the inertia: a definite form vanishes only at the origin, and the two indefinite forms vanish on the same cone,

$$
\mathcal N_\Psi=\bigl\{\tilde Q_\Psi\in\mathbb{B}_\Psi\setminus\{0\}\ :\ N(\tilde Q_\Psi)=0\bigr\}
=\bigl\{s_0e_t+i\vec s\ :\ s_0^{2}=\lvert\vec s\rvert^{2}\bigr\},
$$

the zero-divisor cone of the Hermitian slice. It is a three-dimensional double cone in the four-dimensional slice. The null set of $P$ and that of $H$ are the origin alone: the two positive-definite forms have no non-trivial cone.

**The sign pattern is the signature.** The four diagonal patterns are the four inertias of a real quadratic form in four variables: $(4,0)$, $(1,3)$, $(4,0)$, $(3,1)$; because $P=H$ and $\mathrm{Kr}=-N$, only three distinct diagonal patterns appear, with $(4,0)$ twice. The informational slice therefore carries the signatures of a Hermitian form on $\mathbb{C}^{2}$: the definite pair built on the real scalar line and the indefinite pair built on the imaginary vector triple. The material slice carries the opposite pairing: there $H$ is positive definite with inertia $(4,0)$, $P=-H$ is negative definite with inertia $(0,4)$, and $N$ has signature $(3,1)$; the choice of slice is the choice of which block is the positive direction.

**The coincidence is not an identity on the algebra.** $P=H$ and $\mathrm{Kr}=-N$ are identities on the slice, not on the algebra. They do not make the plain product Hermitian or the Krein norm the purity. On a general complex element the four forms are four independent functions.

## Which Form Is a Norm

**The strict sense.** A norm in the analytic sense is a real non-negative function on a real vector space, positive on non-zero elements, homogeneous of degree one and subadditive. A quadratic form defines a norm by $\lVert x\rVert=\sqrt{F(x)}$ exactly when $F$ is positive definite. Among the four forms on the informational slice only one qualifies: $H$ (and its equal $P$), with

$$
H(\tilde Q_\Psi)=s_0^{2}+\lvert\vec s\rvert^{2}>0\quad(\tilde Q_\Psi\ne0),\qquad
\lVert\tilde Q_\Psi\rVert_H=\sqrt{s_0^{2}+\lvert\vec s\rvert^{2}},
$$

the Euclidean four-norm of the coordinates $(s_0,s_x,s_y,s_z)$. It is the amplitude norm and the Hilbert–Schmidt norm of the matrix image: $\tfrac12\mathrm{tr}(M^{*}M)=H$. Its unit sphere is the three-sphere $s_0^{2}+\lvert\vec s\rvert^{2}=1$.

**$N$ and $\mathrm{Kr}$ are not norms.** They are indefinite: $N(e_t)=+1$ and $N(i\vec e_x)=-1$, so neither is non-negative. The presence of a non-zero N-null cone $\mathcal N_\Psi$ alone excludes both: a norm vanishes only at the origin.

**$H$ is not multiplicative.** The multiplicative property of the quaternionic norm is special to $N$; the Euclidean form does not share it. Take $\tilde Q_\Psi=e_t+i\vec e_x$. Then $H(\tilde Q_\Psi)=1+1=2$ and $\tilde Q_\Psi^{2}=2(e_t+i\vec e_x)$? Computing $(s_0e_t+i\vec s)^{2}=(s_0^{2}+\lvert\vec s\rvert^{2})e_t+2s_0i\vec s$: for $s_0=1$, $\lvert\vec s\rvert=1$ the square is $2e_t+2i\vec e_x$, with $H=4+4=8$, while $H(\tilde Q_\Psi)^{2}=4$. So $H(\tilde Q^{2})\ne H(\tilde Q)^{2}$.

**$N$ is multiplicative but not a norm.** The quaternionic norm satisfies $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ for all elements of the algebra, hence on the slice. The example above gives $N(e_t+i\vec e_x)=1-1=0$ and its square has $N(2e_t+2i\vec e_x)=4-4=0$ as well, consistent with $0^{2}=0$. Multiplicativity is the property that makes $N$ the *quadratic form of the algebra*: it is the norm in the algebraist's sense (the composition form of the algebra), not in the analyst's sense (a positive-definite norm on the vector space). The two uses of the word are both in the corpus, and the phrase "the norm is indefinite" is the collision between them.

**Two different questions, two different forms.** The analyst's question — is multiplication continuous, is the algebra normed? — is answered by $H$: the informational slice with $H$ is a Euclidean space. The algebraist's question — what is the multiplicative quadratic form whose vanishing is the zero-divisor locus? — is answered by $N$: $N$ is multiplicative, and $N(\tilde Q)=0$ is exactly the condition that $\tilde Q$ is a zero divisor. The two questions are not rival readings of one form; they are different forms.

**The zero-divisor reading of $N$.** $N(\tilde Q_\Psi)=0$ means $s_0^{2}=\lvert\vec s\rvert^{2}$, so the N-null elements are the rank-one directions $s_0=\pm\lvert\vec s\rvert$; on the state slice $2s_0=1$ this is $\lvert\vec s_{\mathrm B}\rvert=1$, the pure-state sphere. On the complex algebra the same equation $N(\tilde Q)=0$ is the zero-divisor locus; on the informational slice it is the purity boundary; on the material slice it is the light cone. This is the algebraic identity that makes "pure" and "non-invertible" the same predicate on a state.

## The Norms on the State Slice

**Normalisation and the Bloch vector.** The state slice is the affine hyperplane $2\,\mathrm{Sc}(\tilde Q_\Psi)=1$, that is $s_0=\tfrac12$. Write a state in the corpus convention as

$$
\tilde\rho_\Psi=\tfrac12\bigl(e_t+i\vec s_{\mathrm B}\bigr),\qquad \lvert\vec s_{\mathrm B}\rvert\le1,
$$

where $\vec s_{\mathrm B}$ is the Bloch vector and the vector coefficient of the element is $\vec s_{\mathrm B}/2$; the general-element notation $\vec s$ of the earlier sections is therefore $\vec s=\vec s_{\mathrm B}/2$ on the state slice. With $s_0=\tfrac12$ the norms become functions of the Bloch radius:

$$
N(\tilde\rho_\Psi)=\tfrac14\bigl(1-\lvert\vec s_{\mathrm B}\rvert^{2}\bigr),\qquad
H(\tilde\rho_\Psi)=\tfrac14\bigl(1+\lvert\vec s_{\mathrm B}\rvert^{2}\bigr),\qquad
2H(\tilde\rho_\Psi)=\mathrm{tr}\,\tilde\rho_\Psi^{2}.
$$

The quaternionic norm vanishes on the boundary sphere $\lvert\vec s_{\mathrm B}\rvert=1$ (pure states), is positive inside the ball and negative outside; the linear entropy is $1-\lvert\vec s_{\mathrm B}\rvert^{2}=4N$. The Hermitian norm is the Euclidean content and is positive definite everywhere; its value at the centre is $H=\tfrac14$ and at the boundary $H=\tfrac12$, so it grows from the maximally mixed state to the pure states, the opposite monotonicity to $N$.

**The positivity cone.** In the matrix image the state is $M=\tfrac12(I_2+\vec s_{\mathrm B}\cdot\vec\sigma)$, with eigenvalues $\tfrac12(1\pm\lvert\vec s_{\mathrm B}\rvert)$. It is positive semidefinite exactly when $\lvert\vec s_{\mathrm B}\rvert\le1$. The cone of positive Hermitian elements is therefore $s_0\ge0$ and $N\ge0$, which on the state slice is the closed unit ball $\lvert\vec s_{\mathrm B}\rvert\le1$:

- $\lvert\vec s_{\mathrm B}\rvert<1$: the mixed states, the interior of the ball, $N>0$;
- $\lvert\vec s_{\mathrm B}\rvert=1$: the pure states, the boundary sphere, $N=0$;
- $\vec s_{\mathrm B}=0$: the maximally mixed state, the centre, where $N=\tfrac14$ is maximal on the state slice;
- $\lvert\vec s_{\mathrm B}\rvert>1$: $N<0$, not a state.

**The mass shell and the state slice are not the same construction.** The mass shell of the material sector is the level set $N=-m^{2}$ of the multiplicative norm. The state slice is the affine hyperplane $2\,\mathrm{Sc}=1$ of the additive ledger; it is not a level set of $N$. Along the state slice $N$ runs from $\tfrac14$ at the centre to $0$ on the pure-state sphere, so the same norm that cuts the light cone as its zero set cuts the pure-state sphere here. The shape of the two slices is the same (a three-dimensional level set in a four-dimensional real slice); the equations are different, and the word "shell" is reserved for the material construction.

**What the state slice carries.** The state slice is the set of elements normalised by the scalar ledger; the positivity condition $N\ge0$ makes it the Bloch ball. It becomes a probability space only through the Born weight of *Biquaternion Universe Informational Quantum Physics*: $p=2\,\mathrm{Sc}(\tilde\rho_\Psi\tilde E)$ for an effect $\tilde E$. The purity $2H=2\,\mathrm{Sc}(\tilde\rho_\Psi^{2})$ and the linear entropy $4N$ are algebraic functions on the slice; both are read as information measures when the trace identification is imposed.

## The Four Forms on the Slice Against the Four Forms on the Algebra

| complex form | type on $\mathbb{B}$ | restriction to $\mathbb{B}_\Psi$ | type after restriction |
| --- | --- | --- | --- |
| $P$ | bilinear | $s_0^{2}+\lvert\vec s\rvert^{2}$ | bilinear, positive definite, equal to $H$ |
| $N$ | bilinear | $s_0^{2}-\lvert\vec s\rvert^{2}$ | bilinear, indefinite, multiplicative |
| $H$ | sesquilinear | $s_0^{2}+\lvert\vec s\rvert^{2}$ | real symmetric, positive definite |
| $\mathrm{Kr}$ | sesquilinear | $-s_0^{2}+\lvert\vec s\rvert^{2}$ | real symmetric, indefinite, equal to $-N$ |

Two things are lost in the restriction and one is gained. Lost: the distinction between bilinear and sesquilinear (the list is four real quadratics, not two of each type), and the independence of the $P$-pair from the $H$-pair (there are two functions, not four). Gained: the definite pair becomes a Euclidean norm, and the sign of the scalar square becomes the signature of the norm. The material sector is the other restriction: there $H=p_0^{2}+\lvert\vec p\rvert^{2}$ and $P=-H$, and the distinguished slice is the level set $N=-m^{2}$, not an affine hyperplane of the scalar ledger. The two restriction tables are compared in [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html).

## The Limits

- The forms are algebraic functions of an element. They carry no dynamics, no equation of motion, no stress tensor and no coupling. $N=\tfrac14(1-\lvert\vec s_{\mathrm B}\rvert^{2})$ is a constraint on an element, not a derivation of a probability rule.
- The state slice is the level set of the *scalar ledger*, not of a form. The word "shell" belongs to the material mass construction; calling the state slice a mass shell would conflate the additive and the multiplicative ledgers.
- The word "norm" is used in two senses in the corpus, and the article keeps them apart: $H$ is a positive-definite norm, $N$ is the multiplicative quadratic form. Neither statement implies the other.
- The values of the forms are coordinate expressions. Only the sign of the level and the invariant $N$ are independent of the basis; the split into scalar and vector depends on the chosen block.
- The restriction to the informational slice is a restriction on elements, not on functions. A function defined on the whole algebra restricts to the slice by substitution, and the four forms of a general element are still four independent functions; the collapse of the pairs happens only when the element lies in the slice.
- The identification of $2\,\mathrm{Sc}$ with a matrix trace uses the two-by-two matrix model; it is a representation statement and not an identity of the abstract algebra.

## The Interpretations

### I.17.h — $H$ Is the Amplitude Norm and $N$ Is the Purity

On the informational slice the Hermitian form $H=s_0^{2}+\lvert\vec s\rvert^{2}$ is positive definite and the quaternionic form $N=s_0^{2}-\lvert\vec s\rvert^{2}$ is indefinite. $H$ is the square of the Euclidean length of the four coordinates: the amplitude norm and the Hilbert–Schmidt square of the matrix image. $N$ is the determinant: the unique multiplicative quadratic form, whose zero set is the pure-state sphere on the state slice. Reading $H$ as the purity gives spheres where the physics has the affine state slice; reading $N$ as the norm gives a norm that is negative on $i\vec e_x$ and zero on a non-zero pure state.

### I.17.i — On the Informational Slice the Four Forms Are Two, With Plus Signs

Because an informational element has a real scalar coefficient and purely imaginary vector coefficients, coefficient conjugation acts on it by a sign on the vector part alone. The bilinear/sesquilinear distinction collapses, and the four forms become $P=H=s_0^{2}+\lvert\vec s\rvert^{2}$ and $N=s_0^{2}-\lvert\vec s\rvert^{2}$, $\mathrm{Kr}=-N$. The table of the four inertias $(4,0)$, $(1,3)$, $(4,0)$, $(3,1)$ is the complete list, with $(4,0)$ repeated because $P=H$. On the material slice the collapse is with opposite signs ($P=-H$, $\mathrm{Kr}=-N$): the phenomenon is a property of real forms, not of one slice.

### I.17.j — Only $N$ Is Multiplicative and Only $H$ Is a Norm

The two properties that the word "norm" can mean are carried by two different forms. $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ holds for all elements and is what makes $N$ the composition form of the algebra; it does not make $N$ non-negative. $H>0$ on non-zero elements of the slice is what makes $H$ a norm; it does not make $H$ multiplicative, as $H((e_t+i\vec e_x)^{2})=8\ne4=H(e_t+i\vec e_x)^{2}$ shows. The algebra is not a normed algebra in either reading, and the informational slice is not a normed subalgebra.

### I.17.k — The State Slice Is the Level of the Scalar Ledger, Not of $N$

The equation of the state slice is $2\,\mathrm{Sc}=1$, that is $s_0=\tfrac12$. It is an affine hyperplane, not a level set of the multiplicative norm; along it $N$ varies from $\tfrac14$ at the centre to $0$ on the boundary. The material mass shell is the level $N=-m^{2}$; its two sheets are distinguished by the sign of the imaginary scalar, while the state slice has a single sign $s_0=\tfrac12$. The two constructions have the same dimension and different equations: the one is a level of the additive ledger, the other a level of the multiplicative norm.

### I.17.l — The N-Null Cone Makes "Pure" and "N-Null" the Same Predicate

$N(\tilde\rho_\Psi)=0$ is both the zero-divisor condition of the algebra and the purity condition of the state. On the state slice the equivalence reads $\lvert\vec s_{\mathrm B}\rvert=1$, and it says the non-invertible state elements are exactly the pure ones. This is the form-level version of the statement that the characteristic set of the d'Alembertian on the informational slice is the zero-divisor cone; the operator reading is in [The Analysis, the Transform and the Singular Sets in the Informational Sector](the-analysis-the-transform-and-the-singular-sets-in-the-informational-sector.html).

### I.17.m — The Congruence Group Preserves $N$ and the Unitary Group Preserves $H$

A congruence $\tilde Q_\Psi\mapsto\tilde U\tilde Q_\Psi\tilde U^{*}$ with $N(\tilde U)=\pm1$ preserves $N$ because $N$ is multiplicative and $N(\tilde U^{*})=N(\tilde U)$; on the state slice it moves the state along the level sets of $N$, that is along spheres of constant purity. The unitary subgroup $\tilde U^{*}\tilde U=e_t$ preserves $H$; it acts as the rotation group of the Bloch ball. The two invariances are not two descriptions of one group: they are two groups, one attached to the determinant and one attached to the Hilbert–Schmidt norm.

### I.17.n — The Positivity Cone on the State Slice Is the Closed Unit Ball

An informational element is positive when $s_0\ge0$ and $N\ge0$; in the matrix image this is the pair of eigenvalues $s_0\pm\lvert\vec s\rvert\ge0$. On the trace-one slice $2s_0=1$ this is the closed unit ball $\lvert\vec s_{\mathrm B}\rvert\le1$. The interior is the mixed states, the boundary sphere is the pure states (rank-one idempotents), and the centre is the maximally mixed state. The cone is the orbit of the density matrices under the congruence group; the ball is the slice of the cone by the affine hyperplane of trace one.

## Summary

- On the informational slice the four forms collapse to two: $P=H=s_0^{2}+\lvert\vec s\rvert^{2}$ and $N=s_0^{2}-\lvert\vec s\rvert^{2}$, with $\mathrm{Kr}=-N$.
- The Gram matrices in $(e_t,i\vec e_x,i\vec e_y,i\vec e_z)$ are diagonal with inertias $(4,0)$, $(1,3)$, $(4,0)$, $(3,1)$; the N-null cone is the zero-divisor cone for the two indefinite forms and $\{0\}$ for the two definite ones.
- $H$ is the only positive-definite form and the only norm in the analytic sense; it is not multiplicative.
- $N$ is the unique multiplicative quadratic form; it is indefinite and vanishes on the pure-state sphere, so it is not a norm in the analytic sense.
- On the state slice $2\,\mathrm{Sc}=1$: $N=\tfrac14(1-\lvert\vec s_{\mathrm B}\rvert^{2})$, $2H=\mathrm{tr}\,\tilde\rho_\Psi^{2}$, and the positivity cone is the closed unit ball $\lvert\vec s_{\mathrm B}\rvert\le1$.
- The state slice is the affine hyperplane $2\,\mathrm{Sc}=1$, not a level set of $N$; the mass shell of the material sector is the level $N=-m^{2}$.
- The congruence group with $N(\tilde U)=\pm1$ preserves $N$; the unitary subgroup preserves $H$.
- $H+N=2s_0^{2}$ and $H-N=2\lvert\vec s\rvert^{2}$, so $(H,N)$ are coordinates on the slice; the N-null cone $N=0$ cuts the state slice in the pure-state sphere.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $P,N,H,\mathrm{Kr}$ | the four forms: plain, quaternionic, Hermitian, Krein |
| $\tilde Q_\Psi=s_0e_t+i\vec s$ | an informational element |
| $\tilde\rho_\Psi=\tfrac12(e_t+i\vec s_{\mathrm B})$ | the normalised state element |
| $\vec s_{\mathrm B}$ | the Bloch vector, $\lvert\vec s_{\mathrm B}\rvert\le1$ |
| $H=s_0^{2}+\lvert\vec s\rvert^{2}$ | the Hermitian form and the amplitude norm |
| $N=s_0^{2}-\lvert\vec s\rvert^{2}$ | the quaternionic norm, the determinant |
| $\mathrm{Kr}=-N$, $P=H$ | the Krein and plain forms on the slice |
| $\mathcal N_\Psi$ | the zero-divisor cone $\{N=0\}$ |
| $\tilde Q_{\mathrm{id}}(\vec n)$ | the rank-one idempotent, a pure state |

## Further Reading

[The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) owns the forms on the full algebra. [The Polar Decomposition of a Biquaternion](the-polar-decomposition-of-a-biquaternion.html) and [Kr-Regularity and Degeneracy in the Biquaternion Algebra](kr-regularity-and-degeneracy-in-the-biquaternion-algebra.html) read the Hermitian and Krein norms. [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) supplies the cone reading. [The Forms, the Norms and the Mass Shell in the Material Sector](the-forms-the-norms-and-the-mass-shell-in-the-material-sector.html) gives the parallel table on the other slice. [The Four Strata of N-Regularity and Radiality in the Informational Sector](introduction-to-the-n-regular-and-radial-strata-in-the-informational-sector.html) reads the four cells of the partition on this slice.
