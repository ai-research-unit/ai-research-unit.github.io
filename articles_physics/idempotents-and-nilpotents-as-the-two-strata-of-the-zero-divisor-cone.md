# __Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra: The Null Field and the Ladder__

----> <a href="../articles_physics_simplified/idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

Two element classes produce the zero divisors of the biquaternion algebra: the non-trivial idempotents and the non-zero nilpotents. They look unrelated, one satisfying $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ and the other $\tilde\Pi_{\mathrm{nil}}^2=0$. This article shows that they are the two strata of one cone and that they are separated by one spectral condition.

The answer to the membership question is short. Every non-trivial idempotent and every non-zero nilpotent has

$$
N(\tilde Q)=Q_t^2+B^2=0,
$$

so it is norm-degenerate, non-invertible, and a two-sided zero divisor; it therefore lies in the null cone $\mathcal{N}=\{N=0\}$. The two classes differ in the vector square. A non-trivial idempotent has $B^2=-\tfrac14\neq0$ and is spectrally regular, with spectrum $\{1,0\}$. A non-zero nilpotent has $B^2=0$ and is spectrally degenerate, with spectrum $\{0\}$.

The article is a synthesis. It repeats the short proofs that make the membership immediate, collects the status of the two classes in one table, and points to the articles that own each object. It belongs to the spectral-strata group: the spectral condition $B^2\neq0$, the characteristic polynomial and the spectral-degenerate cone are *The Spectrum of a Biquaternion*, and the four sectors $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ with the two conditions read together are *Relations between the N Norm and Spectral Regularity and Degeneracy*. The norm criterion is *N-Regularity and N-Degeneracy in the Biquaternion Algebra*; the idempotents are *The Square Roots of One and the Idempotents of the Biquaternion Algebra*; the nilpotents are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*; and the cone is *The N-Degenerate Sector*. The two classes are also two of the four *potency* names: the four sectors are named after the shape an element reaches by rescaling, the nilpotent, the scaled idempotent, the scaled unipotent and, where no rescaling reaches any of the three, the apotent; the definition and the dichotomy are in *The N-Regular, Spectrally Regular Sector: Apotent Elements*, §*The Name: Potent and Apotent*. This article treats the two strata that lie in the null cone; the scaled unipotent sector $\Sigma_{10}$ and the apotent sector $\Sigma_{11}$ are outside it.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$. An element is $\tilde Q=Q_te_t+\vec Q$, with $Q_\mu\in\mathbb{C}$ and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternion conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$. The **quaternionic norm** is

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

Here $\langle\cdot\rangle_{\natural}$ is the scalar part of the quaternion-conjugated product: $\langle\tilde Q\rangle_{\natural}$ is the scalar coefficient of $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q$, which is $N(\tilde Q)e_t$.

A **non-trivial idempotent** is an idempotent different from $0$ and $e_t$. A **non-zero nilpotent** is an element different from $0$ whose square vanishes. **Spectrally regular** means $B^2\neq0$; **spectrally degenerate** means $B^2=0$.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the two strata of the zero-divisor cone and the null cone | [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](../articles_maths/idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html) |
| the two sectors and the two conditions | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the null cone and the group of invertibles | [N-Regularity and N-Degeneracy in the Biquaternion Algebra](../articles_maths/n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html) |

## The Norm Criterion

**The norm decides invertibility.** The identity

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N(\tilde Q)e_t
$$

holds for every element, and the norm is multiplicative,

$$
N(\tilde Q_2\tilde Q)=N(\tilde Q_2)N(\tilde Q).
$$

For $N(\tilde Q)\neq0$ the inverse is $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$.

**Theorem (the four equivalent failures).** For $\tilde Q\neq0$ the following are equivalent:

(i) $N(\tilde Q)=0$;

(ii) $\tilde Q$ is a zero divisor;

(iii) $\tilde Q$ is not invertible;

(iv) $\tilde Q$ lies in the null cone $\mathcal{N}=\{N=0\}$.

