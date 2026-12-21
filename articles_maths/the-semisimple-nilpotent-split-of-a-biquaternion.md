# __The Semisimple–Nilpotent Split of a Biquaternion__

## Introduction

Every element of the biquaternion algebra is the sum of a semisimple element and a nilpotent element that commute, and the sum is unique. The split is the finest decomposition that the product alone determines: it uses no norm, no form, no pairing and no matrix. This article proves the split for $\mathbb{B}$, states it in the idempotent frame supplied by *The Centraliser in the Biquaternion Algebra*, and reads its two realisations, the spectral frame and the defective frame.

The algebra has degree two, so the theorem is short. An element $\tilde Q=Q_te_t+\vec Q$ has characteristic polynomial $(X-Q_t)^2+B^2$, with $B^2=Q_x^2+Q_y^2+Q_z^2$. The cases are read in two steps, first by the discriminant and then by centrality. First $B^2\neq0$: the two roots are distinct and the element is already semisimple. Then $B^2=0$, where the roots coalesce. This second case has two halves: the central half $\vec Q=0$, where the element is scalar; and the non-central half $\vec Q\neq0$, where the element is a scalar part plus a non-zero square-zero vector. Inside the non-radial cone the conditions $\vec Q=0$ and $Q_t=0$ separate the central, unipotent and nilpotent cases; inside the Radial pair the determinant separates the unit from the zero divisor. These are conditions inside the four strata, not additional strata.

The article is the biquaternion case of *Nilpotent Elements and the Jordan–Chevalley Decomposition*, where the general theorem, its uniqueness and its multiplicative form are proved. What is added here is the explicit frame, the corner pattern and the exact list of types. The two frame articles, which contain the constructions, are *The Eigenbasis of a Radial Biquaternion* and *The Jordan Basis of a Non-Radial Biquaternion*; the centraliser is *The Centraliser in the Biquaternion Algebra*. In the Peirce reading of *The Spectral Bases as Peirce Bases*, the adapted frame is a Peirce pair: the spectral frame is the pair of the spectral root and the defective frame is an adapted Peirce pair with $\vec Q\in\mathbb B_{+-}$; the split is read in the corresponding Peirce basis.

**Notation.** An element is $\tilde Q=Q_te_t+\vec Q$, with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, and its quaternion conjugation is $\tilde Q^{\natural}=Q_te_t-\vec Q$. The product is the plain product, associative with unit $e_t$. The scalar part is $\operatorname{Sc}(\tilde Q)=Q_t$, and

$$
B^2=Q_x^2+Q_y^2+Q_z^2,\qquad \vec Q^2=-B^2e_t .
$$

The characteristic polynomial is

$$
p_{\tilde Q}(X)=(X-Q_t)^2+B^2,
$$

and the minimal polynomial is written $m_{\tilde Q}$. An element is **semisimple** when $m_{\tilde Q}$ is squarefree, and **nilpotent** when some power of it is zero. An element is a **zero divisor** when $\tilde Q\neq0$ and some non-zero $\tilde Q_3$ satisfies $\tilde Q\tilde Q_3=0$ or $\tilde Q_3\tilde Q=0$. All three notions are properties of the product alone. The algebra and its conventions are *The Plain Bilinear Product*; the polynomial and its four strata are *The Spectrum of a Biquaternion*.

## The Frame

