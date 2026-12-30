# __One Axis in the Two Sectors: The Projectors and the Null Rays__

## Introduction

The algebra has two sectors, the Hermitian $\mathbb{B}_\Psi$ and the anti-Hermitian $\mathbb{B}_\Phi$, exchanged by multiplication by the central imaginary. One declared axis is one datum, and it has a reading in each sector: a pair of projectors on the Hermitian side and a pair of null rays on the anti-Hermitian side. This article states both readings, proves that they are two readings of one datum, and states exactly what does not pass from one to the other.

**Question.** What is one declared axis in the Hermitian sector and in the anti-Hermitian sector, and what of the first reading transfers to the second?

**Answer.** In $\mathbb{B}_\Psi$ the axis is the Hermitian involution $S=i\vec u_{\mathrm r}$ and its two projectors $\tilde\Pi_{\mathrm{id},\pm\pm}$; in $\mathbb{B}_\Phi$ it is the pure unit $\vec u_{\mathrm r}$ and the two $N$-null elements $i\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(ie_t\mp\vec u_{\mathrm r})$, the two future null rays along the axis. The map between the readings is multiplication by $i$; it is a real-linear bijection, it reverses products, it kills idempotence, and it turns the weight into its negative. No algebra homomorphism, no state and no probability pass from one sector to the other.

## The Two Sectors and the Switch

**Definition.** The **Hermitian** and **anti-Hermitian** sectors are
$$
\mathbb{B}_\Psi=\{q_te_t+i\vec v: q_t\in\mathbb{R},\ \vec v\in\mathbb{R}^{3}\},\qquad
\mathbb{B}_\Phi=\{iq_te_t+\vec w: q_t\in\mathbb{R},\ \vec w\in\mathbb{R}^{3}\},
$$
the $+1$ and $-1$ eigenspaces of the star; $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ with both halves of real dimension four.

**Theorem (the switch).** Multiplication by $i$ is a real-linear bijection exchanging the two sectors, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$ and $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$, and it satisfies
$$
(iX)^{*}=-iX^{*},\qquad (iX)(iY)=-XY .
$$
It is not a complex-linear map, not an algebra homomorphism, and not a homomorphism of any kind for the product.
*Proof.* The star is conjugate-linear, so $(iX)^*=(-i)X^*$, which sends a Hermitian element to an anti-Hermitian one and back. The product display is $i^{2}XY=-XY$. A homomorphism would have to send $e_t$ to $e_t$ and products to products, and it sends $XY$ to $-(XY)$.

**Theorem (the sector mechanism of the two products).** For Hermitian $H_1,H_2$ the commutator is anti-Hermitian and the Jordan product is Hermitian; for anti-Hermitian $X,Y$ the Jordan product is Hermitian and the commutator is anti-Hermitian.
*Proof.* $[H_1,H_2]^{*}=[H_2,H_1]=-[H_1,H_2]$ and $\{H_1,H_2\}^{*}=\{H_1,H_2\}$ by the star's anti-multiplicativity; for anti-Hermitian elements $X^*=-X$, $Y^*=-Y$, so $(XY+YX)^{*}=YX+XY$.

## The Norm on the Two Sectors

**Definition.** The **norm** of $\tilde Q=Q_te_t+\vec Q$ is
$$
N(\tilde Q):=Q_t^{2}+\vec Q\cdot\vec Q=Q_t^{2}+B^{2}=\tfrac12\bigl(\tau(\tilde Q)^{2}-\tau(\tilde Q^{2})\bigr),
$$
the determinant of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html); an element is **$N$-null** when $N(\tilde Q)=0$.

**Theorem (the two inertias).** On $\mathbb{B}_\Psi$,
$$
N(q_te_t+i\vec v)=q_t^{2}-|\vec v|^{2},
$$
of real inertia $(1,3)$; on $\mathbb{B}_\Phi$,
$$
N(iq_te_t+\vec w)=-q_t^{2}+|\vec w|^{2},
$$
of real inertia $(3,1)$. The $N$-null set of $\mathbb{B}_\Phi$ is the light cone $q_t^{2}=|\vec w|^{2}$ of the real four coordinates.
*Proof.* $\vec Q\cdot\vec Q=(i\vec v)^{2}=-|\vec v|^{2}$ on the Hermitian side and $\vec Q=\vec w$ real on the other; the inertia is the sign count of the displayed form.