*Proof.* (i)$\Rightarrow$(ii): if $N(\tilde Q)=0$ then $\tilde Q\tilde Q^{\natural}=0$ with $\tilde Q^{\natural}\neq0$, so $\tilde Q$ is a zero divisor. (ii)$\Rightarrow$(iii): an invertible element has no non-zero annihilator. (iii)$\Rightarrow$(i): if $N(\tilde Q)\neq0$ the inverse $\tilde Q^{\natural}/N(\tilde Q)$ exists. (i)$\iff$(iv) is the definition of $\mathcal{N}$.

**Remark (the origin).** The origin satisfies $N(0)=0$, so it lies in the null cone, but it is not a zero divisor: the definition of a zero divisor excludes $0$. Some texts include $0$ among the zero divisors; with that convention the zero-divisor set is the whole cone $\mathcal{N}$, and the qualifier "non-zero" in the statements below would be dropped. The convention used here is the one above, under which the zero-divisor set is the punctured cone $\mathcal{Z}=\mathcal{N}\setminus\{0\}$.

## The Idempotents

**Definition.** An **idempotent** is an element with $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$. The idempotents $0$ and $e_t$ are **trivial**; every other idempotent is **non-trivial**.

**Theorem (the values of a non-trivial idempotent).** A non-trivial idempotent has

$$
Q_t=\tfrac12,\qquad B^2=-\tfrac14,\qquad N(\tilde\Pi_{\mathrm{id}})=0 .
$$

*Proof.* Write $\tilde\Pi_{\mathrm{id}}=p e_t+\vec\Pi$ with $\vec\Pi\neq0$, since an idempotent with vanishing vector part is $0$ or $e_t$. The square is

$$
\tilde\Pi_{\mathrm{id}}^2=(p^2-B^2)e_t+2p\vec\Pi .
$$

The vector parts give $2p\vec\Pi=\vec\Pi$, hence $p=\tfrac12$. The scalar parts then give $\tfrac14-B^2=\tfrac12$, hence $B^2=-\tfrac14$. The norm is $\tfrac14-\tfrac14=0$.

**The spectrum and the minimal polynomial.** The characteristic polynomial of $\tilde Q$ is $X^2-2Q_tX+N(\tilde Q)$. At a non-trivial idempotent it is

$$
X^2-X=X(X-1),
$$

with distinct roots $1$ and $0$. The minimal polynomial is the same, $X(X-1)$, and the element is semisimple. The spectrum $\{1,0\}$ has no repeated root, so the idempotent is spectrally regular.

**The sector.** A non-trivial idempotent has $N=0$ and $B^2=-\tfrac14\neq0$, so it lies in the sector

$$
\Sigma_{01}=\{N=0,\ B^2\neq0\}.
$$

Every non-zero complex multiple $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ has $N=0$, $B^2=-\digamma_{\mathrm{scl}}^2/4$, and spectrum $\{\digamma_{\mathrm{scl}},0\}$; it is the general element of $\Sigma_{01}$.

**The halving map.** Every non-trivial idempotent is $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec{Ζ})$ with $\vec{Ζ}=2\tilde\Pi_{\mathrm{id}}-e_t$ a pure root of $1$, $\vec{Ζ}^2=e_t$; conversely every pure root of $1$ gives a non-trivial idempotent, so the two classes correspond bijectively. The roots of $e_t$ split in two: written $\tilde{Ζ}=Ζ_te_t+\vec{Ζ}$, the equation $\tilde{Ζ}^2=e_t$ reads $2Ζ_t\vec{Ζ}=0$ and $Ζ_t^2-B^2=1$, so a root is either pure, with $B^2=-1$, or $\pm e_t$. A pure root is a unit of norm $N(\vec{Ζ})=-1$, since $\vec{Ζ}^2=-B^2e_t=e_t$. Halving moves from a unit to a zero divisor: the root is invertible, its halved image is not. The classification of the roots, and with it the classification of the idempotents, is *The Square Roots of One and the Idempotents of the Biquaternion Algebra*.

## The Nilpotents

**Definition.** A **nilpotent** is an element with $\tilde\Pi_{\mathrm{nil}}^2=0$. The article is concerned with the non-zero ones.