The split is read in an idempotent frame $\{e,e'\}$ (or the trivial frame $\{e_t\}$), and its uniqueness is read in the centraliser of *The Centraliser in the Biquaternion Algebra*. The two facts are these.

- A non-central element has $C(\tilde Q)=\mathbb{C}[\tilde Q]$, of complex dimension two: $\mathbb{C}\times\mathbb{C}$ when $B^2\neq0$, the dual numbers when $B^2=0$ and $\vec Q\neq0$. At the centre, $B^2=0$ with $\vec Q=0$, the centraliser is all of $\mathbb{B}$.
- A complete orthogonal pair $\{\tilde Q_{\mathrm{id}},\tilde Q_{\mathrm{id}}'\}$ cuts the algebra into four corners $\mathbb{B}_{\sigma\tau}$, each a complex line, with the corner rule $\mathbb{B}_{\sigma\tau}\mathbb{B}_{\mu\nu}\subseteq\delta_{\tau\mu}\mathbb{B}_{\sigma\nu}$.

In a frame adapted to the element, $\tilde Q_s$ is diagonal and $\vec Q_{\mathrm{nil}}$ lies in a single mixed corner. The mixed corner is square-zero, so $\vec Q_{\mathrm{nil}}^2=0$ and the nilpotent index is at most two. The spectral frame, which exists when $B^2\neq0$, and the defective frame, which exists when $B^2=0$ with $\vec Q\neq0$, are the two non-trivial realisations of the same adapted frame; when $B^2=0$ and $\vec Q=0$ the adapted frame is the trivial frame $\{e_t\}$, and the discriminant chooses among the three.

## The Decomposition

**Theorem (Jordan–Chevalley).** Every $\tilde Q\in\mathbb{B}$ has a unique decomposition

$$
\tilde Q=\tilde Q_s+\vec Q_{\mathrm{nil}},\qquad \tilde Q_s\vec Q_{\mathrm{nil}}=\vec Q_{\mathrm{nil}}\tilde Q_s,
$$

with $\tilde Q_s$ semisimple and $\vec Q_{\mathrm{nil}}$ nilpotent. Moreover $\tilde Q_s,\vec Q_{\mathrm{nil}}\in\mathbb{C}[\tilde Q]$.

**Proof (existence).** Three cases.

If $B^2\neq0$, the roots $Q_t\pm iB$ are distinct, so $p_{\tilde Q}$ is squarefree. The minimal polynomial divides $p_{\tilde Q}$ and has the same roots, so $m_{\tilde Q}=p_{\tilde Q}$ is squarefree and $\tilde Q$ is semisimple. Take $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$.

If $B^2=0$ and $\vec Q=0$, the element is scalar, $\tilde Q=Q_te_t$. Take $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$.

If $B^2=0$ and $\vec Q\neq0$, then $\vec Q^2=-B^2e_t=0$, and $\tilde Q=Q_te_t+\vec Q$. Take

$$
\tilde Q_s=Q_te_t,\qquad \vec Q_{\mathrm{nil}}=\vec Q .
$$

Then $\vec Q_{\mathrm{nil}}^2=0$, so $\vec Q_{\mathrm{nil}}$ is nilpotent; $\tilde Q_s$ is scalar, hence semisimple and central; and $\tilde Q_s\vec Q_{\mathrm{nil}}=\vec Q_{\mathrm{nil}}\tilde Q_s$.

**Proof (uniqueness).** The two parts commute with $\tilde Q$, so they lie in the centraliser $C(\tilde Q)$ computed in *The Centraliser in the Biquaternion Algebra*.

If $B^2\neq0$, the element has two distinct eigenvalues, and its centraliser is $\mathbb{C}[\tilde Q]\cong\mathbb{C}\times\mathbb{C}$. Every element of a product of fields is semisimple, so the only nilpotent element of the centraliser is $0$. Hence $\vec Q_{\mathrm{nil}}=0$ and $\tilde Q_s=\tilde Q$.

If $\tilde Q=Q_te_t$ is scalar, write $\tilde Q_s=\tilde Q-\vec Q_{\mathrm{nil}}$. If $\vec Q_{\mathrm{nil}}\neq0$ with $\vec Q_{\mathrm{nil}}^k=0$ and $\vec Q_{\mathrm{nil}}^{k-1}\neq0$, then $(\tilde Q_s-Q_te_t)^k=0$ and $(\tilde Q_s-Q_te_t)^{k-1}\neq0$, so $m_{\tilde Q_s}=(X-Q_t)^k$ is not squarefree and $\tilde Q_s$ is not semisimple. Hence $\vec Q_{\mathrm{nil}}=0$ and $\tilde Q_s=\tilde Q$.

If $B^2=0$ and $\vec Q\neq0$, then $m_{\tilde Q}=X^2$ after the translation by $Q_t$, and the centraliser is $\mathbb{C}[\tilde Q]=\mathbb{C}[\vec Q]=\{ae_t+b\vec Q\}$, the dual numbers. In the dual numbers the semisimple elements are exactly the scalars: for $b\neq0$,

$$
(ae_t+b\vec Q-ae_t)^2=b^2\vec Q^2=0,
$$

so the minimal polynomial of $ae_t+b\vec Q$ is $(X-a)^2$, not squarefree. Hence $\tilde Q_s=ae_t$; comparing with $\tilde Q=Q_te_t+\vec Q$ gives $a=Q_t$ and $\vec Q_{\mathrm{nil}}=\vec Q$.

**Corollary (polynomial form).** $\tilde Q_s$ and $\vec Q_{\mathrm{nil}}$ are polynomials in $\tilde Q$. In the semisimple case $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$; in the defective case $\tilde Q_s=Q_te_t$ and $\vec Q_{\mathrm{nil}}=\tilde Q-Q_te_t$.

**Remark (why the scalar part is never nilpotent).** The scalar part is central. A central element $ce_t$ is semisimple when $c\neq0$ and is zero when $c=0$. So the scalar part belongs to $\tilde Q_s$ in every case, and the nilpotent part always lies in the vector subspace. This is why the defective split is the scalar part plus the vector part, with no further correction.

## The Four Types

**The minimal polynomial, not the characteristic polynomial, separates the conditions inside the strata: the central and non-central elements of $\Sigma_{10}$ share their characteristic polynomial, as do the origin and the non-zero nilpotents of $\Sigma_{00}$.**

| stratum | condition | $\tilde Q_s$ | $\vec Q_{\mathrm{nil}}$ | $m_{\tilde Q}$ |
|---|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $\tilde Q$ | $0$ | $(X-Q_t)^2+B^2$ |
| $\Sigma_{10}$ | $N\neq0$, $B^2=0$ | $\tilde Q$ if $\vec Q=0$; $Q_te_t$ if $\vec Q\neq0$ | $0$ if $\vec Q=0$; $\vec Q$ if $\vec Q\neq0$ | $X-Q_t$ if $\vec Q=0$; $(X-Q_t)^2$ if $\vec Q\neq0$ |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $\tilde Q$ | $0$ | $(X-Q_t)^2+B^2$ |
| $\Sigma_{00}$ | $N=0$, $B^2=0$ | $0$ | $0$ if $\vec Q=0$; $\vec Q$ if $\vec Q\neq0$ | $X$ if $\vec Q=0$; $X^2$ if $\vec Q\neq0$ |

The four rows are the four strata, with the conditions $\vec Q=0$ and $\vec Q\neq0$ inside $\Sigma_{10}$ and $\Sigma_{00}$. The potency names follow the strata: apotent on $\Sigma_{11}$, scaled unipotent on $\Sigma_{10}$, scaled idempotent on $\Sigma_{01}$, and nilpotent on $\Sigma_{00}$. *Semisimple* is the property $\tilde Q_s=\tilde Q$, not a stratum label: the central elements of $\Sigma_{10}$ and the origin of $\Sigma_{00}$ are semisimple too, with the degree-one minimal polynomial $X-Q_t$ and $X$.

The table separates the central condition from the non-central condition inside $\Sigma_{10}$ by the minimal polynomial alone: both have $p_{\tilde Q}=(X-Q_t)^2$, and only the central condition has $m_{\tilde Q}=X-Q_t$. It separates the non-central conditions inside $\Sigma_{10}$ and $\Sigma_{00}$ by the scalar part alone: after translation both have minimal polynomial $X^2$, and only $\Sigma_{10}$ has $Q_t\neq0$. No single invariant of the table does both jobs.

The two Radial strata carry the distinction between the unit and the zero divisor, which the decomposition does not see.

| stratum | condition | decomposition | corner occupancy |
|---|---|---|---|
| $\Sigma_{11}$ | $N\neq0$, $B^2\neq0$ | $\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$, both $\lambda_\pm\neq0$ | two diagonal corners |
| $\Sigma_{01}$ | $N=0$, $B^2\neq0$ | $\tilde Q=\lambda\tilde Q_{\mathrm{id}}$, one $\lambda\neq0$ | one diagonal corner |

The condition of the second row is the vanishing of the constant term of $p_{\tilde Q}$, that is $\tilde Q\tilde Q^{\natural}=0$. One eigenvalue is then zero, the element is a non-zero complex multiple of a non-trivial idempotent, and it is a zero divisor. The first row is invertible: its inverse is $\lambda_+^{-1}\tilde\Pi_{\mathrm{id},++}+\lambda_-^{-1}\tilde\Pi_{\mathrm{id},--}$. Both rows have $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$, so the Jordan–Chevalley decomposition does not see the difference between the two Radial strata; the corner occupancy of the frame does.

**Remark (the two words).** *Semisimple* is a property of the minimal polynomial, and it includes the central elements; **Radial** means $B^2\neq0$; the central elements are semisimple and Non-Radial at once. *Unit* and *zero divisor* are properties of the product, and the second table is their restriction to the Radial pair $\Sigma_{11}\cup\Sigma_{01}$.

## The Corner Form

**In a frame adapted to the element, the semisimple part is diagonal and the nilpotent part lies in a single mixed corner.**

**Definition (adapted frame).** A **frame** is a complete idempotent pair $\{e,e'\}$ or the trivial frame $\{e_t\}$. A frame is **adapted** to $\tilde Q$ if it is the spectral frame when $B^2\neq0$, the trivial frame $\{e_t\}$ when $\vec Q=0$, and any defective frame when $B^2=0$ with $\vec Q\neq0$.

**Proposition (the corner pattern).** Let the frame be adapted to $\tilde Q$. When $\vec Q=0$ it is $\{e_t\}$, and the statement reads $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$. Otherwise it is a pair $\{e,e'\}$, and

$$
\tilde Q_s=e\tilde Q_se+e'\tilde Q_se',\qquad \vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}} e',
$$

with the second identity reading $\vec Q_{\mathrm{nil}}=0$ in the semisimple case. In a basis adapted to the frame and in the corner order $\mathbb{B}_{++},\mathbb{B}_{+-},\mathbb{B}_{-+},\mathbb{B}_{--}$, the coordinates of $\tilde Q$ are non-zero only in the two diagonal corners and in the corner $\mathbb{B}_{+-}$. The diagonal coordinates are those of $\tilde Q_s$, and the coordinate of $\mathbb{B}_{+-}$ is that of $\vec Q_{\mathrm{nil}}$.

*Proof.* In the semisimple case $\vec Q_{\mathrm{nil}}=0$ and $\tilde Q_s=\lambda_+e+\lambda_-e'$, which is diagonal. In the defective case $\tilde Q_s=Q_te_t=Q_te+Q_te'$, which is diagonal, and $\vec Q_{\mathrm{nil}}=\vec Q$ lies in $e\mathbb{B}e'$ by the choice of the defective frame. When $\vec Q=0$, $\tilde Q_s=Q_te_t$ and $\vec Q_{\mathrm{nil}}=0$.

**Corollary (index at most two).** In the defective case $\vec Q_{\mathrm{nil}}^2=0$, because the mixed corner is square-zero:

$$
(e\mathbb{B}e')(e\mathbb{B}e')=e\mathbb{B}(e'e)\mathbb{B}e'=0 .
$$

So the nilpotent part has index two, never higher: the element has a single Jordan block of size two, and the left and right actions on $\mathbb{B}$ have two copies of it. This is the degree of the algebra read on the corners.

**Remark (the frame is not unique).** In the defective case any frame with $\vec Q\in e\mathbb{B}e'$ gives the same corner pattern. The element's coordinates in the corner change with the frame, but its Jordan form does not: the pattern is a normal form, and the frame is the coordinate system. The canonical frame of the Jordan basis article is one choice, selected by extra data; the theorem needs none.

**Remark (the two readings).** The diagonal corners carry the semisimple part and the mixed corner carries the nilpotent part. This is the precise sense in which the Jordan–Chevalley decomposition is read in the frame of the element: the frame idempotents are the spectral idempotents in the semisimple case and the support idempotents in the defective case, and the nilpotent part is the component in the mixed corner.

## The Multiplicative Form

**For an invertible element, the additive split has a multiplicative form: a product of a semisimple element and a unipotent one. For a semisimple zero divisor the form is unavailable, because the semisimple part is not invertible, and for a nilpotent element it is unavailable as well.**

**Corollary (multiplicative form).** Let $\tilde Q$ be an invertible element. Then

$$
\tilde Q=\tilde Q_s\tilde U,\qquad \tilde U=e_t+\tilde Q_s^{-1}\vec Q_{\mathrm{nil}},\qquad \tilde U^{-1}=e_t-\tilde Q_s^{-1}\vec Q_{\mathrm{nil}},
$$

with $\tilde Q_s$ semisimple, $\tilde U$ unipotent, and $\tilde Q_s\tilde U=\tilde U\tilde Q_s$.

*Proof.* The element $\tilde Q_s$ is invertible in both cases: in the semisimple case $\tilde Q_s=\tilde Q$; in the defective case $\tilde Q_s=Q_te_t$ with $Q_t\neq0$, because $\tilde Q$ is invertible, $\tilde Q^{\natural}$ is invertible, and $\tilde Q\tilde Q^{\natural}=Q_t^2e_t$ is therefore non-zero. Then $\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$ is defined, it commutes with $\tilde Q_s$, and $(\tilde Q_s^{-1}\vec Q_{\mathrm{nil}})^2=\tilde Q_s^{-2}\vec Q_{\mathrm{nil}}^2=0$. Hence $\tilde U=e_t+\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$ is unipotent, $\tilde U^{-1}=e_t-\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$, and $\tilde Q_s\tilde U=\tilde Q_s+\vec Q_{\mathrm{nil}}=\tilde Q$.

**Remark (the obstruction).** The hypothesis is not removable. A semisimple zero divisor has $\tilde Q_s=\tilde Q$ not an invertible element, so $\tilde Q_s^{-1}$ does not exist. Both factors of a product commute with $\tilde Q$, hence lie in the centraliser $\mathbb{C}\times\mathbb{C}$, which has no non-zero nilpotent; so the only factorisation has $\tilde U=e_t$ and the multiplicative form is unavailable on $\Sigma_{01}$. A nilpotent element has no product at all: a semisimple element of its centraliser is a scalar $ae_t$, and $ae_t(e_t+b\tilde Q)=ae_t+ab\tilde Q$ has scalar part $a$, which must vanish, leaving $0$. The multiplicative form is therefore a theorem about the group of invertibles, not about the algebra: it is the biquaternion case of the multiplicative Jordan decomposition, and its natural domain is $\mathbb{B}^{\times}$.

**Remark (no form is used).** The proof uses only the inverse of $\tilde Q_s$, not a norm. The criterion that $\tilde Q$ is invertible is the existence of a two-sided inverse; the identity $\tilde Q\tilde Q^{\natural}=Q_t^2e_t$ in the defective case is the product computation

$$
(Q_te_t+\vec Q)(Q_te_t-\vec Q)=Q_t^2e_t-\vec Q^2=Q_t^2e_t,
$$

which uses $\vec Q^2=0$. No pairing of two different elements occurs.

## The Two Constructions

The construction of an adapted basis belongs to the two frame articles: *The Eigenbasis of a Radial Biquaternion* for the Radial pair and *The Jordan Basis of a Non-Radial Biquaternion* for the Non-Radial pair. This article stops at the split and the corner form. In the language of *The Spectral Bases as Peirce Bases*, both bases are Peirce bases of the two adapted pairs: the spectral pair is determined by the root $\vec{Ζ}$, and the defective pair is chosen with $\vec Q\in\mathbb B_{+-}$.

## Worked Examples

**Five elements, labelled by stratum, with the decomposition computed from the formulas.**

### An Element in $\Sigma_{11}$ (Semisimple)

Take $\tilde Q=2e_t+\vec e_x$. Then $B^2=1$, $B=1$, and

$$
\lambda_+=2+ i,\qquad
\lambda_-=2- i,\qquad
\tilde\Pi_{\mathrm{id},++}=\frac{e_t- i\vec e_x}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t+i\vec e_x}{2},\qquad
\tilde Q=(2+i)\tilde\Pi_{\mathrm{id},++}+(2-i)\tilde\Pi_{\mathrm{id},--}.
$$

The element is semisimple, $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$. It is invertible, with inverse $(2+i)^{-1}\tilde\Pi_{\mathrm{id},++}+(2-i)^{-1}\tilde\Pi_{\mathrm{id},--}$, and its multiplicative form is $\tilde Q=\tilde Q\,e_t$.

### A Semisimple Zero Divisor in $\Sigma_{01}$

Take $\tilde Q=e_t+i\vec e_x$. Then $B^2=-1$, $B=i$, and

$$
\lambda_+=0,\qquad \lambda_-=2,\qquad
\tilde\Pi_{\mathrm{id},++}=\frac{e_t-i\vec e_x}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t+i\vec e_x}{2},\qquad
\tilde Q=2\tilde\Pi_{\mathrm{id},--} .
$$

The element is semisimple, $\tilde Q_s=\tilde Q$ and $\vec Q_{\mathrm{nil}}=0$. It is a zero divisor: $\tilde Q\tilde\Pi_{\mathrm{id},++}=0$ and $\tilde\Pi_{\mathrm{id},++}\tilde Q=0$. The spectral frame exists and has two idempotents, but only one diagonal corner is occupied, because the eigenvalue of $\tilde\Pi_{\mathrm{id},++}$ is zero. The multiplicative form is unavailable: $\tilde Q_s=\tilde Q$ is not invertible and the centraliser has no non-zero nilpotent.

### A Scalar Element in $\Sigma_{10}$

Take $\tilde Q=3e_t$. Then $\vec Q=0$, $p_{\tilde Q}=(X-3)^2$, $m_{\tilde Q}=X-3$, and $\tilde Q_s=3e_t$, $\vec Q_{\mathrm{nil}}=0$. The frame is $\{e_t\}$ and every idempotent commutes with the element. The scalar case is the only one in which the characteristic polynomial is not squarefree while the element is semisimple.

### A Scaled Unipotent Element in $\Sigma_{10}$

Take $\tilde Q=2e_t+\vec e_x+i\vec e_y$. Then

$$
B^2=1+i^2=0,\qquad
Q_t=2,\qquad
\vec Q=\vec e_x+i\vec e_y,\qquad
\vec Q^2=\vec e_x^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)+i^2\vec e_y^2=-e_t+e_t=0 .
$$

