# __The N-Regular Radial Stratum: Apotent Elements__

## Introduction

This article treats the stratum $\Sigma_{11}$, the **N-regular radial stratum**: the elements $\tilde Q$ with

$$
N=\langle\tilde Q\rangle_{\natural}\neq0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

It is the complement of the union of the two cones, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, and it is the **generic** stratum. The arrangement of the four strata, the two cones and the partition are *Introduction to the Four Strata of N-Regularity and Radiality*; the two conditions are *Introduction to the Four Strata of N-Regularity and Radiality* and *The Spectrum of a Biquaternion*. On this stratum the element is apotent; potency in general and the proof of the potency of each stratum are in *The Potencies of the Four Strata*.

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$; the conjugation is ${}^{\natural}$ and the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$; the product is the plain product. The N-null cone is $\mathcal N=\{N=0\}$ and the non-radial cone is $\mathcal S=\{B^2=0\}$.

## Definition and Characterisation

**Definition.** The stratum $\Sigma_{11}$ is

$$
\boxed{\ \Sigma_{11}=\{N\neq0,\ B^2\neq0\}=\{Q_t^2+B^2\neq0,\ Q_x^2+Q_y^2+Q_z^2\neq0\},\ }
$$

the set of elements that **avoid both cones**:

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S),\qquad \mathcal N=\{N=0\},\quad \mathcal S=\{B^2=0\}.
$$