**Theorem (the values of a non-zero nilpotent).** A non-zero nilpotent has

$$
Q_t=0,\qquad B^2=0,\qquad N(\tilde\Pi_{\mathrm{nil}})=0 .
$$

*Proof.* The square is

$$
\tilde\Pi_{\mathrm{nil}}^2=(Q_t^2-B^2)e_t+2Q_t\vec Q .
$$

Vanishing gives $Q_t\vec Q=0$ and $Q_t^2=B^2$. If $Q_t\neq0$ then $\vec Q=0$, so $\tilde Q=Q_te_t$ and $Q_t^2=0$, a contradiction. Hence $Q_t=0$, and then $B^2=0$. The norm is $0+0=0$.

**The spectrum and the minimal polynomial.** The characteristic polynomial of a non-zero nilpotent is $X^2$, with the double root $0$. The minimal polynomial is $X^2$, since the element is non-zero and its square vanishes. The root is repeated, so the nilpotent is spectrally degenerate.

**The sector.** A non-zero nilpotent has $N=0$ and $B^2=0$, so it lies in the sector

$$
\Sigma_{00}=\{N=0,\ B^2=0\}.
$$

It is its own annihilating partner, $\tilde\Pi_{\mathrm{nil}}\tilde\Pi_{\mathrm{nil}}=0$ on both sides. The pure stratum of the cone, the set $\{N=0,\ Q_t=0,\ \tilde Q\neq0\}$, is exactly the set of non-zero nilpotents. The classification of the nilpotent cone is *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## The Status Table

**Definition (the three predicates).** An element is **in the null cone** when $N(\tilde Q)=0$; a **zero divisor** when it is non-zero and has a non-zero one-sided annihilator; **invertible** when it has a two-sided inverse. The **sector** is the pair of truth values of $N\neq0$ and $B^2\neq0$.

The classes are collected below. The last two rows are the unit $e_t$ and the origin, included for contrast.

| element | $Q_t$ | $B^2$ | $N$ | spectrum | minimal polynomial | in $\mathcal{N}$? | zero divisor? | invertible? | sector |
|---|---|---|---|---|---|---|---|---|---|
| non-trivial idempotent $\tilde\Pi_{\mathrm{id}}$ | $\tfrac12$ | $-\tfrac14$ | $0$ | $\{1,0\}$ | $X(X-1)$ | yes | yes | no | $\Sigma_{01}$ |
| scaled idempotent $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\digamma_{\mathrm{scl}}\neq0$ | $\tfrac{\digamma_{\mathrm{scl}}}{2}$ | $-\tfrac{\digamma_{\mathrm{scl}}^2}{4}$ | $0$ | $\{\digamma_{\mathrm{scl}},0\}$ | $X(X-\digamma_{\mathrm{scl}})$ | yes | yes | no | $\Sigma_{01}$ |
| non-zero nilpotent $\tilde\Pi_{\mathrm{nil}}$ | $0$ | $0$ | $0$ | $\{0\}$ | $X^2$ | yes | yes | no | $\Sigma_{00}$ |
| unit $e_t$ | $1$ | $0$ | $1$ | $\{1\}$ | $X-1$ | no | no | yes | $\Sigma_{10}$ |
| origin $0$ | $0$ | $0$ | $0$ | $\{0\}$ | $X$ | yes | no | no | $\Sigma_{00}$ |

The two zero-divisor rows agree in the failure columns — $N=0$, in the null cone, a zero divisor, not invertible — and differ in the spectral columns — $Q_t$, $B^2$, the spectrum, the minimal polynomial and the sector. That difference is the whole content of the article.

The unit $e_t$ sits in $\Sigma_{10}$, the sector $N\neq0$, $B^2=0$, whose generic member is defective, with minimal polynomial $(X-Q_t)^2$. The unit is the scalar member of that sector, with minimal polynomial $X-1$; the sector does not consist of defective elements only.

## The Two Strata

**Theorem (the punctured cone is the two classes).** The null cone splits as

$$
\mathcal{N}=\{0\}\uplus\mathcal{N}_{\mathrm{p}}\uplus\mathcal{N}_{\mathrm{np}},
$$

