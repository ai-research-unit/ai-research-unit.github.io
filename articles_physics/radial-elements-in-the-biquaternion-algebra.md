# __Radial Elements in the Biquaternion Algebra__

----> <a href="../articles_physics_simplified/radial-elements-in-the-biquaternion-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This entry reads the mathematics of *Radial Elements in the Biquaternion Algebra*: the discriminant $B$, the Radial elements and the Non-Radial elements. Radiality is the spectral condition of the algebra, and it is not the norm condition. The norm $N=Q_t^{2}+B^{2}$ asks whether an element is invertible; the discriminant square $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ asks whether its two eigenvalues are distinct.

The two conditions are independent. An element can be invertible and non-radial — the rest frame of a massive particle is the simplest case — and it can be on the zero-divisor cone and radial, as the light cone is. The physical name of $B$ is therefore a momentum magnitude on the material sector and a half-gap on the informational sector; it is not a mass. That distinction is the whole content of the entry.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the discriminant square $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, the vector identity $\vec Q^{2}=-B^{2}e_t$, scaling, the zero set, its parametrisation, the six subspaces and the matrix readings | [The Discriminant $B$ of the Biquaternion Algebra](../articles_maths/the-discriminant-b-of-the-biquaternion-algebra.html) |
| the Radial criterion $B\neq0$, equivalence with $\vec Q^{2}\neq0$, the complement of the discriminant cone, the parametrisation $Q_te_t+B\vec\zeta$ with $\vec\zeta^{\,2}=e_t$, the six subspaces, products and matrices | [Radial Elements in the Biquaternion Algebra](../articles_maths/radial-elements-in-the-biquaternion-algebra.html) |
| the Non-Radial criterion $B=0$, the discriminant cone, the scalar line and the non-scalar cone, the six subspaces and the matrix readings | [Non-Radial Elements in the Biquaternion Algebra](../articles_maths/non-radial-elements-in-the-biquaternion-algebra.html) |

## The Results in Brief

- $B^{2}(\tilde Q)=Q_x^{2}+Q_y^{2}+Q_z^{2}$, and $\vec Q^{2}=-B^{2}e_t$. The discriminant depends on the vector part alone and is homogeneous of degree two in it.
- $\tilde Q$ is Radial exactly when $B^{2}\neq0$, equivalently when the vector part has non-zero square. It is Non-Radial when $B^{2}=0$.
- The Non-Radial set is the discriminant cone $\mathcal S=\{B^{2}=0\}$; it is a complex cone, closed under scalar multiplication, and contains the scalar line.
- The Radial set is the complement of $\mathcal S$. It is open and dense, and every Radial element has the normal form $Q_te_t+B\vec\zeta$ with $\vec\zeta^{\,2}=e_t$.
- The characteristic polynomial is $p_{\tilde Q}(X)=X^{2}-2Q_tX+N(\tilde Q)$ with discriminant $-4B^{2}$ and eigenvalues $\eta_{\pm}=Q_t\pm iB$. Radiality is exactly the condition $\eta_{+}\neq\eta_{-}$.
- On the material anti-Hermitian slice $Q_t=i r_t$ and $\vec Q=\vec r$ real, $B^{2}=|\vec r|^{2}$. On the informational Hermitian slice $Q_t=s_0$ and $\vec Q=i\vec s$, $B^{2}=-|\vec s|^{2}$.
- On the material sector Radial means a non-zero spatial momentum and Non-Radial means zero spatial momentum; on the state slice Radial means a non-zero Bloch vector and Non-Radial means the maximally mixed point $\vec s=0$.
- Radiality is independent of Regularity: the rest frame has $N\neq0$ and $B^{2}=0$; a null momentum has $N=0$ and can have $B^{2}\neq0$.

## The Discriminant and the Two Regimes

The discrimination is read from the square of the vector part. In the coordinate writing $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb C$,

$$
B^{2}=\vec Q\cdot\vec Q=Q_x^{2}+Q_y^{2}+Q_z^{2},\qquad \vec Q^{2}=-B^{2}e_t .
$$

