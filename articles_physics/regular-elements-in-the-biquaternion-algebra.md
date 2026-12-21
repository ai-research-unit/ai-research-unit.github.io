# __Regular Elements in the Biquaternion Algebra__

----> <a href="../articles_physics_simplified/regular-elements-in-the-biquaternion-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This entry reads the mathematics of *Regular Elements in the Biquaternion Algebra*: the scalar $N$ and the annihilators, the Regular elements and the Non-Regular elements with the zero divisors. Regularity is the invertibility condition. It is not the spectral condition called Radiality. The scalar $N(\tilde Q)=Q_t^{2}+B^{2}$ is the quaternionic norm; its non-vanishing is equivalent to invertibility, to the vanishing of both annihilators, and to the bijectivity of both one-sided multiplications.

The physical reading is one phrase: **the mass squared**. On the material sector $N=-E^{2}+|\vec p|^{2}$, so $N\neq0$ is a massive four-momentum and $N=0$ is the massless boundary. On the informational sector $N$ is the determinant of the state, and its vanishing is the pure-state boundary. The entry keeps those readings apart and states what neither claims.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the scalar $N=Q_t^{2}+B^{2}$, the conjugate identity, multiplicativity, the zero cone, the right, left and two-sided annihilators, their dimensions and their relations, the six subspaces | [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](../articles_maths/the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html) |
| the Regular criterion $N\neq0$, the Regularity–Invertibility theorem, the inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N$, the group of invertibles, products and sums, the six subspaces | [Regular Elements in the Biquaternion Algebra](../articles_maths/regular-elements-in-the-biquaternion-algebra.html) |
| the Non-Regular criterion $N=0$, the zero divisors, the pure and non-pure families, the cone, the six subspaces and the matrix readings | [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](../articles_maths/non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |

## The Results in Brief

- $N(\tilde Q)=Q_t^{2}+B^{2}=\langle\tilde Q\rangle_{\natural}$, and $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N(\tilde Q)e_t$.
- $N$ is multiplicative: $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$.
- $\tilde Q$ is Regular exactly when $N(\tilde Q)\neq0$; it is Non-Regular when $N(\tilde Q)=0$.
- The Regular elements are exactly the invertible elements, with inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$, and they form the open dense group $\mathbb B^{\times}$.
- For a non-zero element, Non-Regularity is equivalent to being a zero divisor, to having a non-zero right or left annihilator, and to being non-invertible. The origin is Non-Regular and is not a zero divisor.
- The Non-Regular set is $\{N=0\}=\{0\}\uplus\mathcal Z$: the origin plus the zero-divisor cone. The cone has real codimension two and contains the pure family $Q_t=0$ and the non-pure family of complex multiples of non-trivial idempotents.
- For a non-zero zero divisor both one-sided annihilators have complex dimension two and the two-sided annihilator has complex dimension one.
- On the material sector $N=-E^{2}+|\vec p|^{2}$; on the state slice $N=s_0^{2}-|\vec s|^{2}$.

## The Norm and the Annihilators

The identity $\tilde Q\tilde Q^{\natural}=N(\tilde Q)e_t$ is the whole mechanism. If $N\neq0$, division by $N$ gives the two-sided inverse $\tilde Q^{\natural}/N$. If $N=0$ and $\tilde Q\neq0$, then $\tilde Q\tilde Q^{\natural}=0$ with $\tilde Q^{\natural}\neq0$, so $\tilde Q$ has a right annihilator and is not invertible. The five formulations — $N\neq0$, invertible, no annihilator, bijective left translation, bijective right translation — are one condition.

The annihilator planes and the zero-divisor cone are the same wall read twice. On the cone the element has rank one in the matrix model, one left ideal and one right ideal collapse to a complex plane, and the two planes are distinct. The origin is the only point at which the two-sided annihilator is the whole algebra and the only Non-Regular point excluded from the definition of a zero divisor.

## Physical Interpretations

### R.1 — Mass squared on the material sector

On the material anti-Hermitian slice $\tilde P_\Phi=iEe_t+\vec p$ with $E$ and $\vec p$ real, **$N=-E^{2}+|\vec p|^{2}$ is minus the mass squared**: timelike momenta have $N<0$ with $m^{2}=-N>0$, null momenta have $N=0$, and spacelike momenta have $N>0$. Thus Regularity is the massive side and the massless boundary is the zero-divisor cone.

The boundary: this is the kinematic mass-shell reading of one four-momentum. It does not claim that $N$ is positive, does not claim that all non-regular elements are physical light rays (over the complex algebra the cone also contains the non-scalar isotropic cone), and does not supply a propagation law.

### R.2 — Reversibility and the domain of the polar chart

The group of invertibles is the set of algebraic operations that can be undone. **Regularity is reversibility: the element has an inverse, both its left and right translations are bijections, and it has no zero divisor.** The Non-Regular set is the wall on which the inverse and the four-factor polar decomposition fail.

The boundary: reversibility here is an algebraic property of one element under the plain product, not a statement about a physical process, a thermodynamic arrow, or a quantum channel. A regular element is not thereby an observable and a non-regular element is not thereby an irreversible process.

### R.3 — Pure states on the informational sector

On the Hermitian state slice $\tilde H_\Psi=s_0e_t+i\vec s$ with $2s_0=1$, **$N=\tfrac14-|\vec s|^{2}$**. The vanishing set $|\vec s|=\tfrac12$ is the boundary of the Bloch ball, the pure states; the interior has $N>0$ and the maximally mixed point has $N=\tfrac14$. On this reading the zero-divisor cone cuts the state space at its boundary, not at a massless momentum.

The boundary: $N$ is the determinant of the Hermitian matrix, not a probability and not an entropy. The pure-state boundary is a zero set of the determinant, and the identification does not assert that every zero divisor is a pure state; on the complex cone there are many non-Hermitian zero divisors as well.

### R.4 — The vacuum origin

The origin is Non-Regular and has $N=0$, but it is not a zero divisor: both annihilators are the whole algebra. **It is the unique element that is killed by every product and kills every product, the algebraic vacuum.** The zero-divisor cone is the complement of the origin inside the Non-Regular set.

The boundary: the vacuum reading is the algebraic zero element, not a physical state of a field theory. No energy, no mode and no dispersion relation is assigned to it by this entry.

## The Limits

- Regularity is not Radiality. The rest frame has $N\neq0$ and $B^{2}=0$; a non-zero null momentum has $N=0$ and can have $B^{2}\neq0$.
- The zero-divisor cone is not only the real light cone. Over the complex biquaternion algebra it has real codimension two; its real material slice is the light cone, while its informational slice is the boundary of the state space.
- The origin is Non-Regular but not a zero divisor; the equivalence with zero divisors is stated for non-zero elements.
- Nothing in the entry is dynamics, a metric convention or a quantization rule. Those belong to the physical readings, not to the algebraic predicate.