**Theorem (seven descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{11}$, the N-Regular Radial Stratum;

(ii) $\tilde Q$ is N-regular and radial, that is $N\neq0$ and $B^2\neq0$;

(iii) $\tilde Q$ is apotent;

(iv) $\tilde Q$ is invertible and its two eigenvalues are distinct;

(v) $\tilde Q$ is invertible and is semisimple with a non-scalar spectrum;

(vi) $\tilde Q$ admits a spectral decomposition into two non-trivial idempotents with distinct non-zero coefficients;

(vii) $\tilde Q$ is invertible, non-scalar, and admits a spectral decomposition with idempotents commuting with it.

*Proof.* (i) $\iff$ (ii): definition of $\Sigma_{11}$. (ii) $\iff$ (iii): by the theorem of *The Potencies of the Four Strata*, §*The Potency of Each Stratum*. (ii) $\iff$ (iv): $\langle\tilde Q\rangle_{\natural}\neq0$ is the unit condition, and $B^2\neq0$ is the discriminant condition, so the eigenvalues $\lambda_\pm=Q_t\pm\beta$, with $\beta=iB$ and $B^2\neq0$, are distinct; conversely distinct eigenvalues give $B^2\neq0$ and $\langle\tilde Q\rangle_{\natural}=\lambda_+\lambda_-\neq0$ makes the element an invertible element.

(iv) $\iff$ (v): in two dimensions a semisimple element with a repeated eigenvalue is a scalar, so semisimplicity with a non-scalar spectrum is the same as two distinct eigenvalues.

(iv) $\iff$ (vi): with distinct eigenvalues the spectral idempotents $e_\pm$ exist, are non-trivial, and are unique; the coefficients $\lambda_\pm$ are distinct and non-zero because $\langle\tilde Q\rangle_{\natural}=\lambda_+\lambda_-\neq0$. Conversely such a decomposition exhibits two distinct eigenvalues and a non-zero norm.

(ii) $\iff$ (vii): for a non-scalar element a spectral decomposition with idempotents commuting with $\tilde Q$ exists exactly when $B^2\neq0$, by the existence theorem of *The Spectrum of a Biquaternion*; invertibility is exactly $\langle\tilde Q\rangle_{\natural}\neq0$. So both conditions together are exactly (ii).

**Corollary (regular semisimple units).** The stratum is the set of regular semisimple elements of the group of invertibles:

$$
\Sigma_{11}=\{\tilde Q\in\mathbb{B}^\times\ :\ \lambda_+\neq\lambda_-\},
$$

with $\mathbb{B}^\times=\{N\neq0\}$ the group of invertibles. Its complement in $\mathbb{B}^\times$ is the degenerate half $\Sigma_{10}$, so the group of invertibles splits into a generic part and a unipotent part.

**Corollary (eigenvalue parametrisation).** Every element of the stratum is written uniquely as

$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad
\lambda_\pm\in\mathbb{C}^\times,\quad \lambda_+\neq\lambda_-,
$$

with $e_\pm$ the spectral idempotents, $e_+^2=e_+$, $e_-^2=e_-$, $e_+e_-=0$, $e_++e_-=e_t$. Conversely every such choice gives an element of $\Sigma_{11}$. In these terms

$$
Q_t=\frac{\lambda_++\lambda_-}{2},\qquad
B^2=-\left(\frac{\lambda_+-\lambda_-}{2}\right)^2,\qquad
N=\lambda_+\lambda_-.
$$

The two invariants are therefore the two elementary symmetric functions of the spectrum: $\langle\tilde Q\rangle_{\natural}$ is the product, and $B^2$ is minus a quarter of the squared difference.

**Corollary (complement of a hypersurface).** $\Sigma_{11}$ is the complement of the hypersurface $\langle\tilde Q\rangle_{\natural}\,B^2=0$, the union of the two cones. It is Zariski-open and dense in $\mathbb{B}$.

## Potency

Every element of $\Sigma_{11}$ is **apotent**: no non-zero multiple of it is nilpotent, idempotent or unipotent. The general notion of potency, and the proof of the potency of each stratum, are in *The Potencies of the Four Strata*.

## Geometry

**Theorem (open dense, of full measure).** $\Sigma_{11}$ is open and dense in $\mathbb{B}$, of complex dimension $4$ and real dimension $8$. Its complement $\mathcal N\cup\mathcal S$ is a complex hypersurface, of complex dimension $3$ and real dimension $6$, hence of real codimension $2$ and Lebesgue measure zero.

*Proof.* The functions $\langle\tilde Q\rangle_{\natural}$ and $B^2$ are non-zero polynomials in four complex variables, so each zero locus is a complex hypersurface, and so is their union; the complement is open and dense. The dimension of the complement is $4-1=3$ over $\mathbb{C}$, that of the stratum $4$ over $\mathbb{C}$ and $8$ over $\mathbb{R}$. A complex hypersurface in $\mathbb{C}^4$ has real codimension $2$ and measure zero.

**Proposition (connected).** $\Sigma_{11}$ is connected.

*Proof.* By the eigenvalue parametrisation, $\Sigma_{11}$ is the image of the connected parameter space

$$
\{(\lambda_+,\lambda_-,e_+):\ \lambda_\pm\neq0,\ \lambda_+\neq\lambda_-,\ e_+\text{ a non-trivial idempotent}\}
$$

under the continuous map $(\lambda_+,\lambda_-,e_+)\mapsto\lambda_+e_++\lambda_-e_-$. The eigenvalue parameter space is $\mathbb{C}^2$ minus the diagonal and the two axes, three complex lines through the origin, and its complement is connected. The non-trivial idempotents are $e_+=(e_t+\tilde{Ζ})/2$ with $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$; the quadric $\tilde{Ζ}^2=e_t$ is a smooth connected complex surface, and deleting the two points $\pm e_t$ leaves it connected. A continuous image of a connected space is connected.

**Proposition (not simply connected).** $\Sigma_{11}$ has non-trivial fundamental group.

*Proof.* For $\varepsilon\neq0$ consider the loop

$$
\tilde Q(t)=e_t+\varepsilon e^{2\pi it}\vec e_x,\qquad 0\le t\le1.
$$

Its invariants are

$$
\langle\tilde Q(t\rangle_{\natural})=1+\varepsilon^2e^{4\pi it},\qquad B^2(\tilde Q(t))=\varepsilon^2e^{4\pi it},
$$

both non-zero, so the loop lies in $\Sigma_{11}$. The continuous map $\tilde Q\mapsto(\langle\tilde Q\rangle_{\natural},B^2(\tilde Q))$ sends $\Sigma_{11}$ to $\mathbb{C}^\times\times\mathbb{C}^\times$ and sends this loop to one whose two components wind twice around $1$ and around $0$ respectively. That image is not null-homotopic in the torus, so the loop is not null-homotopic in $\Sigma_{11}$.

**Remark (the identity is not generic).** $e_t$ has $B^2=0$, so it lies in $\Sigma_{10}$, not in $\Sigma_{11}$. The stratum is not a neighbourhood of the identity and not a subgroup; it is the part of the group of invertibles on which the discriminant does not vanish. Likewise the scalar line $\mathbb{C}^\times e_t$ is entirely outside the stratum.

**Remark (where $Q_t$ may vanish).** The stratum meets the hyperplane $Q_t=0$: the pure vectors with $B^2\neq0$, such as $\vec e_x+\vec e_y$, have $\langle\tilde Q\rangle_{\natural}=B^2\neq0$ and lie in $\Sigma_{11}$. For such an element the two eigenvalues are opposite, $\lambda_-=-\lambda_+$, and its square is a non-zero scalar. So the stratum is not characterised by a non-zero scalar part, only by the non-vanishing of both invariants.

## Parametrisation

**The coordinate form.** In the coordinates $(Q_t,\vec Q)\in\mathbb{C}\times\mathbb{C}^3$ the stratum is the complement of two complex hypersurfaces,

$$
\boxed{\ \Sigma_{11}=\{(Q_t,\vec Q)\in\mathbb{C}\times\mathbb{C}^3:\ Q_t^2+B^2\neq0,\ B^2\neq0\},\qquad B^2=Q_x^2+Q_y^2+Q_z^2,\ }
$$

the two being the N-null cone and the non-radial cone. It is open, dense, connected, of complex dimension $4$ and real dimension $8$, and its complement has real codimension $2$ and measure zero (§*Geometry*).

**Remark (not a cone).** The stratum is invariant under every non-zero complex scalar, since both conditions are homogeneous of degree two, but it is **not** a cone: the zero scalar sends every element to $0\notin\Sigma_{11}$, and there are no homogeneous equations whose common zero locus is the stratum — it is the *complement* of two cones, and complements of cones are not cones. It is a union of $\mathbb{C}^\times$-orbits: an open invariant set, not an algebraic cone. Apotency is the one property of the strata that scaling can never produce.

**The spectral form.** Fix a square root $B$ of $B^2$ and write $\vec{Ζ}=-i\vec Q/B=\vec Q/(iB)$, so that $\vec{Ζ}^2=e_t$ and $\vec{Ζ}\neq\pm e_t$. Then

$$
\boxed{\ \tilde Q=\lambda_+\,\tfrac12\bigl(e_t+\vec{Ζ}\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec{Ζ}\bigr),\qquad
\lambda_\pm\in\mathbb{C}^\times,\quad \lambda_+\neq\lambda_-,\quad \vec{Ζ}^2=e_t,\quad \vec{Ζ}\neq\pm e_t,\ }
$$

and the parameters are the ordered pair $(\lambda_+,\lambda_-)$ and the non-trivial root $\vec{Ζ}$; the two coefficients multiply the spectral idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$, the same pair written $e_\pm$ in §*The Elements* and constructed in §*The Root, the Idempotents, and the Eigenvalues*. The map is surjective and exactly two-to-one: the only identification is

$$
(\lambda_+,\lambda_-,\vec{Ζ})\sim(\lambda_-,\lambda_+,-\vec{Ζ}),
$$

the swap of the square root. So the stratum is the quotient of $\{(\lambda_+,\lambda_-)\in(\mathbb{C}^\times)^2:\lambda_+\neq\lambda_-\}\times\{\vec{Ζ}:\vec{Ζ}^2=e_t,\ \vec{Ζ}\neq\pm e_t\}$ by that free involution.

**Counting.** The pair $(\lambda_+,\lambda_-)$ ranges over $\mathbb{C}^2$ minus the diagonal and the two axes, of complex dimension $2$. The root variety is the affine quadric $\{\vec{Ζ}\in\mathbb{B}_{V}:\vec{Ζ}\cdot\vec{Ζ}=-1\}$, since a pure vector has $\vec{Ζ}^2=-(\vec{Ζ}\cdot\vec{Ζ})e_t$; it is a smooth affine surface of complex dimension $2$. The total is $2+2=4$ complex and $8$ real, and taking the quotient by the involution does not change the dimension.

**The component form.** Writing $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, the root condition $\vec{Ζ}\cdot\vec{Ζ}=-1$ is the pair of real equations

$$
|\vec\zeta'|^2=|\vec\zeta|^2+1,\qquad \vec\zeta\perp\vec\zeta',
$$

three real parameters for $\vec\zeta$ and one for $\vec\zeta'$ on the circle $\sqrt{|\vec\zeta|^2+1}\,S^1$ inside the plane $\vec\zeta^\perp$, so four real parameters as required, and

$$
\tilde Q=\lambda_+\,\tfrac12\bigl(e_t+\vec\zeta+i\vec\zeta'\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec\zeta-i\vec\zeta'\bigr).
$$

**The normal slice.** The Hermitian case is $\vec\zeta=0$: then $\vec\zeta'\in S^2$ and the pair is the Hermitian pair $\tfrac12(e_t\pm i\vec u)$ with $\vec u=\vec\zeta'$, so $\vec U=-\vec u$ is real and $\tilde Q$ is a normal apotent element whose spectral projectors are orthogonal for the Hermitian form. Two real parameters from $\vec\zeta'$ and four from $(\lambda_+,\lambda_-)$, hence real dimension $6$: a codimension-two slice of the stratum. The slice drops the three parameters of $\vec\zeta$ and gains one, the circle of $\vec\zeta'$ opening to the sphere, a net loss of two.

**In a declared frame.** Fix a real unit axis $\vec u_{\mathrm r}$ with an orthonormal pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ perpendicular to it, and write $\vec Q=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$. The two apotent conditions then read

$$
N=Q_t^2+q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0,\qquad B^2=q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0 .
$$


## The Elements

Let $\tilde Q\in\Sigma_{11}$, with $\beta=iB$, $B$ a fixed square root of $B^2$, and eigenvalues $\lambda_\pm=Q_t\pm\beta$. The other square root replaces $\beta$ by $-\beta$ and exchanges the two eigenvalues.

**Spectrum and minimal polynomial.** The spectrum is $\{\lambda_+,\lambda_-\}$, with $\lambda_+\neq\lambda_-$ and $\lambda_+\lambda_-=N\neq0$. The characteristic and minimal polynomial is

$$
p(X)=X^2-2Q_tX+N,
$$

squarefree, with discriminant $-4B^2\neq0$. The element is semisimple, and regular semisimple: its centraliser has the minimal possible dimension among non-scalar elements.

**Centraliser.** Evaluation gives

$$
\mathbb{C}[\tilde Q]\cong\mathbb{C}[X]/(p)\cong\mathbb{C}\oplus\mathbb{C},
$$

of complex dimension $2$. Under the isomorphism $\mathbb{C}[\tilde Q]\cong\mathbb{C}\oplus\mathbb{C}$ the solutions of the idempotent equation correspond to $(0,0)$, $(1,0)$, $(0,1)$ and $(1,1)$; the potency idempotents are exactly $e_+$ and $e_-$, since $0$ and $e_t$ are excluded.

**Spectral idempotents.** They are unique and given by the Lagrange formula

$$
e_\pm=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_\pm-\lambda_\mp},
$$