Hence $\tilde Q_s=2e_t$, $\vec Q_{\mathrm{nil}}=\vec Q$, and $\vec Q_{\mathrm{nil}}^2=0$. The element is invertible, and the multiplicative form is

$$
\tilde Q=2\left(e_t+\frac{\vec e_x+i\vec e_y}{2}\right)=\tilde Q_s\tilde U,\qquad
\tilde U=e_t+\frac{\vec e_x+i\vec e_y}{2},\qquad
\tilde U^{-1}=e_t-\frac{\vec e_x+i\vec e_y}{2}.
$$

In the standard frame $\tilde\Pi_{\mathrm{id},++}=(e_t+ i\vec e_z)/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t- i\vec e_z)/2$, with generators $\vec\Pi_{\mathrm{nil},+-}=(i\vec e_x-\vec e_y)/2$ and $\vec\Pi_{\mathrm{nil},-+}=(i\vec e_x+\vec e_y)/2$, the element reads

$$
\tilde Q=2(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})-2i\vec\Pi_{\mathrm{nil},+-},
$$

so the semisimple part occupies the two diagonal corners and the nilpotent part the corner $+-$.

### A Nilpotent Element in $\Sigma_{00}$

Take $\tilde Q=\vec e_x+i\vec e_y$. This is the nilpotent part of the preceding example. Then $B^2=0$, $Q_t=0$, $\tilde Q_s=0$ and $\vec Q_{\mathrm{nil}}=\tilde Q$. In the same frame $\tilde Q=-2i\vec\Pi_{\mathrm{nil},+-}$, a single mixed corner, and $\tilde Q^2=0$. There is no product with a semisimple factor and a unipotent factor: the semisimple factor would have to be a scalar, and the scalar part of the product would be non-zero while $\tilde Q$ has none.