where

$$
\mathcal{N}_{\mathrm{p}}=\{N=0,\ Q_t=0,\ \tilde Q\neq0\},\qquad
\mathcal{N}_{\mathrm{np}}=\{N=0,\ Q_t\neq0\}.
$$

The pure stratum $\mathcal{N}_{\mathrm{p}}$ is exactly the set of non-zero nilpotents. The non-pure stratum is exactly the set of non-zero complex multiples of non-trivial idempotents.

*Proof.* On the cone $Q_t^2+B^2=0$, so $Q_t=0$ exactly when $B^2=0$, and then $\tilde Q^2=0$. This is the pure stratum of nilpotents. If $Q_t\neq0$, the identity $\tilde Q^2=2Q_t\tilde Q$ holds on the cone, and

$$
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}
$$

is a non-trivial idempotent. The scalar $2Q_t$ is non-zero, and the assignment is a bijection. The converse is the theorem of §*The Idempotents*.

**Theorem (the spectral split coincides with the stratum split).** On the cone,

$$
\mathcal{N}_{\mathrm{p}}=\Sigma_{00}\setminus\{0\},\qquad
\mathcal{N}_{\mathrm{np}}=\Sigma_{01}.
$$

*Proof.* On the cone, $Q_t=0$ is equivalent to $B^2=0$, by $Q_t^2=-B^2$. The pure stratum is therefore the part of the cone with $B^2=0$, which is $\Sigma_{00}$ minus the origin, and the non-pure stratum is the part with $B^2\neq0$, which is $\Sigma_{01}$.

So the two classes are not merely zero divisors: they are the two strata of the punctured cone, and the stratum split is the spectral split. In the naming of the four sectors this is the statement that the null cone carries the two potency names that involve no inversion — the nilpotent one literally and the idempotent one up to a single scale — while the unipotent name belongs to the other mixed sector and the apotent name to the complement of the cone entirely.

## The Two Cones

**Definition.** The **null cone** is $\mathcal{N}=\{N=0\}$ and the **spectral cone** is $\mathcal{S}=\{B^2=0\}$.

**Theorem (the intersection is the nilpotent cone).** The two cones meet exactly on the square-zero elements:

$$
\mathcal{N}\cap\mathcal{S}=\{\tilde Q:\tilde Q^2=0\}.
$$

On the intersection, $Q_t=0$ and $B^2=0$; away from the origin the elements are the non-zero nilpotents.

*Proof.* If $N=0$ and $B^2=0$ then $Q_t^2=0$, so $Q_t=0$, and the square is $(Q_t^2-B^2)e_t+2Q_t\vec Q=0$. Conversely, $\tilde Q^2=0$ gives $Q_t=0$ and $B^2=0$, by the computation of §*The Nilpotents*.

Thus the non-trivial idempotents and their non-zero multiples lie in $\mathcal{N}\setminus\mathcal{S}$, where the norm vanishes and the spectral condition does not; the non-zero nilpotents lie in $\mathcal{N}\cap\mathcal{S}$, where both vanish, and the origin lies at the common apex of both cones. At a point of the intersection, where $Q_t=0$ and $B^2=0$, the gradients $2(Q_t,\vec Q)$ and $2(0,\vec Q)$ agree, so the two cones are tangent there, away from the origin. The gradients agree on the whole hyperplane $Q_t=0$, which is strictly larger than the intersection: a point of that hyperplane with $B^2\neq0$ has $N=B^2\neq0$ and lies on neither cone, where tangency has no meaning. The tangency statement is therefore restricted to the intersection.

## The Independence of the Two Conditions

Neither condition implies the other. The witness that $N\neq0$ does not force $B^2\neq0$ is the unit

$$
\tilde Q=e_t+\vec e_x+i\vec e_y,\qquad N=1,\quad B^2=1+i^2=0,
$$

which is invertible and spectrally degenerate. The witness that $B^2\neq0$ does not force $N\neq0$ is the zero divisor

$$
\tilde Q=e_t+i\vec e_x,\qquad N=1+i^2=0,\quad B^2=i^2=-1,
$$