**Corollary (what the flat form is).** $\mathbb{B}_\Phi$, with the four real coordinates $(q_t,\vec w)$ and the norm $N$, is Minkowski space of signature $(3,1)$; the Hermitian sector with its norm is the same four-space of the opposite signature $(1,3)$; and the switch $i\cdot$ exchanges them.
*Proof.* The identification of the coordinates is the definition, and $N(iX)=-N(X)$ for $X$ Hermitian, by the two displays.

## One Axis, Two Readings

**The reading in $\mathbb{B}_\Psi$.** The axis $\vec u_{\mathrm r}$ enters the Hermitian sector as the involution
$$
S=i\vec u_{\mathrm r}\in\mathbb{B}_\Psi,\qquad S^{*}=S,\qquad S^{2}=e_t,\qquad \tau(S)=0,
$$
with the projectors $\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(e_t\pm S)$ of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html): Hermitian, idempotent, orthogonal, complete, rank one, the **measurement axis**.

**The reading in $\mathbb{B}_\Phi$.** The same axis enters the anti-Hermitian sector through the images of the projectors:
$$
i\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12\bigl(i e_t\mp\vec u_{\mathrm r}\bigr)\in\mathbb{B}_\Phi .
$$

**Theorem (the two null rays).** The elements $i\tilde\Pi_{\mathrm{id},\pm\pm}$ are anti-Hermitian, $N$-null, of trace $i$, and they are the two future null rays along the axis:
$$
\bigl(i\tilde\Pi_{\mathrm{id},\pm\pm}\bigr)^{*}=-i\tilde\Pi_{\mathrm{id},\pm\pm},\qquad N\bigl(i\tilde\Pi_{\mathrm{id},\pm\pm}\bigr)=0,\qquad \tau\bigl(i\tilde\Pi_{\mathrm{id},\pm\pm}\bigr)=i,
$$
and in the coordinates of $\mathbb{B}_\Phi$ they are $q_t=\tfrac12$, $\vec w=\mp\tfrac12\vec u_{\mathrm r}$, with $q_t>0$.
*Proof.* The star of the image is $-i\tilde\Pi_{\mathrm{id},\pm\pm}$ by the switch theorem. The coordinates: $i\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(ie_t\pm i^{2}\vec u_{\mathrm r})=\tfrac12(ie_t\mp\vec u_{\mathrm r})$, so $q_t=\tfrac12$ and $\vec w=\mp\tfrac12\vec u_{\mathrm r}$; then $N=-\tfrac14+\tfrac14=0$ and the ray is future-pointing. The trace is $i\tau(\tilde\Pi)=i$ by complex linearity.

**Theorem (one datum, two readings).** The two displays are related by the switch: $i\cdot$ maps the projectors to the null rays and the involution $S$ to the pure unit $\vec u_{\mathrm r}$. The datum is the axis; the two readings add no parameter.
*Proof.* $i\tilde\Pi_{\mathrm{id},\pm\pm}$ are the images by definition, and $iS=i(i\vec u_{\mathrm r})=-\vec u_{\mathrm r}$, the other null direction of the same axis.

**Corollary (the sphere and the cone).** The map
$$
\tilde\rho=\tfrac12(e_t+i\vec n)\longmapsto i\tilde\rho=\tfrac12\bigl(ie_t-\vec n\bigr)
$$
is a bijection from the pure states (the Bloch sphere of [The Biquaternion Algebra and Its Involution](the-biquaternion-algebra-and-its-involution-conventions-for-the-reduced-theory.html)) onto the set of the $N$-null elements of $\mathbb{B}_\Phi$ with $q_t=\tfrac12$.
*Proof.* Purity is $|\vec n|=1$; the image has $q_t=\tfrac12$ and $\vec w=-\tfrac12\vec n$, so $N=\tfrac14-\tfrac14=0$; conversely a null element with $q_t=\tfrac12$ has $|\vec w|=\tfrac12$, and $\vec n=-2\vec w$ is a unit vector.
*Reading.* The pure boundary of the state set and the section of the light cone at $q_t=\tfrac12$ are exchanged by the switch; the exchange is a bijection of sets, not a homomorphism.

## What Does Not Transfer