with $e_\pm^2=e_\pm$, $e_+e_-=0$, $e_++e_-=e_t$, $\tilde Qe_\pm=\lambda_\pm e_\pm$. Each is a non-trivial idempotent, since $\lambda_+\neq\lambda_-$ and $\tilde Q$ is not a scalar.

**The spectral pair.** The two spectral idempotents $e_\pm$ are non-trivial and the coefficient pair $(\lambda_+,\lambda_-)$ has both entries distinct and non-zero.

**The spectral decomposition.** The two-term writing
$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad \lambda_\pm=Q_t\pm\beta,\quad \beta=iB,
$$
is the eigenvalue decomposition of $\tilde Q$. It exists because the minimal polynomial is split and squarefree, and it is unique: the eigenvalues are distinct, so the spectral idempotents are determined by $\tilde Q$. The eigenbasis construction — the eigenbasis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ and the diagonalisation of $L_{\tilde Q}$ — is in [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), §*The Eigenbasis*.

**Powers, inverse, and the eigenvalue map.** For every polynomial $f\in\mathbb{C}[X]$,
$$
f(\tilde Q)=f(\lambda_+)e_++f(\lambda_-)e_-,\qquad
\tilde Q^{-1}=\lambda_+^{-1}e_++\lambda_-^{-1}e_-,
$$
the second because $\lambda_+\lambda_-=N\neq0$; it agrees with $\tilde Q^{\natural}/N$, since $\lambda_-\tilde\Pi_{\mathrm{id},++}+\lambda_+\tilde\Pi_{\mathrm{id},--}=\tilde Q^{\natural}$. The eigenvalue map $\mathbb{B}^\times\to\mathbb{C}^\times\times\mathbb{C}^\times$, $\tilde Q\mapsto(\lambda_+,\lambda_-)$, is surjective, not injective and not a group homomorphism.

**Annihilators.** Since $\tilde Q$ is invertible,

$$
A(\tilde Q)=B(\tilde Q)=\{0\},
$$

and left and right multiplication are bijections of $\mathbb{B}\cong\mathbb{C}^4$, of complex rank $4$.

**Inverse.** $\tilde Q^{-1}=\tilde Q^{\natural}/N$, and

$$
\langle\tilde Q^{-1}\rangle_{\natural}=\frac{1}{\langle\tilde Q\rangle_{\natural}},\qquad
B^2(\tilde Q^{-1})=\frac{B^2(\tilde Q)}{\langle\tilde Q\rangle_{\natural}^2}\neq0,
$$

so the inverse lies in the stratum.

## The Eigenbasis

The construction in full generality, with the normalisation and the expansion of an arbitrary biquaternion, is in [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html).

## Multiplication and Inversion

**Products stay in the group of invertibles.** The norm is multiplicative, so for $\tilde Q,\tilde Q_2\in\Sigma_{11}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\neq0,
$$

and the product lies in $\mathbb{B}^\times=\Sigma_{10}\sqcup\Sigma_{11}$. Both outcomes occur.

**Theorem (both outcomes).**

$$
\Sigma_{11}\cdot\Sigma_{11}\subseteq\Sigma_{10}\cup\Sigma_{11},
$$

and the product of two elements of the stratum can lie in $\Sigma_{11}$ and can lie in $\Sigma_{10}$.

*Witnesses.* For the first, $\tilde Q=e_t+\vec e_x$ has $\langle\tilde Q\rangle_{\natural}=2$ and $B^2=1$, and

$$
\tilde Q^2=e_t+2\vec e_x+\vec e_x^2=2\vec e_x,
$$

with $\langle\tilde Q\rangle_{\natural}=4$ and $B^2=4$: it stays in the stratum. For the second, $\tilde Q_2=e_t+2\vec e_x$ and $\tilde Q=e_t-2\vec e_x$ both have $\langle\tilde Q\rangle_{\natural}=5$ and $B^2=4$, and

$$
\tilde Q_2\tilde Q=e_t-4\vec e_x^2=5e_t,
$$

with $B^2=0$ and $\langle\tilde Q\rangle_{\natural}=25$: the product lies on the scalar line, in $\Sigma_{10}\cap\{\vec Q=0\}$.

**Squares.** The square of an element of the stratum has eigenvalues $\lambda_+^2,\lambda_-^2$ and

$$
B^2(\tilde Q^2)=4Q_t^2B^2(\tilde Q).
$$

Hence

$$
\tilde Q^2\in\Sigma_{11}\ \text{if }Q_t\neq0,\qquad
\tilde Q^2=-B^2(\tilde Q)\,e_t\in\Sigma_{10}\cap\{\vec Q=0\}\ \text{if }Q_t=0.
$$

The second case is exactly $\lambda_-=-\lambda_+$; the pure vector $\vec e_x+\vec e_y$ is the standard witness,

$$
(\vec e_x+\vec e_y)^2=-2e_t.
$$

So squaring can leave the stratum, and it leaves it precisely through the vertex of the spectral cone.