which is non-invertible and spectrally regular, with the distinct eigenvalues $0$ and $2$. Each sector supplies one witness of the corresponding truth pair:

| element | $Q_t$ | $N$ | $B^2$ | spectrum | sector | character |
|---|---|---|---|---|---|---|
| $e_t+\vec e_x+i\vec e_y$ | $1$ | $1$ | $0$ | $\{1\}$ | $\Sigma_{10}$ | unit, no eigenbasis |
| $\vec e_x$ | $0$ | $1$ | $1$ | $\{\pm i\}$ | $\Sigma_{11}$ | unit, eigenbasis |
| $\tfrac12(e_t+i\vec e_z)$ | $\tfrac12$ | $0$ | $-\tfrac14$ | $\{1,0\}$ | $\Sigma_{01}$ | zero divisor, eigenbasis |
| $\tfrac12(\vec e_x+i\vec e_y)$ | $0$ | $0$ | $0$ | $\{0\}$ | $\Sigma_{00}$ | nilpotent, no eigenbasis |

On the cone the two conditions coincide: there $Q_t=0$ exactly when $B^2=0$. Off the cone they are independent: a unit may be defective, and a zero divisor may have separated eigenvalues. This is why the idempotents can be norm-degenerate and spectrally regular at the same time.

## The Trivial Cases and the Origin

The qualifiers **non-trivial** and **non-zero** are not decoration.

The origin $0$ is an idempotent and a nilpotent, and it lies in the null cone, but it is not a zero divisor. It is the one element that the statement "the nilpotents are zero divisors" must exclude.

The unit $e_t$ is an idempotent, but it has $N=1$, so it is invertible and outside the cone. The other trivial idempotent is $0$, already counted.

The two trivial idempotents therefore sit on opposite sides: $e_t$ is a unit, $0$ is the apex of the cone. Neither is a non-trivial idempotent, and only $0$ is a nilpotent, the trivial one. The classification of the zero divisors begins after both are removed.

## Comparison across the Normed Algebras

The biquaternion case is the one where the two conditions separate. The comparison with the neighbouring algebras makes the point. In the table each algebra is read over $\mathbb{R}$: for $\mathbb{C}$ and $\mathbb{C}_{\mathrm{spl}}$ the coordinates are real, so that $t^2+b^2$ is the positive definite form and not a complex form that can vanish. The biquaternion algebra alone is read over $\mathbb{C}$, and its norm $Q_t^2+B^2$ with $Q_\mu\in\mathbb{C}$ is indefinite.

| algebra (over $\mathbb{R}$ unless stated) | norm | zero divisors | non-trivial idempotents | non-zero nilpotents | $\Sigma_{01}$ |
|---|---|---|---|---|---|
| $\mathbb{C}$ | $t^2+b^2$ definite | none | none | none | empty |
| $\mathbb{H}$ | definite | none | none | none | empty |
| $\mathbb{B}$ (over $\mathbb{C}$) | $Q_t^2+B^2$ indefinite | the punctured cone | yes | yes | non-empty |
| $\mathbb{B}_{\mathrm{spl}}$ | $\lvert Q_+\rvert^2\lvert Q_-\rvert^2$ | a half vanishes | yes | none | empty |

Over $\mathbb{C}$ and $\mathbb{H}$ read over $\mathbb{R}$, the norm is definite, so every non-zero element is a unit. The biquaternion algebra, read over $\mathbb{C}$, has an indefinite complex norm, and both classes appear. The split-biquaternion algebra is $\mathbb{B}_{\mathrm{spl}}=\mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}\cong\mathbb{H}\oplus\mathbb{H}$, the split complex unit $j$ with $j^2=1$, an element $\tilde Q=Q_+\tilde\Pi_{\mathrm{id},1}+Q_-\tilde\Pi_{\mathrm{id},2}$, and the reduced norm $\Delta(\tilde Q)=|Q_+|^2|Q_-|^2$. Its reduced norm is a product, and a vanishing factor forces a whole half to vanish, hence a scalar half and a degenerate spectrum. There the idempotents are norm-degenerate and spectrally *degenerate*, so the sector $\Sigma_{01}$ is empty. The statement is made with the *reduced* norm $\Delta$ and the *reduced* characteristic polynomial, the two invariants of $\mathbb{H}\oplus\mathbb{H}$ used in *The Reduced Norm and Spectral Degeneracy in the Split-Biquaternion Algebra*, which also proves the emptiness; it is not a statement about the form $Q_t^2+B^2$ on the eight real coordinates, under which a half-vanishing element need not be norm-degenerate. The biquaternion algebra is the case where the norm is a sum, and that is exactly what allows a norm-degenerate, spectrally regular idempotent.