**Remark (the two coincidences).** The characteristic polynomial is $(X-Q_t)^2$ both for a scalar element and for a non-scalar element, and it is $X^2$ both for the nilpotent element and for the origin. In each pair the minimal polynomial separates the two, and the scalar part separates the non-scalar element from the nilpotent one. The examples show that neither invariant alone classifies the element.

## Summary

Every biquaternion splits uniquely as $\tilde Q=\tilde Q_s+\vec Q_{\mathrm{nil}}$ with $\tilde Q_s$ semisimple, $\vec Q_{\mathrm{nil}}$ nilpotent and $\tilde Q_s\vec Q_{\mathrm{nil}}=\vec Q_{\mathrm{nil}}\tilde Q_s$. The proof separates on the discriminant of the characteristic polynomial $(X-Q_t)^2+B^2$: distinct roots give a semisimple element; a double root gives either the central case, already scalar, or the non-central case, a scalar part plus a non-zero square-zero vector. Uniqueness follows from the centraliser, which is $\mathbb{C}\times\mathbb{C}$ in the Radial pair $B^2\neq0$, all of $\mathbb{B}$ when $\vec Q=0$, and the dual numbers when $\vec Q\neq0$; in each, the only semisimple elements are the ones named by the theorem.

The four strata are read by the determinant and by $B^2$. In $\Sigma_{11}$ and $\Sigma_{01}$ one has $B^2\neq0$ and $m_{\tilde Q}=p_{\tilde Q}$. In $\Sigma_{10}$ and $\Sigma_{00}$ the condition $\vec Q=0$ gives $m_{\tilde Q}=X-Q_t$ (and $X$ at the origin); the condition $\vec Q\neq0$ gives $m_{\tilde Q}=(X-Q_t)^2$, with $Q_t\neq0$ in $\Sigma_{10}$ and $Q_t=0$ in $\Sigma_{00}$. On the Radial pair the semisimple part is the element itself, invertible on $\Sigma_{11}$ and a zero divisor on $\Sigma_{01}$; the two have the same Jordan–Chevalley data and differ in the occupancy of the diagonal corners. On $\Sigma_{10}$ and $\Sigma_{00}$ the condition $\vec Q=0$ gives a scalar semisimple part with trivial frame, and $\vec Q\neq0$ gives the scalar part $Q_te_t$ (or $0$ in $\Sigma_{00}$).