**Inversion and closure.** The stratum is inverse-closed, because $\langle\tilde Q^{-1}\rangle_{\natural}\neq0$ and $B^2(\tilde Q^{-1})\neq0$; it is not product-closed, by the theorem. It is therefore a **symmetric subset** of the group of invertibles, not a subgroup. In fact it contains no subgroup at all, since every subgroup contains the identity and $e_t\notin\Sigma_{11}$.

**Caveat on the parametrisation.** Although $\lambda_+e_++\lambda_-e_-$ is unique, products do not add eigenvalues: the eigenvalues of $\tilde Q_2\tilde Q$ are not determined by those of $\tilde Q_2$ and $\tilde Q$ separately. Only their product is, through the norm.

## Relation to the Two Cones

**The stratum is the complement of both cones.** As point sets,

$$
\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S).
$$

It is the only stratum off both cones, and its closure is all of $\mathbb{B}$.

**The answers agree here.** Every element of the stratum is invertible with distinct eigenvalues: both questions of the arrangement receive the positive answer. The doubly N-regular case is non-empty and open, which is why the independence of the two conditions is not vacuous. The general tangency and independence of the two cones are in *Introduction to the Four Strata of N-Regularity and Radiality*.

## Real Slices

On the quaternion slice $\mathbb{B}_H$, where all four coordinates $Q_t,Q_x,Q_y,Q_z$ are real, both invariants are sums of squares, $N=Q_t^2+B^2$ and $B^2=Q_x^2+Q_y^2+Q_z^2$, so both conditions are statements of non-vanishing:

$$
\boxed{\ \Sigma_{11}\cap\mathbb{B}_H=\{\tilde Q\neq0,\ \vec Q\neq0\}\ }
$$

The first condition excludes the origin alone; the second excludes the time axis $\mathbb{R}e_t$. The stratum is therefore the complement, in the four-dimensional real space, of a point and a line: it is $\mathbb{R}^4$ with the origin and the whole rest frame removed, and it is connected and open, as it must be.

**The distinguished real slice.** In the real slice of the algebra the scalar part is the frequency and the vector part the momentum, and the slice is $\mathbb{B}_\Psi$. The excluded line $\mathbb{R}e_t$ is the rest frame — non-zero frequency, zero momentum, the scalar line of the scaled unipotent stratum $\Sigma_{10}$ — and the excluded cone $Q_t^2=|\vec q'|^2$ is the lightlike case. What remains is the set of **massive states in motion**: a non-zero momentum, and a frequency not on the light cone. This is the regime of *The Region of Mass in Motion*, and it is exactly the set on which the spectral decomposition and the polar word are both available. On the quaternion slice the same reading is carried by the complement of a point and a line, the cone having collapsed to its apex.

**The indefinite slices.** On $\mathbb{B}_\Psi$, with $Q_t\in\mathbb{R}$ and $\vec Q=i\vec q'$, $\vec q'\in\mathbb{R}^3$, the invariants are $N=Q_t^2-|\vec q'|^2$ and $B^2=-|\vec q'|^2$, so the conditions are $|\vec q'|\neq0$ and $Q_t^2\neq|\vec q'|^2$: the stratum is the complement of the time axis and of the light cone, with both the timelike and the spacelike regions included. On $\mathbb{B}_\Phi$, with $Q_t=i\omega$ and $\vec Q=\vec q$ real, the two invariants exchange roles and the two excluded sets are the same two sets. On every real slice, therefore, the stratum is open and dense and its complement is the union of a line and a cone; only on $\mathbb{B}_H$ does the norm cone collapse to the single point $0$, while the spectral cone becomes the time axis $\mathbb{R}e_t$, because $N$ and $B^2$ are then sums of squares.

## Consequences

**Eigenbasis.** It exists. The genuine two-term spectral decomposition is

$$
\tilde Q=\lambda_+e_++\lambda_-e_-,\qquad
e_\pm=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_\pm-\lambda_\mp}.
$$

It is unique. The eigenbasis $(e_+,\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},e_-)$ is unique with the normalisation fixed. Both eigenvalues are non-zero and distinct, and both idempotents are non-trivial. This is the only stratum in which all of these hold at once.

**The flow.** The element supplies the pure root $\vec U=\vec Q/B$ of $-1$, and $e^{\theta\tilde Q}=e^{\theta Q_t}W(-\theta,B/2\pi)$, with $W$ the Fourier kernel of *Biquaternion Continuous Harmonic Analysis*, §*The Fourier Kernel*. The Hermitian norm of the flow, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*
=\lvert e^{\theta Q_t}\rvert^2
\left(\lvert\cos(B\theta)\rvert^2+\lvert\sin(B\theta)\rvert^2\,\lVert\vec U\rVert^2\right),
\qquad
\lVert\vec U\rVert^2\ge1,
$$

with equality exactly when $\vec U$ is real, that is, when the element is normal: $\tilde Q\tilde Q^*=\tilde Q^*\tilde Q$, with $\tilde X^*=\overline{\tilde X^\natural}$ (*The Biquaternion Eigenvalue Decomposition*, §*The Hermitian Case*). The eigenbasis is orthogonal for the Hermitian form exactly in that case. The flow is $*$-unitary for the Hermitian form exactly when $Q_t\in i\mathbb{R}$ and $\vec Q\in\mathbb{R}^3$, and self-adjoint for the Hermitian form exactly when $Q_t\in\mathbb{R}$ and $\vec Q\in i\mathbb{R}^3$; these are the material and Hermitian sub-strata, and normality implies neither. The generic element of $\Sigma_{11}$ has complex eigenvalues and a growing norm.

**Polar decomposition.** It exists and is finite: the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}=\sqrt{\lambda_+\lambda_-}\neq0$, so the modulus–unit polar decomposition of *The Complete Polar Decomposition of an N-Regular Biquaternion* applies. The stratum is the only one in which the polar word and the spectral decomposition are simultaneously available: in $\Sigma_{01}$ the polar word fails while the spectral decomposition survives, and in $\Sigma_{10}$ the spectral decomposition fails while the polar word survives.

**One-sided operators.** $L_{\tilde Q}$ and $R_{\tilde Q}$ are bijections of complex rank $4$ with zero kernel, and both annihilators vanish. Together with the eigenbasis, this is the full non-degenerate package.

**The generic case.** Every statement proved for a generic element of $\mathbb{B}$ — invertible, semisimple, with distinct eigenvalues, unique eigenprojectors and a finite polar word — holds on $\Sigma_{11}$ and fails somewhere on its complement. The stratum has full measure, and its complement is the arrangement of the two cones.

## The Generators, the Eigenvalues, and the Element

**The root and the two idempotents.**

$$
\boxed{\ \vec{Ζ}=-\frac{i}{B}\vec Q=-\frac{iQ_x}{B}\vec e_x-\frac{iQ_y}{B}\vec e_y-\frac{iQ_z}{B}\vec e_z,\qquad \vec{Ζ}^2=e_t\ }
$$