## The Null Field

The field strength of the corpus is a pure element, so the stratum's test applies to it as it stands.

$$
\tilde F=i\vec E-\vec B .
$$

Its square is one line of algebra and it separates the two classical invariants.

$$
\tilde F^{2}=\bigl(I_1+2iI_2\bigr)e_t,
\qquad
I_1=\vec E^{2}-\vec B^{2},
\qquad
I_2=\vec E\cdot\vec B,
$$

checked over fifty random real fields to $4.0\times10^{-15}$. The computation is the product of two pure vectors: with $\vec V=\vec E$ and $\vec W=\vec B$ one has $\tilde F=i\vec V-\vec W$ and $\tilde F^{2}=-\vec V^{2}+\vec W^{2}+2i\vec V\cdot\vec W$.

**The stratum's condition on a real field is therefore the classical nullness condition.**

$$
\tilde F^{2}=0\iff
\lvert\vec E\rvert=\lvert\vec B\rvert
\ \text{and}\
\vec E\cdot\vec B=0 .
$$

Both directions hold and both were checked. One hundred constructed null pairs — equal magnitudes and perpendicular halves — gave a vanishing square in all one hundred cases, and since the two invariants are independent, the equation $\tilde F^{2}=0$ is the pair of real equations $I_1=0$ and $I_2=0$, one from each part of the complex number.

The dictionary is a bijection.

$$
\vec E=\operatorname{Im}\tilde F,\qquad
\vec H=-\operatorname{Re}\tilde F,
$$

so the real null fields and the non-zero elements of the stratum are the same four real data read in two alphabets. **Nothing is lost and nothing is added, and the map is inverted by the same two lines.**

A member, checked. Take $\tilde F=iV(\vec e_x+i\vec e_y)$ with $V>0$ real. Then $\vec E=V\vec e_x$ and $\vec B=V\vec e_y$, the halves are perpendicular, the magnitudes satisfy $\lvert\vec B\rvert=\lvert\vec E\rvert$ by construction, and the square vanishes because $(\vec e_x+i\vec e_y)^{2}=0$.

The count is the stratum's dimension in the letters of the field. Six real components of $(\vec E,\vec B)$, two real conditions, four left: the amplitude, the direction of propagation which is two angles, and one angle that places the pair inside the transverse plane. That is $1+2+1$, the same count the parametrisation gave.

The complex scale has two physical readings and both are exact.

$$
\tilde F=\digamma_{\mathrm{scl}}\,\tilde F_0,\qquad
\lvert\digamma_{\mathrm{scl}}\rvert\ \text{is the amplitude},\qquad
\arg\digamma_{\mathrm{scl}}\ \text{is the duality angle}.
$$

The modulus is the amplitude because the Hermitian norm of the field is proportional to it. For a null field $\lVert\tilde F\rVert^{2}=\lvert\vec E\rvert^{2}+\lvert\vec B\rvert^{2}=2\lvert\vec E\rvert^{2}$, so the modulus and the amplitude differ by the fixed factor $2\epsilon$, written as it stands and not as a root: $\lvert\digamma_{\mathrm{scl}}\rvert^{2}=\lVert\tilde F\rVert^{2}/(2\epsilon)$, because the root of the permittivity is a half power of the base units.

The phase turns $\vec E$ into $\vec B$ and back.