In a frame adapted to the element, $\tilde Q_s$ is diagonal and $\vec Q_{\mathrm{nil}}$ lies in a single mixed corner. The mixed corner is square-zero, so $\vec Q_{\mathrm{nil}}^2=0$ and the nilpotent index is at most two. This is the corner form of the theorem: the diagonal carries the semisimple part, the mixed corner carries the nilpotent part, and the frame idempotents are the idempotents of the element. The spectral frame and the defective frame are the two non-trivial realisations; the discriminant chooses between them.

For an invertible element, the additive split gives the multiplicative form $\tilde Q=\tilde Q_s\tilde U$ with $\tilde U=e_t+\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$ unipotent and $\tilde U^{-1}=e_t-\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$. For a semisimple zero divisor the multiplicative form is unavailable, because $\tilde Q_s$ is not invertible and the centraliser has no non-zero nilpotent; a nilpotent element has no product at all. The whole article uses the product, the scalar part and the characteristic polynomial. No form, no norm, no pairing and no matrix is used. The canonical defective frame of the Jordan basis article is built from the element and the corner condition; this article replaces it by an arbitrary adapted frame, so that the theorem and its corner reading stay algebraic.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | a general element |
| $\tilde Q^{\natural}=Q_te_t-\vec Q$ | the quaternion conjugation |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part, the discriminant up to $-4$ |
| $p_{\tilde Q}(X)=(X-Q_t)^2+B^2$ | the characteristic polynomial |
| $m_{\tilde Q}$ | the minimal polynomial |
| $\tilde Q_s,\vec Q_{\mathrm{nil}}$ | the semisimple and nilpotent parts of $\tilde Q$ |
| $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$, $\vec{Ζ}=-i\vec Q/B$ | the spectral idempotents, for $B^2\neq0$ |
| $e,e'$ | a defective frame, with $\vec Q\in e\mathbb{B}e'$ |
| $\mathbb{B}_{\sigma\tau}=\tilde\Pi_{\mathrm{id},\sigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\tau}$ | a corner of the frame |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the mixed generators of the standard frame |
| $\tilde U=e_t+\tilde Q_s^{-1}\vec Q_{\mathrm{nil}}$ | the unipotent factor of an invertible element |
| $\lambda_\pm=Q_t\pm iB$ | the eigenvalues, for $B^2\neq0$ |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the characteristic quadratic and the four strata.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the characteristic polynomial, the spectral criterion and the four strata.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), for the centraliser and the uniqueness of the split.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the two adapted frames as Peirce pairs and the corner pattern.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the spectral frame and the root.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the defective set, the support idempotents and the Jordan basis.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the invertibles, the zero divisors and their two strata.
- [Nilpotent Elements and the Jordan–Chevalley Decomposition](nilpotent-elements-and-the-jordan-chevalley-decomposition.html), for the general theorem, its uniqueness and the multiplicative form.
- [Modules over $k[x]$ and the Jordan Form](modules-over-kx-and-the-jordan-form.html), for the Jordan block behind the defective condition.
- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html), for the Clifford reading of the spectral strata.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (2nd edition, Cambridge University Press, 2013), for the general Jordan–Chevalley theorem and the Jordan form.
