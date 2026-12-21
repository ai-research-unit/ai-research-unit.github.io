# __The Centraliser in the Biquaternion Algebra__

## Introduction

The centraliser of an element is the set of elements that commute with it. In the biquaternion algebra it is small and completely determined: for every non-central element it is the plane spanned by $e_t$ and the element itself, of complex dimension two, and its algebra type changes with the discriminant, $\mathbb{C}\times\mathbb{C}$ off the non-radial cone and the dual numbers on it. The central element is the single exception, and it lies on that same cone: there the centraliser is the whole algebra.

The article is the intrinsic half of the element's theory. It gives the centraliser, its type, the double centraliser and the dimension count, and it supplies the uniqueness proof of *The Semisimple–Nilpotent Split of a Biquaternion*: the two parts of the split are polynomials in the element, hence lie in a commutative centraliser, hence commute.

The article is form-free. It uses the product, the coefficients and the square of *The Squaring Map of the Biquaternion Algebra*.

In the Peirce reading of *The Spectral Bases as Peirce Bases*, the Radial centraliser $\mathbb C\times\mathbb C$ is the diagonal subalgebra of the Peirce decomposition at the spectral root, and the defective centraliser is the dual-number algebra spanned by the idempotent sum $e_t$ and the mixed generator $\vec Q$. The adapted frame of the defective case is an adapted Peirce pair, with $\vec Q\in\mathbb B_{+-}$; the Peirce basis of that pair is the Jordan basis.

## The Definition

For $\tilde Q\in\mathbb{B}$ the **centraliser** is

$$
C(\tilde Q)=\{\tilde X\in\mathbb{B}:\ \tilde X\tilde Q=\tilde Q\tilde X\},
$$

a unital complex subalgebra of $\mathbb{B}$ containing $\tilde Q$ and the centre $\mathbb{C}e_t$. The **double centraliser** is $C(C(\tilde Q))$.

Two elementary facts are used below.

- $C(\tilde Q)$ is a subalgebra: the sum and the product of two elements that commute with $\tilde Q$ commute with $\tilde Q$.
- $\mathbb{C}[\tilde Q]=\operatorname{span}\{e_t,\tilde Q\}\subseteq C(\tilde Q)$, with equality exactly when the two spaces have the same dimension.

## The Centraliser on the Four Strata

**The table has four rows and the four strata are its rows.** On $\Sigma_{11}$ and $\Sigma_{01}$ the discriminant is non-zero and the centraliser is $\mathbb{C}\times\mathbb{C}$; on the whole of $\Sigma_{10}$ and $\Sigma_{00}$ the discriminant vanishes and the centraliser is the algebra at the centre and the dual numbers elsewhere. In every case the centraliser contains $\mathbb{C}[\tilde Q]=\operatorname{span}\{e_t,\tilde Q\}$; its dimension is two off the centre and four at the centre, and its type off the centre is decided by the discriminant.

**First case: Radial, $B^2\neq0$.** Then the minimal polynomial of $\tilde Q$ is

$$
p_{\tilde Q}(X)=(X-Q_t)^2+B^2,
$$

of degree two with distinct roots $\lambda_\pm=Q_t\pm iB$. In the matrix model $\tilde Q$ is a $2\times2$ matrix whose minimal polynomial has degree two, equal to the size of the matrix: it is **nonderogatory**. The commutant of a nonderogatory matrix is the algebra of polynomials in it, so

$$
C(\tilde Q)=\mathbb{C}[\tilde Q]\cong\mathbb{C}[X]/(p_{\tilde Q})\cong\mathbb{C}\times\mathbb{C},
$$

of complex dimension two. The isomorphism is the pair of evaluations at the two eigenvalues, $\tilde X\mapsto(\tilde X(\lambda_+),\tilde X(\lambda_-))$.

**Second case: Non-Radial and central, $B^2=0$ and $\vec Q=0$.** The condition $\vec Q=0$ is exactly $\tilde Q=Q_te_t$, with $Q_t$ arbitrary: this is the whole scalar line, the vertex of the non-radial cone, and it contains the origin. The element is central, so it commutes with everything:

$$
C(\tilde Q)=\mathbb{B},\qquad C(C(\tilde Q))=\mathbb{C}e_t .
$$

Its minimal polynomial is $X-Q_t$, of degree one, so the matrix is derogatory and $C(\tilde Q)\neq\mathbb{C}[\tilde Q]$: the polynomial algebra is the scalar line itself, of complex dimension one, while the centraliser has dimension four. The double centraliser is the centre, not the element: the central element carries no information.

**Third case: Non-Radial and non-central, $B^2=0$ and $\vec Q\neq0$.** Write $\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}=\vec Q\neq0$ and $\vec Q_{\mathrm{nil}}^2=0$. The minimal polynomial is $(X-Q_t)^2$, of degree two, so the matrix is again nonderogatory, and

$$
C(\tilde Q)=\mathbb{C}[\tilde Q]\cong\mathbb{C}[X]/((X-Q_t)^2)\cong\mathbb{C}[\varepsilon]/(\varepsilon^2),
$$

the **dual numbers**, of complex dimension two. The isomorphism sends $\varepsilon$ to $\vec Q_{\mathrm{nil}}=\tilde Q-Q_te_t$.

The four strata are exhaustive: $\Sigma_{11}$ and $\Sigma_{01}$ have $B^2\neq0$, and the two halves of $\Sigma_{10}$ and of $\Sigma_{00}$ are the conditions $\vec Q=0$ (central) and $\vec Q\neq0$ (non-central). In every non-central case the centraliser is two-dimensional, and the type is decided by the discriminant: $\mathbb{C}\times\mathbb{C}$ off the cone, the dual numbers on it. The central case is the whole algebra.