$$
\boxed{\ \tilde\Pi_{\mathrm{id},++}=\frac12\left(e_t-\frac{i}{B}\vec Q\right)=\frac12 e_t-\frac{iQ_x}{2B}\vec e_x-\frac{iQ_y}{2B}\vec e_y-\frac{iQ_z}{2B}\vec e_z\ }
$$

$$
\boxed{\ \tilde\Pi_{\mathrm{id},--}=\frac12\left(e_t+\frac{i}{B}\vec Q\right)=\frac12 e_t+\frac{iQ_x}{2B}\vec e_x+\frac{iQ_y}{2B}\vec e_y+\frac{iQ_z}{2B}\vec e_z\ }
$$

**The two nilpotents.** Put $\vec w=\vec e_x+\vec e_y+\vec e_z$ and $\Sigma=Q_x+Q_y+Q_z$. Away from the exceptional cone $\Sigma^2=3B^2$, they are

$$
\boxed{\ \vec\Pi_{\mathrm{nil},-+}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q+\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}}\ }
$$

$$
\boxed{\ \vec\Pi_{\mathrm{nil},+-}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q-\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}}\ }
$$

with the normalisation $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ for one fixed square root; on the exceptional cone the axis charts replace the symmetric formula.

**The two eigenvalues.**

$$
\boxed{\ \lambda_+=Q_t+iB\ }
$$

$$
\boxed{\ \lambda_-=Q_t-iB\ }
$$

with $\lambda_++\lambda_-=2Q_t$ and $\lambda_+\lambda_-=\langle\tilde Q\rangle_{\natural}$.

**The element.** In the eigenbasis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$,

$$
\boxed{\ \tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+0\cdot\vec\Pi_{\mathrm{nil},+-}+0\cdot\vec\Pi_{\mathrm{nil},-+}+\lambda_-\tilde\Pi_{\mathrm{id},--}\ }
$$

$$
\boxed{\ \tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}
=\frac{\lambda_++\lambda_-}{2}e_t+\frac{\lambda_+-\lambda_-}{2}\vec{Ζ}
=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\ }
$$

with $\vec{Ζ}=-i\vec Q/B$. The eigenvalues weight the operator, not the element: in this basis $L_{\tilde Q}$ has the diagonal values $\lambda_+,\lambda_+,\lambda_-,\lambda_-$, and $R_{\tilde Q}$ the values $\lambda_+,\lambda_-,\lambda_+,\lambda_-$. The sum weighted by them, $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_+\vec\Pi_{\mathrm{nil},+-}+\lambda_-\vec\Pi_{\mathrm{nil},-+}+\lambda_-\tilde\Pi_{\mathrm{id},--}$, is not $\tilde Q$.

## The Hermitian Subspace and the Anti-Hermitian Subspace

The two subspaces are the eigenspaces of the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ for the eigenvalues $+1$ and $-1$:

$$
\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\},\qquad
\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}.
$$

Each has real dimension four. On $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^3$, so

$$
B^2=-|\vec q'|^2,\qquad N=q_t^2-|\vec q'|^2;
$$

on $\mathbb{B}_{\Phi}$ it is $\tilde Q=iq'_te_t+\vec q$ with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$, so

$$
B^2=|\vec q|^2,\qquad N=|\vec q|^2-q'_t{}^2.
$$

In both spaces the vector square is, up to sign, a sum of three real squares, so $B^2\neq0$ is exactly the non-vanishing of the vector part. Multiplication by $i$ exchanges the two subspaces and negates both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves every stratum and carries $\Sigma_{11}\cap\mathbb{B}_{\Psi}$ onto $\Sigma_{11}\cap\mathbb{B}_{\Phi}$; the inverse move is multiplication by $-i$.

### The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the conditions $B^2\neq0$ and $N\neq0$ read

$$
|\vec q'|\neq0,\qquad q_t^2\neq|\vec q'|^2.
$$

Hence

$$
\Sigma_{11}\cap\mathbb{B}_{\Psi}
=\{\tilde Q=q_te_t+i\vec q':\ \vec q'\neq0,\ q_t^2\neq|\vec q'|^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_te_t+iq\vec u,\qquad q_t\in\mathbb{R},\quad q>0,\quad \vec u\in S^2,\quad q_t\neq\pm q.\ }
$$

The parameters are one real number $q_t$, one positive real number $q$ and two real coordinates on the sphere $S^2$, so the intersection has real dimension $4$. The excluded sets are the time axis $q=0$ and the light cone $q_t^2=q^2$, so $\Sigma_{11}\cap\mathbb{B}_{\Psi}$ is the complement of a line and a cone in $\mathbb{R}^4$.

The characteristic polynomial is

$$
X^2-2q_tX+(q_t^2-q^2)=(X-q_t-q)(X-q_t+q),
$$

with the two real, distinct, non-zero eigenvalues $\lambda_\pm=q_t\pm q$. The element is Hermitian, and the spectral idempotents

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u)
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u)
$$

are again Hermitian and orthogonal; explicitly

$$
\tilde Q=(q_t+q)\,\tfrac12(e_t+i\vec u)+(q_t-q)\,\tfrac12(e_t-i\vec u).
$$

Thus the Hermitian slice is the normal slice: it consists of the elements with real spectrum and an orthogonal eigenbasis for the Hermitian form.

### The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the conditions $B^2\neq0$ and $N\neq0$ read

$$
|\vec q|\neq0,\qquad q'_t{}^2\neq|\vec q|^2.
$$

Hence

$$
\Sigma_{11}\cap\mathbb{B}_{\Phi}
=\{\tilde Q=iq'_te_t+\vec q:\ \vec q\neq0,\ q'_t{}^2\neq|\vec q|^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=iq'_te_t+r\vec u,\qquad q'_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\quad q'_t\neq\pm r.\ }
$$

Again there are four real parameters. The characteristic polynomial is

$$
X^2-2iq'_tX+(r^2-q'_t{}^2)=\bigl(X-i(q'_t+r)\bigr)\bigl(X-i(q'_t-r)\bigr),
$$

with the two purely imaginary, distinct, non-zero eigenvalues $i(q'_t\pm r)$. The spectral idempotents are Hermitian,

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t- i\vec u),\qquad
\tilde Q=i(q'_t+r)\,\tfrac12(e_t-i\vec u)+i(q'_t-r)\,\tfrac12(e_t+i\vec u).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+ i\vec u),\qquad
\tilde Q=i(q'_t+r)\,\tfrac12(e_t-i\vec u)+i(q'_t-r)\,\tfrac12(e_t+i\vec u).
$$

## The Centre Subspace and the Vector Subspace

The two subspaces are the eigenspaces of the quaternion conjugation ${}^{\natural}$ for $+1$ and $-1$:

$$
\mathbb{B}_{C}=\{\tilde Q:\tilde Q^{\natural}=\tilde Q\}=\mathbb{C}e_t,\qquad
\mathbb{B}_{V}=\{\tilde Q:\tilde Q^{\natural}=-\tilde Q\}=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}.
$$

They are complementary, of real dimensions $2$ and $6$. On the centre $B^2=0$ and $N=Q_t^2$; on the vector subspace $Q_t=0$ and $N=B^2$.

### The Centre Subspace

On $\mathbb{B}_{C}$ the element is $\tilde Q=Q_te_t$ with $Q_t\in\mathbb{C}$, so $B^2=0$. The condition $B^2\neq0$ therefore fails everywhere, and

$$
\Sigma_{11}\cap\mathbb{B}_{C}=\varnothing.
$$

The centre meets only the two strata of the non-radial cone: $\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{C}^{\times}e_t$, the scalar line of the scaled unipotents, and $\Sigma_{00}\cap\mathbb{B}_{C}=\{0\}$. Its matrices are the scalar matrices $Q_t\mathrm I_4$ and $Q_t\mathrm I_2$.

### The Vector Subspace

On $\mathbb{B}_{V}$ the element is $\tilde Q=\vec Q$ with $\vec Q\in\mathbb{C}^3$, $Q_t=0$, so $N=B^2$. The two conditions reduce to the single condition $B^2=\vec Q\cdot\vec Q\neq0$, and

$$
\Sigma_{11}\cap\mathbb{B}_{V}=\{\vec Q\in\mathbb{C}^3:\ \vec Q\cdot\vec Q\neq0\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=B\,\vec U,\qquad B\in\mathbb{C}^{\times},\quad \vec U\in\mathbb{C}^3,\quad \vec U\cdot\vec U=1,\ }
$$

with the twofold redundancy $(B,\vec U)\sim(-B,-\vec U)$ removed by fixing one branch of the square root of $B^2$. Equivalently, writing $\vec Q=\vec\alpha+i\vec\beta$ with $\vec\alpha,\vec\beta\in\mathbb{R}^3$,

$$
B^2=\bigl(|\vec\alpha|^2-|\vec\beta|^2\bigr)+2i\,\vec\alpha\cdot\vec\beta\neq0,
$$

so the excluded set is the complex cone $\{|\vec\alpha|=|\vec\beta|,\ \vec\alpha\perp\vec\beta\}$ of real dimension $4$. The intersection has complex dimension $3$ and real dimension $6$: the vector subspace of real dimension $6$ minus the N-null cone of real dimension $4$.

The characteristic polynomial is $X^2+B^2$, with the two distinct non-zero eigenvalues $\lambda_\pm=\pm iB$. The spectral idempotents are

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t- i\vec U),
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+ i\vec U),
$$

and $\tilde Q=B\vec U=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$.

## The Quaternion Subspace and the Anti-Quaternion Subspace

The two subspaces are the fixed and anti-fixed spaces of the coefficient conjugation $\bar{\cdot}$:

$$
\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q:\bar{\tilde Q}=-\tilde Q\}=i\mathbb{B}_{H}.
$$

Each has real dimension four. On $\mathbb{B}_{H}$ the coordinates $q_t,q_x,q_y,q_z$ are real, so $B^2=|\vec q|^2$ and $N=q_t^2+|\vec q|^2$; on $\mathbb{B}_{iH}$ the element is $i(r_te_t+\vec r)$ with real coordinates, so $B^2=-|\vec r|^2$ and $N=-(r_t^2+|\vec r|^2)$. In both spaces the two invariants are sums of squares, with a sign, so $B^2\neq0$ is the non-vanishing of the vector part and $N\neq0$ follows from it. Multiplication by $i$ exchanges the two subspaces and preserves every stratum.

### The Quaternion Subspace

In $\mathbb{B}_{H}$ the conditions $B^2\neq0$, $N\neq0$ read $|\vec q|^2\neq0$ and $q_t^2+|\vec q|^2\neq0$; the second is automatic from the first. Hence

$$
\Sigma_{11}\cap\mathbb{B}_{H}=\{\tilde Q=q_te_t+\vec q:\ q_t\in\mathbb{R},\ \vec q\in\mathbb{R}^3\setminus\{0\}\}=\mathbb{B}_{H}\setminus\mathbb{R}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_te_t+r\vec u,\qquad q_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\ }
$$

of real dimension $4$. The complement in $\mathbb{B}_{H}$ is the time axis $\mathbb{R}e_t$, which is $\Sigma_{10}\cap\mathbb{B}_{H}$: the rest frame. The characteristic polynomial is $X^2-2q_tX+(q_t^2+r^2)$, with the complex conjugate eigenvalues $q_t\pm ir$, distinct and non-zero.

### The Anti-Quaternion Subspace

In $\mathbb{B}_{iH}$ the conditions read $|\vec r|^2\neq0$ and $r_t^2+|\vec r|^2\neq0$, the second again automatic. Hence

$$
\Sigma_{11}\cap\mathbb{B}_{iH}=\{i(r_te_t+\vec r):\ r_t\in\mathbb{R},\ \vec r\in\mathbb{R}^3\setminus\{0\}\}=i\mathbb{B}_{H}\setminus i\mathbb{R}e_t.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=i(r_te_t+r\vec u),\qquad r_t\in\mathbb{R},\quad r>0,\quad \vec u\in S^2,\ }
$$

of real dimension $4$. The characteristic polynomial is $X^2-2ir_tX-(r_t^2+r^2)$, with the eigenvalues $ir_t\pm r$, distinct and non-zero. The complement in $i\mathbb{B}_{H}$ is $i\mathbb{R}e_t=\Sigma_{10}\cap\mathbb{B}_{iH}$.

## The Three Matrix Representations

The three matrix models are the axis-free left regular matrix $L_{\mathrm{axf}}(\tilde Q)$ in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. The right matrices $R_{\mathrm{axf}}(\tilde Q)$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have the same trace, determinant, characteristic polynomial, rank and spectrum as their left counterparts. In every model the invariants of the element are the coefficients of the characteristic polynomial: $\operatorname{tr}L_{\mathrm{axf}}=4Q_t$, $\det L_{\mathrm{axf}}=N^2$, $\operatorname{tr}A=2Q_t$, $\det A=N$, and

$$
\chi_{L_{\mathrm{axf}}}(X)=\chi_{L(\tilde Q)}(X)=\bigl(X^2-2Q_tX+N\bigr)^2,\qquad \chi_A(X)=X^2-2Q_tX+N.
$$

### The $M_4(\mathbb{C})$ Axis-Free Representation

In the coefficient basis the left regular matrix is

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$

For $\tilde Q\in\Sigma_{11}$ one has $N=Q_t^2+B^2\neq0$ and $B^2\neq0$. The characteristic polynomial is