The scalar part is absent, so adding $be_t$ changes neither $B$ nor the classification; radiality is a condition on the direction and the modulus of the vector part alone. The eigenvalues are the two roots $Q_t\pm iB$ of the characteristic quadratic. When $B\neq0$ the two roots are distinct, the spectral idempotents exist, and an eigenbasis exists; when $B=0$ the roots coalesce and the two-mode picture fails except on the scalar line.

The Radial normal form is $Q_te_t+B\vec\zeta$ with $\vec\zeta^{\,2}=e_t$. The direction $\vec\zeta$ is a point of the complex sphere $\vec\zeta^{\,2}=1$; it is a choice of axis, and the pair $(Q_t,B)$ is the scalar datum. The Non-Radial set is the discriminant cone: the scalar line $\vec Q=0$ together with the non-scalar cone $\vec\zeta^{\,2}=0$ scaled by $B=0$. The cone is the wall on which the eigenbasis loses its two distinct eigenvalues.

## Physical Interpretations

### P.1 — Momentum magnitude on the material sector

On the material slice the four-vector is written $\tilde P_\Phi=iEe_t+\vec p$ with $E$ and $\vec p$ real. Then $B^{2}=|\vec p|^{2}$ and $N=-E^{2}+|\vec p|^{2}$. **Radiality is the statement that the spatial momentum is non-zero; Non-Radiality is the rest frame $\vec p=0$.** In this reading $B$ is the momentum magnitude, not the mass; the mass is read from $N$.

The boundary of the reading: the identification is exact on the real anti-Hermitian slice and is a coordinate statement about one four-momentum. It does not claim that $B$ is a four-vector norm, that it is conserved, or that it is the generator of motion. For complex elements off the material slice $B^{2}$ is complex and the name momentum magnitude is only a limit.

### P.2 — Bloch vector on the informational sector

On the Hermitian state slice the element is the observable $\tilde H_\Psi=s_0e_t+i\vec s$ with $s_0$ and $\vec s$ real. Then $B^{2}=-|\vec s|^{2}$ and $N=s_0^{2}-|\vec s|^{2}$. **Radiality is the statement that the Bloch vector is non-zero; Non-Radiality is the maximally mixed point $\vec s=0$.** The pure states sit at $N=0$ with $\vec s\neq0$: they are radial and non-regular at once.

The boundary: the reading is the Bloch-vector geometry of a two-level state, not a probability rule and not a density matrix construction. It does not identify $B$ with an entropy or a purity; it identifies only the zero set and the direction.

### P.3 — Two modes, not invertibility

Radiality is the condition for the two-mode spectral decomposition. **The two eigenmodes are the two frequencies $Q_t\pm iB$; Radiality is the existence of a frame separating them, Non-Radiality is their coalescence.** This is a spectral condition on one element, not a condition on its norm.

The boundary: the interpretation says nothing about the value of the frequencies beyond their algebraic form, and nothing about whether an evolution preserves the basis. A non-radial element can be perfectly invertible and perfectly massive; a radial element can lie on the zero-divisor cone. The spectral condition and the norm condition are independent.

### P.4 — The rest frame and the light ray

The two diagnostic cases are on the material sector. **The rest frame $\vec p=0$ is regular and non-radial**: the mass is non-zero and the two modes have coalesced. **A light ray $\vec p^{2}=E^{2}$ is non-regular and radial for non-zero $\vec p$**: the mass is zero and the two modes are distinct. The pair shows that neither predicate implies the other.

The boundary: the names rest frame and light ray label the real material slice only. They are not derived from a dispersion law; the algebra supplies the two predicates and the slices supply the real coordinate readings.

## The Limits

- Radiality is not mass. $B^{2}$ is independent of $Q_t$ and therefore independent of the norm; the mass shell is a condition on $N$.
- Radiality is not invertibility. The two conditions share no implication in either direction.
- The complex discriminant cone is larger than the real momentum rest set: over complex coefficients $B^{2}=0$ includes the non-scalar isotropic cone, whose real material slice collapses to $\vec p=0$.
- Nothing in the entry depends on dynamics, on a metric signature or on a choice of time direction. Those enter only when a real slice is named.