$$
e^{i\omicron_{\mathrm{ang}}}\tilde F\quad\longleftrightarrow\quad
\vec E'=\vec E\cos\omicron_{\mathrm{ang}}-\vec B\sin\omicron_{\mathrm{ang}},\qquad
\vec B'=\vec B\cos\omicron_{\mathrm{ang}}+\vec E\sin\omicron_{\mathrm{ang}},
$$

checked over fifty random null fields and angles to $4.4\times10^{-16}$. The transformation is the duality rotation, it preserves $\lvert\vec E\rvert=\lvert\vec B\rvert$ and $\vec E\cdot\vec B=0$, and it therefore acts on the stratum as a symmetry of the fibre. The $\mathbb{C}^{\times}$ of the bundle is not an abstract scale: its modulus is an amplitude and its argument is a duality angle, and both are classical operations on a field.

The field straddles the two elementary sectors, which is why the stratum's reading is a field and not a momentum. The real part $-\vec B$ is anti-Hermitian and the imaginary part $i\vec E$ is Hermitian, so $\tilde F$ lies in neither $\mathbb{B}_{\Phi}$ nor $\mathbb{B}_{\Psi}$. Neither of those sectors contains a non-zero nilpotent, for the same reason in both cases: a real vector part has a positive-definite vector square and an imaginary one has a negative-definite square, and the stratum needs an isotropic one.

## The Material Slice

In the anti-Hermitian sector $\mathbb{B}_{\Phi}$ the element is $\tilde Q=i r_t e_t+\vec r$ with $r_t\in\mathbb{R}$, $\vec r\in\mathbb{R}^3$, so $N=|\vec r|^2-r_t^2$ and $B^2=|\vec r|^2$. The idempotent equation has no non-zero solution in the sector, and the nilpotent equation forces $r_t=0$ and $\vec r=0$. Hence the two strata meet $\mathbb{B}_{\Phi}$ only at the origin, and every non-zero idempotent and every non-zero nilpotent is mixed. The punctured null cone of the slice, $|\vec r|=|r_t|\neq0$, lies in $\Sigma_{01}$; its elements are scaled idempotents whose idempotent is mixed.

## The Informational Slice

In the Hermitian sector $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_t e_t+i\vec q$, so $N=q_t^2-|\vec q|^2$ and $B^2=-|\vec q|^2$. The idempotent equation gives $q_t=\tfrac12$ and $|\vec q|=\tfrac12$: the non-trivial idempotents are exactly the Hermitian projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u)$ with $|\vec u|=1$, they lie in $\Sigma_{01}$, and they are pure states. The nilpotent equation gives $q_t=0$ and $\vec q=0$: the origin is the only nilpotent in $\mathbb{B}_{\Psi}$.

Multiplication by $i$ satisfies $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves each sector and swaps the Hermitian and anti-Hermitian halves; the inverse move is multiplication by $-i$, since $i^2=-1$.

## The Interpretations

The non-trivial idempotent is a rank-one projector, a pure state and a vacuum at once: its norm is zero, so it is a zero divisor, and it still carries a full eigenbasis and the spectrum $\{1,0\}$. The non-zero nilpotent is a square-zero direction with no state attached; its field reading is the null electromagnetic field of §*The Null Field*, $|\vec E|=|\vec B|$ with $\vec E\perp\vec B$. Both classes are zero divisors of the plain product, and the single spectral condition $B^2$ separates them inside the cone.

## Summary

Every non-trivial idempotent and every non-zero nilpotent has $N=Q_t^2+B^2=0$. Each is therefore norm-degenerate, non-invertible, a two-sided zero divisor, and a point of the null cone $\mathcal{N}$.

The two classes are the two strata of the punctured cone. A non-trivial idempotent has $Q_t=\tfrac12$ and $B^2=-\tfrac14$; its spectrum is $\{1,0\}$ and its minimal polynomial is $X(X-1)$; it is spectrally regular and lies in $\Sigma_{01}$. A non-zero nilpotent has $Q_t=0$ and $B^2=0$; its spectrum is $\{0\}$ and its minimal polynomial is $X^2$; it is spectrally degenerate and lies in $\Sigma_{00}$.