**Idempotence fails.** $(iP)^{2}=-P^{2}=-P$, so a projector's image has square minus itself; it is not an idempotent and it is not a projector of any pair. Hence no Peirce decomposition at the pair, no corners, no nilpotents, no coordinate calculus: the whole Peirce apparatus of [One Declared Axis](one-declared-axis-the-involution-the-projectors-and-the-peirce-corners.html) and [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html) requires the Hermitian sector.

**The weight changes sign.** For a state $\tilde\rho$ of $\mathbb{B}_\Psi$ and a projector $P$,
$$
\tau\bigl((iP)(i\tilde\rho)\bigr)=-\tau(P\tilde\rho)=-p,
$$
so the product of the two images is minus the weight: it is not a probability, and no Born pairing exists on $\mathbb{B}_\Phi$.
*Proof.* $(iP)(i\tilde\rho)=-P\tilde\rho$ and the trace is linear.

**No state.** Positivity is defined on the Hermitian sector, where the spectrum of a Hermitian element is real; an element of $\mathbb{B}_\Phi$ has a purely imaginary trace and cannot be a state. The material reading of the axis is a pair of directions, not a pair of alternatives with weights.

**No homomorphism, no functor.** By the switch theorem there is no algebra homomorphism carrying the Hermitian side to the anti-Hermitian side; the two readings of the axis are joined by a real-linear bijection of sets and by the same four coordinates, and by nothing stronger.

**What the section does not claim.** It does not claim that a light ray is a measurement or that a measurement is a null field; it does not claim a second declaration; it does not claim a positivity on the material sector, a dynamics or a scale. The two sectors share the axis and the four coordinates, and they share no algebra.

## Summary

- $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ with the Hermitian and the anti-Hermitian sectors of real dimension four; the switch $i\cdot$ is a real-linear bijection exchanging them, with $(iX)^{*}=-iX^{*}$ and $(iX)(iY)=-XY$.
- The commutator of the Hermitian sector lies in the material sector, the Jordan product of the material sector lies in the Hermitian sector.
- $N$ has inertia $(1,3)$ on $\mathbb{B}_\Psi$ and $(3,1)$ on $\mathbb{B}_\Phi$; the null set of $\mathbb{B}_\Phi$ is the light cone.
- The axis is read in $\mathbb{B}_\Psi$ as the involution $S=i\vec u_{\mathrm r}$ and its projectors; in $\mathbb{B}_\Phi$ as the two $N$-null elements $\tfrac12(ie_t\mp\vec u_{\mathrm r})$, of trace $i$ and $q_t=\tfrac12$.
- The switch maps the Bloch sphere onto the section $q_t=\tfrac12$ of the light cone.
- Idempotence, the Peirce apparatus, positivity, the state and the Born weight do not transfer; the product of two images is minus the original.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | the Hermitian and the anti-Hermitian sectors |
| $i\cdot$ | the switch, a real-linear bijection of the sectors |
| $N(\tilde Q)=Q_t^{2}+B^{2}$ | the norm (the determinant) |
| $i\tilde\Pi_{\mathrm{id},\pm\pm}=\tfrac12(ie_t\mp\vec u_{\mathrm r})$ | the two $N$-null rays along the axis |
| $q_t,\vec w$ | the coordinates of $\mathbb{B}_\Phi$ |
| $\tau(i\tilde\Pi_{\mathrm{id},\pm\pm})=i$ | the trace of a null ray |

## Further Reading

- [One Axis, Two Sectors: The Measurement Axis and the Null Ray](../articles_physics/one-axis-two-sectors-the-measurement-axis-and-the-null-ray.html), the same reading in the physics corpus.
- [The Particular Null Direction: One Declared Axis, Its Idempotent and the Light Ray It Names](../articles_physics/the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html), for the light ray named by the axis.
- [The Sign of the Norm on the Two Sectors](synthesis-the-sign-of-the-norm-on-the-two-sectors.html), for the two inertias and the sign rule of the exchange.
- [The Two Sectors and the Exchange on the Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-biquaternion-algebra.html), for the decomposition and the exchange in the general setting.
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](../articles_physics/the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html), for the action of the switch on a Peirce basis.
- [The Two Sectors and the Exchange on the Reduced Biquaternion Algebra](the-two-sectors-and-the-exchange-on-the-reduced-biquaternion-algebra.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