$$
(X-\lambda_+)^2(X-\lambda_-)^2,\qquad \lambda_\pm=Q_t\pm iB,
$$

the trace is $4Q_t$, the determinant is $N^2=\lambda_+^2\lambda_-^2\neq0$, and the matrix has rank four. It is semisimple, with minimal polynomial $(X-\lambda_+)(X-\lambda_-)$, and it decomposes as

$$
L_{\mathrm{axf}}(\tilde Q)=\lambda_+L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},++})+\lambda_-L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},--}).
$$

The two spectral projectors $L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},++}),\quad L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id},--})$ each have trace $2$, rank $2$, determinant $0$ and characteristic polynomial $X^2(X-1)^2$.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix},
\qquad \det A=N,\quad \operatorname{tr}A=2Q_t.
$$

On $\Sigma_{11}$ the characteristic polynomial is

$$
X^2-2Q_tX+N=(X-\lambda_+)(X-\lambda_-),
$$

with the two distinct non-zero roots $\lambda_\pm=Q_t\pm iB$. The matrix is invertible, of rank two, semisimple, with minimal polynomial $(X-\lambda_+)(X-\lambda_-)$; it is diagonalisable, and its spectral projectors are

$$
P_+=\frac{A-\lambda_-\mathrm I_2}{\lambda_+-\lambda_-}=\mathsf M_2(\tilde\Pi_{\mathrm{id},++}),\qquad A=\lambda_+P_++\lambda_-P_-.
,\qquad 
P_-=\frac{A-\lambda_+\mathrm I_2}{\lambda_--\lambda_+}=\mathsf M_2(\tilde\Pi_{\mathrm{id},--}),\qquad A=\lambda_+P_++\lambda_-P_-.
$$

### The $M_4(\mathbb{C})$ Pauli Representation

The repeated $4\times4$ Pauli left matrix is

$$
L(\tilde Q)=\mathrm I_2\otimes A=
\begin{pmatrix}
a&b&0&0\\
c&d&0&0\\
0&0&a&b\\
0&0&c&d
\end{pmatrix},
\qquad
a=Q_t-iQ_z,\quad b=-iQ_x-Q_y,\quad c=-iQ_x+Q_y,\quad d=Q_t+iQ_z.
$$

For $\tilde Q\in\Sigma_{11}$ its characteristic polynomial is $(X-\lambda_+)^2(X-\lambda_-)^2$, its determinant is $N^2\neq0$, its rank is four, and

$$
L(\tilde Q)=\lambda_+(\mathrm I_2\otimes P_+)+\lambda_-(\mathrm I_2\otimes P_-).
$$

The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties, with the eigenvalues $\lambda_\pm$ each of multiplicity two.

### The Matrix Forms in the Subspaces

Substituting the coordinates of the six subspaces into the displays above, with $\vec q'=(q'_x,q'_y,q'_z)$ and $\vec q=(q_x,q_y,q_z)$ real, gives the following forms. In every row $L(\tilde Q)=\mathrm I_2\otimes A$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$; $R_{\mathrm{axf}}$ is obtained from $L_{\mathrm{axf}}$ by the transpose-and-signs identity of *$M_4(\mathbb{C})$ Axis-Free Representation*.

**Hermitian.** With $Q_t=q_t\in\mathbb{R}$ and $Q_k=iq'_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-iq'_x&-iq'_y&-iq'_z\\
iq'_x&q_t&-iq'_z&iq'_y\\
iq'_y&iq'_z&q_t&-iq'_x\\
iq'_z&-iq'_y&iq'_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y\\
q'_x+iq'_y&q_t-q'_z
\end{pmatrix}.
$$

On $\Sigma_{11}$ one has $\vec q'\neq0$ and $q_t\neq\pm|\vec q'|$; the matrix $A$ is Hermitian with the real eigenvalues $q_t\pm|\vec q'|$.

**Anti-Hermitian.** With $Q_t=iq'_t$ and $Q_k=q_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
iq'_t&-q_x&-q_y&-q_z\\
q_x&iq'_t&-q_z&q_y\\
q_y&q_z&iq'_t&-q_x\\
q_z&-q_y&q_x&iq'_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
iq'_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&iq'_t+iq_z
\end{pmatrix}.
$$

On $\Sigma_{11}$ one has $\vec q\neq0$ and $q'_t\neq\pm|\vec q|$; the matrix $A$ is anti-Hermitian with the purely imaginary eigenvalues $i(q'_t\pm|\vec q|)$.

**Centre.** With $Q_t\in\mathbb{C}$ and $\vec Q=0$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4,\qquad A=Q_t\mathrm I_2.
$$

The centre meets no point of $\Sigma_{11}$.

**Vector.** With $Q_t=0$ and $\vec Q\in\mathbb{C}^3$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
0&-Q_x&-Q_y&-Q_z\\
Q_x&0&-Q_z&Q_y\\
Q_y&Q_z&0&-Q_x\\
Q_z&-Q_y&Q_x&0
\end{pmatrix},
\qquad
A=\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix}.
$$

On $\Sigma_{11}$ one has $B^2\neq0$; both matrices are trace-free, with the eigenvalues $\pm iB$, and $\det L_{\mathrm{axf}}=B^4$, $\det A=B^2$.

**Quaternion.** With $q_t,q_k\in\mathbb{R}$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-q_x&-q_y&-q_z\\
q_x&q_t&-q_z&q_y\\
q_y&q_z&q_t&-q_x\\
q_z&-q_y&q_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&q_t+iq_z
\end{pmatrix}.
$$

On $\Sigma_{11}$ one has $\vec q\neq0$, and $A$ splits as $q_t\mathrm I_2$ plus an anti-Hermitian traceless matrix.

**Anti-quaternion.** With $Q_t=ir_t$ and $Q_k=ir_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
i\begin{pmatrix}
r_t&-r_x&-r_y&-r_z\\
r_x&r_t&-r_z&r_y\\
r_y&r_z&r_t&-r_x\\
r_z&-r_y&r_x&r_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
ir_t+r_z&r_x-ir_y\\
r_x+ir_y&ir_t-r_z
\end{pmatrix}.
$$