| stratum | element | $C(\tilde Q)$ | type | complex dimension |
|---|---|---|---|---|
| $\Sigma_{11}$ | non-central | $\mathbb{C}[\tilde Q]$ | $\mathbb{C}\times\mathbb{C}$ | $2$ |
| $\Sigma_{01}$ | non-central | $\mathbb{C}[\tilde Q]$ | $\mathbb{C}\times\mathbb{C}$ | $2$ |
| $\Sigma_{10}$ | $\vec Q=0$: $Q_te_t$; $\vec Q\neq0$: $Q_te_t+\vec N$ | $\mathbb{B}$; $\mathbb{C}[\tilde Q]$ | the algebra; dual numbers | $4$; $2$ |
| $\Sigma_{00}$ | $\vec Q=0$: the origin; $\vec Q\neq0$: $\vec N$ | $\mathbb{B}$; $\mathbb{C}[\tilde Q]$ | the algebra; dual numbers | $4$; $2$ |

**The equality $C(\tilde Q)=\mathbb{C}[\tilde Q]$ is the statement that the element is nonderogatory**, and it fails only at the centre, $B^2=0$ with $\vec Q=0$, where the minimal polynomial has degree one while the algebra has dimension four.

## The Double Centraliser

For a non-central element, $C(\tilde Q)=\mathbb{C}[\tilde Q]$ is commutative and equals its own centraliser:

$$
C(C(\tilde Q))=C(\mathbb{C}[\tilde Q])=\mathbb{C}[\tilde Q]=C(\tilde Q).
$$

For the central element, $C(\tilde Q)=\mathbb{B}$ and $C(\mathbb{B})=\mathbb{C}e_t$. The two cases are the two extremes of the double-centraliser theorem: the bicommutant of a subalgebra of a matrix algebra is the subalgebra itself when the subalgebra is its own bicommutant, and the centre is the fixed point of the operation.

The double centraliser is the algebra-side statement of the module classification: the endomorphism ring of the simple module is $\mathbb{C}$, and the double centraliser of $\mathbb{C}$ is $\mathbb{B}$. The module form is *The Category of Modules in the Biquaternion Algebra*.

## The Uniqueness of the Split

The centraliser is what makes the semisimple–nilpotent split unique.

Let $\tilde Q=\tilde Q_s+\vec Q_{\mathrm{nil}}$ with $\tilde Q_s$ semisimple, $\vec Q_{\mathrm{nil}}$ nilpotent and $\tilde Q_s\vec Q_{\mathrm{nil}}=\vec Q_{\mathrm{nil}}\tilde Q_s$. Both $\tilde Q_s$ and $\vec Q_{\mathrm{nil}}$ are polynomials in $\tilde Q$ by the Chinese-remainder construction on the two eigenvalues, and $\vec Q_{\mathrm{nil}}$ has zero constant term; hence both lie in $\mathbb{C}[\tilde Q]=C(\tilde Q)$. The centraliser is commutative, so any two such decompositions commute, and their semisimple and nilpotent parts agree by the uniqueness of the Jordan decomposition in a commutative algebra.

The two explicit cases are these.

- $B^2\neq0$: $\tilde Q$ is semisimple already, so $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$.
- $B^2=0$: $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$, so $\tilde Q_s=Q_te_t$ and $\vec Q_{\mathrm{nil}}=\vec Q$. This covers both halves of the cone; at the centre $\vec Q=0$ and the nilpotent part vanishes.

The split is read on the four strata: the potency names are apotent on $\Sigma_{11}$, scaled unipotent on $\Sigma_{10}$, scaled idempotent on $\Sigma_{01}$, and nilpotent on $\Sigma_{00}$; the central conditions $\vec Q=0$ in $\Sigma_{10}$ and at the origin in $\Sigma_{00}$ have $\tilde Q_s=\tilde Q$ and vanishing nilpotent part. *Semisimple* is the property $\tilde Q_s=\tilde Q$, not a stratum label. The split, with the corner pattern, is stated in *The Semisimple–Nilpotent Split of a Biquaternion*.

## Summary

- $C(\tilde Q)=\{\tilde X:\tilde X\tilde Q=\tilde Q\tilde X\}$ is a unital subalgebra containing $\tilde Q$.
- If $B^2\neq0$, then $C(\tilde Q)=\mathbb{C}[\tilde Q]\cong\mathbb{C}\times\mathbb{C}$, of complex dimension two.
- If $B^2=0$ and $\tilde Q=Q_te_t$ is central, then $C(\tilde Q)=\mathbb{B}$ and $C(C(\tilde Q))=\mathbb{C}e_t$.
- If $B^2=0$ and $\tilde Q$ is non-central, then $C(\tilde Q)=\mathbb{C}[\tilde Q]\cong\mathbb{C}[\varepsilon]/(\varepsilon^2)$, the dual numbers, of complex dimension two.
- The double centraliser of a non-central element is its centraliser.
- The parts of the semisimple–nilpotent split are polynomials in the element, hence lie in the commutative centraliser; this is the uniqueness proof.

## Summary of Notation

| symbol | meaning |
|---|---|
| $C(\tilde Q)$ | the centraliser of $\tilde Q$ |
| $\mathbb{C}[\tilde Q]=\operatorname{span}\{e_t,\tilde Q\}$ | the polynomial algebra of $\tilde Q$ |
| $\mathbb{C}[\varepsilon]/(\varepsilon^2)$ | the dual numbers |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the characteristic quadratic and the four strata.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant and the two eigenvalues.
- [The Semisimple–Nilpotent Split](the-semisimple-nilpotent-split-of-a-biquaternion.html), for the decomposition.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the centraliser as the diagonal Peirce part on the Radial pair and the dual-number algebra on the defective part.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the Peirce basis and the corner rule.