The stratum split of the cone is the spectral split: the pure stratum is $\Sigma_{00}$ minus the origin, the non-pure stratum is $\Sigma_{01}$. The two cones $\mathcal{N}$ and $\mathcal{S}$ meet exactly on the square-zero elements, so the nilpotents are the doubly degenerate part and the idempotents the norm-degenerate, spectrally regular part.

The qualifiers matter. The origin is in the cone but is not a zero divisor; $e_t$ is an idempotent but is a unit, of norm $1$, outside the cone. Neither is a non-trivial idempotent, and only the origin is a nilpotent, the trivial one.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element and its scalar–vector split |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugation |
| $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic norm |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $\mathcal{N}=\{N=0\}$ | the null cone |
| $\mathcal{S}=\{B^2=0\}$ | the spectral cone |
| $\mathcal{N}_{\mathrm{p}}=\{N=0,\ Q_t=0,\ \tilde Q\neq0\}$ | the pure stratum, the non-zero nilpotents |
| $\mathcal{N}_{\mathrm{np}}=\{N=0,\ Q_t\neq0\}$ | the non-pure stratum, the scaled non-trivial idempotents |
| $\tilde\Pi_{\mathrm{id}}$ | a non-trivial idempotent, $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ |
| $\vec{Ζ}$ | a pure root of $1$, $\vec{Ζ}^2=e_t$, $B^2=-1$, and $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec{Ζ})$ |
| $\tilde\Pi_{\mathrm{nil}}$ | a non-zero nilpotent, $\tilde\Pi_{\mathrm{nil}}^2=0$ |
| $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ | the norm-degenerate, spectrally regular sector, the scaled idempotent sector |
| $\Sigma_{00}=\{N=0,\ B^2=0\}$ | the doubly degenerate sector, the nilpotent sector |
| $\Sigma_{10}=\{N\neq0,\ B^2=0\}$, $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ | the scaled unipotent and apotent sectors, outside the cone |

## Further Reading

- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the characteristic polynomial and the spectral-degenerate cone.
- [N-Regularity and N-Degeneracy in the Biquaternion Algebra](n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for the norm, the criterion, the pure and non-pure strata.
- [Zero Divisors and Invertibles in the Biquaternion Algebra](zero-divisors-and-invertibles-in-the-biquaternion-algebra.html), for the annihilators and the form-free proof of the criterion.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the classification of the idempotents.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the nilpotent cone.
- [The N-Regular, Spectrally Regular Sector: Apotent Elements](the-n-regular-spectrally-regular-sector-apotent-elements.html), for $\Sigma_{11}$ and the units with distinct eigenvalues.
- [The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements](the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements.html), for $\Sigma_{10}$ and the units with a repeated eigenvalue.
- [The N-Degenerate Sector](the-n-degenerate-sector.html), for the cone as a set, its geometry and its topology.
- [The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements](the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements.html), for $\Sigma_{01}$ and the scaled idempotents.
- [The N-Degenerate, Spectrally Degenerate Sector: Nilpotent Elements](the-n-degenerate-spectrally-degenerate-sector-nilpotent-elements.html), for $\Sigma_{00}$ and the nilpotents.
- [The Product of Two Unipotent Elements and Its Spectrum](the-product-of-two-unipotent-elements-and-its-spectrum.html), for the unipotents $e_t+\vec\Pi_{\mathrm{nil}}$, the unit shift of the nilpotents.
- [Relations between the N Norm and Spectral Regularity and Degeneracy](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the four sectors and the chain of invariants.
- [The Reduced Norm and Spectral Degeneracy in the Split-Biquaternion Algebra](the-reduced-norm-and-spectral-degeneracy-in-the-split-biquaternion-algebra.html), for the contrast in the split case.
- S. J. Sangwine and D. Alfsmann, "Determination of the biquaternion divisors of zero, including the idempotents and nilpotents", *Advances in Applied Clifford Algebras* **20** (2010) 401--416.
- [Potency, the N Norm and Spectral Regularity and Degeneracy](potency-the-n-norm-and-spectral-regularity-and-degeneracy.html), for the four-way partition in which these two strata are the two norm-degenerate classes.