On $\Sigma_{11}$ one has $\vec r\neq0$, and $A$ splits as $ir_t\mathrm I_2$ plus a Hermitian traceless matrix.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$ |
| descriptions | $\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$, i.e. N-regular and radial; apotent; an invertible element with distinct eigenvalues; $\lambda_+e_++\lambda_-e_-$ with $\lambda_\pm$ distinct and non-zero; invertible with a non-trivial spectral decomposition relative to $\tilde Q$ |
| normal form | $\tilde Q=Q_te_t+B\vec U$, $\vec U^2=-e_t$, $B^2\neq0$; equivalently $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$ |
| scale | **none**: no potency, no non-zero multiple nilpotent, idempotent or unipotent — the name |
| coordinates | in the spectral frame; the conditions are $N\neq0$ and $B^2\neq0$ |
| subspaces | $\mathbb{B}_{\Psi}$: $q_te_t+iq\vec u$ with $q_t\neq\pm q$; $\mathbb{B}_{\Phi}$: $iq'_te_t+r\vec u$ with $q'_t\neq\pm r$; $\mathbb{B}_{C}$: empty; $\mathbb{B}_{V}$: $B\vec U$ with $B^2\neq0$; $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$: all elements with non-zero vector part |
| matrix models | $L_{\mathrm{axf}}$ and $L=\mathrm I_2\otimes A$ have eigenvalues $\lambda_\pm$ each twice, determinant $N^2$, rank $4$; $A$ has eigenvalues $\lambda_\pm$, determinant $N$, rank $2$; all are semisimple |
| geometry | open dense, of full measure; complex dimension $4$ and real dimension $8$; connected; complement the hypersurface $NB^2=0$ |
| elements | regular semisimple units; minimal polynomial $X^2-2Q_tX+N$, squarefree; centraliser $\mathbb{C}\oplus\mathbb{C}$ |
| stratum data | relative to the spectral pair |
| eigenbasis | normalised; unique with the normalisation fixed |
| annihilators | both zero; left and right multiplication bijective |
| inversion | closed: $\tilde Q^{-1}\in\Sigma_{11}$ |
| multiplication | $\Sigma_{11}\cdot\Sigma_{11}\subseteq\Sigma_{10}\cup\Sigma_{11}$, with both outcomes; not product-closed |
| squares | in $\Sigma_{11}$ when $Q_t\neq0$, on the scalar line when $Q_t=0$ |
| relation to the cones | off both cones; the cones are tangent along $\Sigma_{00}\setminus\{0\}$ |
| place in the arrangement | the distinct stratum: the one stratum where both answers are positive |

The stratum is the generic stratum. It is the set of invertibles with distinct non-zero eigenvalues, the complement of the union of the two cones, and the only stratum of the arrangement in which both questions — is the element invertible, and can its eigenvalues be told apart — receive the positive answer. It is what the algebra looks like when nothing degenerates. Its complement is the union of the two cones.

**In one line.**

$$
\boxed{\ \Sigma_{11}=\{N\neq0,\ B^2\neq0\}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)=\{Q_te_t+B\vec U:\ \vec U^2=-e_t,\ B^2\neq0\}\ }
$$

$$
\boxed{\ \tilde Q=\lambda_+\tfrac12\bigl(e_t+\vec{Ζ}\bigr)+\lambda_-\,\tfrac12\bigl(e_t-\vec{Ζ}\bigr),\qquad \lambda_\pm\in\mathbb{C}^\times,\ \lambda_+\neq\lambda_-,\ \vec{Ζ}^2=e_t,\ \vec{Ζ}\neq\pm e_t\ }
$$

An apotent element is invertible and Radial, semisimple with two distinct non-zero eigenvalues $\lambda_\pm=Q_t\pm iB$ and the unique spectral decomposition $\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}$, with $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$. No non-zero multiple is nilpotent, idempotent or unipotent, because scaling moves the pair of eigenvalues without ever making them equal or making either vanish: **the name is the name of a failure**. Parametrically the stratum is $\mathbb{C}^2$ of ordered eigenvalue pairs off the diagonal and the axes, times the non-trivial root quadric $\vec{Ζ}\cdot\vec{Ζ}=-1$ of complex dimension $2$, modulo the swap $(\lambda_+,\lambda_-,\vec{Ζ})\sim(\lambda_-,\lambda_+,-\vec{Ζ})$: complex dimension $4$, real dimension $8$, open, dense and connected in $\mathbb{B}$, and on the quaternion slice exactly the non-zero elements with non-zero vector part — the massive states in motion.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{11}$ | the N-Regular Radial Stratum, this article |
| $\Sigma_{01}$ | the N-Null Radial Stratum, the scaled idempotent stratum |
| $\Sigma_{10}$ | the N-Regular Non-Radial Stratum, the scaled unipotent stratum |
| $\Sigma_{00}$ | the N-Null Non-Radial Stratum, the nilpotent stratum |
| $\mathcal N=\{N=0\}$ | the N-null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\mathbb{B}^\times=\{N\neq0\}$ | the group of invertibles |
| $\lambda_\pm=Q_t\pm\beta$, $\beta=iB$ | the two eigenvalues |
| $e_+=\tilde\Pi_{\mathrm{id},++},\quad e_-=\tilde\Pi_{\mathrm{id},--}$ | the spectral idempotents, unique; the same pair in both notations |
| $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}$ | the modulus |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication, both bijective on the stratum |
| $\vec U=\vec Q/B$, $\vec U^2=-e_t$ | the pure unit of the element; $\mathbb{C}[\vec U]\cong\mathbb{C}$ with $\vec U\leftrightarrow i$ |
| $\vec{Ζ}=-i\vec U$ | the root of $+1$: $\vec{Ζ}^2=e_t$, $\vec{Ζ}\neq\pm e_t$; $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\vec{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\vec{Ζ})$ |
| $\vec\zeta,\vec\zeta'$ | the real and imaginary parts of the root, $\vec{Ζ}=\vec\zeta+i\vec\zeta'$, with $\lvert\vec\zeta'\rvert^2=\lvert\vec\zeta\rvert^2+1$, $\vec\zeta\perp\vec\zeta'$ |
| $q_{\mathrm r}$; $q_{\mathrm r2},q_{\mathrm r3}$ | the component of $\vec Q$ on a declared real unit axis and on an orthonormal pair perpendicular to it |
| $Q_{++},Q_{+-},Q_{-+},Q_{--}$ | the four coordinates |
| $\mathbb{B}_H$, $\mathbb{B}_{iH}$; $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$; $\mathbb{B}_C$, $\mathbb{B}_V$ | the quaternion and anti-quaternion subspaces; the Hermitian and anti-Hermitian subspaces; the centre and vector subspaces |

## Further Reading

- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the two conditions, the two cones and the four strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for potency in general and the proof of the potency of each stratum.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the square-root fibre over $\Sigma_{11}$.

- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the construction in full generality, the normalisation, the expansion of an arbitrary biquaternion and the spinor reading.
- [The N-Null Non-Radial Stratum: Nilpotent Elements](the-n-null-non-radial-stratum-nilpotent-elements.html), for $\Sigma_{00}$, the nilpotents and the origin.
- [The N-Null Radial Stratum: Scaled Idempotent Elements](the-n-null-radial-stratum-scaled-idempotent-elements.html), for $\Sigma_{01}$, the scaled idempotents.
- [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html), for $\Sigma_{10}$, the unipotents and the scalar line.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the N-null cone, its strata and the group of invertibles.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant, the spectral criterion and the non-radial cone.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$ and the unit factor.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
