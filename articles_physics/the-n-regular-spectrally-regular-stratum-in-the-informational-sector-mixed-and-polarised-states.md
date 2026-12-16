# __The N-Regular, Spectrally Regular Stratum in the Informational Sector: Mixed and Polarised States__

----> <a href="../articles_physics_simplified/the-n-regular-spectrally-regular-stratum-in-the-informational-sector-mixed-and-polarised-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The open stratum on the informational slice is the cell $\Sigma_{11}$:

$$
\Sigma_{11}\cap\mathbb{B}_{\Psi}
=\left\{h_te_t+i\vec h\ :\ \vec h\neq0,\ h_t^{2}\neq\lvert\vec h\rvert^{2}\right\}.
$$

It is the complement of the scalar line $\vec h=0$ and the Hermitian cone $h_t^{2}=\lvert\vec h\rvert^{2}$ inside the four-dimensional slice. Its spectrum is

$$
\eta_{\pm}=h_t\pm\lvert\vec h\rvert,
$$

a pair of distinct non-zero real numbers. The element is Hermitian and therefore normal. The algebraic name is **apotent**: no non-zero multiple is an idempotent, a unipotent or a nilpotent.

**On the state slice** the cell is the interior of the Bloch ball. With $\tilde Q=\tfrac12(e_t+i\vec s)$ and $0<\lvert\vec s\rvert<1$,

$$
\eta_{\pm}=\tfrac12\left(1\pm\lvert\vec s\rvert\right)>0,\qquad
N=\tfrac14\left(1-\lvert\vec s\rvert^{2}\right)>0,\qquad
B^{2}=-\tfrac14\lvert\vec s\rvert^{2}<0.
$$

The state is mixed because $\lvert\vec s\rvert<1$, and polarised because $\lvert\vec s\rvert>0$: the Bloch vector is non-zero and shorter than one. The open cell is the set of states that are neither pure nor maximally mixed.

**The full slice also has a branch that is not a state.** On $\mathbb{B}_{\Psi}$ the sign of $N$ is the sign of $h_t^{2}-\lvert\vec h\rvert^{2}$. The branch $N>0$ contains the positive states and the negative elements with both eigenvalues negative; the branch $N<0$ has $h_t^{2}<\lvert\vec h\rvert^{2}$ and eigenvalues of opposite signs, so its elements are not positive and not states. The state slice is the positive part of the $N>0$ branch with $h_t=\tfrac12$.

**The word *interior* belongs to the state slice.** The full cell has real dimension four; the state slice is its three-dimensional section at $h_t=\tfrac12$, and the interior of the ball is the three-dimensional set of mixed polarised states. The cell itself is not a ball, the state slice is.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the apotent stratum: shape, spectrum, eigenbasis and products | [The N-Regular, spectrally regular stratum: Apotent Elements](../articles_maths/the-n-regular-spectrally-regular-stratum-apotent-elements.html) |
| the definition of the two predicates and the four strata | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the restriction to the informational slice and the state slice | [The Two Indefinite Slices, Dimensions, Mass and Purity](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-two-indefinite-slices.html) |
| the eigenbasis and the characteristic polynomial | [The Biquaternion Eigenvalue Decomposition](../articles_maths/the-biquaternion-eigenvalue-decomposition.html) |
| the state reading and the Bloch ball | [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) |

## The Set and the Spectrum

The conditions $\vec h\neq0$ and $h_t^{2}\neq\lvert\vec h\rvert^{2}$ exclude the scalar line and the cone. Both forbidden sets are closed with empty interior, so the cell is open and dense in the slice.

The characteristic polynomial is $\zeta^{2}-2h_t\zeta+N$, with discriminant $4\lvert\vec h\rvert^{2}$. The roots are $h_t\pm\lvert\vec h\rvert$. They are real, distinct and non-zero exactly on the two open conditions:

- $\vec h\neq0$ makes the discriminant non-zero, so the eigenvalues are distinct.
- $h_t^{2}\neq\lvert\vec h\rvert^{2}$ makes their product $N$ non-zero, so neither eigenvalue is zero.

So the cell is the unique cell on which a Hermitian element has two distinct non-zero eigenvalues. The spectral writing has two non-zero coefficients and both eigenprojections are non-trivial; this is the exact two-mode case of the Hermitian slice.

## The State Slice: Mixed and Polarised

Write a state as $\tilde Q=\tfrac12(e_t+i\vec s)$ with $\lvert\vec s\rvert\le1$. Then

$$
N=\tfrac14\left(1-\lvert\vec s\rvert^{2}\right),\qquad
B^{2}=-\tfrac14\lvert\vec s\rvert^{2}.
$$

The state lies in $\Sigma_{11}$ exactly when $0<\lvert\vec s\rvert<1$. The two inequalities are the two words:

- $\lvert\vec s\rvert<1$ means the state is mixed: it is not a projector, its spectrum is not $\{1,0\}$, and its Bloch vector is inside the ball.
- $\lvert\vec s\rvert>0$ means the state is polarised: its Bloch vector is non-zero, the direction $\vec s/\lvert\vec s\rvert$ is defined, and the two eigenvalues are separated.

The state with $\lvert\vec s\rvert=0$ is the centre $\Sigma_{10}$; the states with $\lvert\vec s\rvert=1$ are the pure boundary $\Sigma_{01}$. The open cell is what remains: mixed and polarised.

**The spectrum as weights.** On the state slice the two eigenvalues are $\tfrac12(1\pm\lvert\vec s\rvert)$. They are the two weights of the state; they are positive, sum to one, and are distinct exactly when $\lvert\vec s\rvert>0$. The trace is $1$ and the norm is the product of the weights, $N=\tfrac14(1-\lvert\vec s\rvert^{2})$.

**The linear entropy.** The linear entropy is

$$
S_{\mathrm{lin}}=2N=\tfrac12\left(1-\lvert\vec s\rvert^{2}\right)=1-\tfrac12\left(1+\lvert\vec s\rvert^{2}\right).
$$

It vanishes on the boundary (pure) and equals $\tfrac12$ at the centre (maximally mixed); on the open cell it lies strictly between $0$ and $\tfrac12$. It is a function of the radius alone, not of the direction.

## The Direction and the Radius

The vector $\vec s$ has two data:

- the **radius** $\lvert\vec s\rvert\in(0,1)$, which fixes the spectrum and the linear entropy;
- the **direction** $\vec s/\lvert\vec s\rvert\in S^{2}$, which fixes the polarisation axis.

The spectrum fixes the radius and nothing else. Two states with the same radius and different directions have the same eigenvalues and the same entropy; they differ by a rotation of the Bloch ball. This is the informational form of the statement that an element of the apotent cell carries a spectrum and a frame, and the two are not interchangeable.

The direction is defined on the open cell because $\lvert\vec s\rvert>0$. At the centre the direction is undefined (every direction is equivalent); on the boundary the radius is fixed and the direction is a point of the sphere.

## The Interpretations

### I.16.f — The Interior Is Mixed and Polarised

The open cell of the state slice is $0<\lvert\vec s\rvert<1$: not pure because the radius is below one, not maximally mixed because the radius is above zero. The two words name the two strict inequalities.

### I.16.g — The Spectrum Is Two Distinct Non-Zero Weights

On the state slice the eigenvalues $\tfrac12(1\pm\lvert\vec s\rvert)$ are the two weights of the state; they are positive, distinct and non-zero. The trace is one; the norm is their product. The open cell is the only cell of the Hermitian slice on which this holds.

### I.16.h — The Radius Fixes the Spectrum, the Direction Is the Frame

The radius $\lvert\vec s\rvert$ fixes the eigenvalues and the linear entropy. The unit vector $\vec s/\lvert\vec s\rvert$ fixes the polarisation axis. States of the same radius and different directions are related by rotations and have the same spectrum.

### I.16.i — The Linear Entropy Is a Function of the Radius

$S_{\mathrm{lin}}=2N=\tfrac12(1-\lvert\vec s\rvert^{2})$, vanishing on the pure boundary and maximal at the centre. It is insensitive to the direction. On the open cell it takes every value in $(0,\tfrac12)$.

### I.16.j — The Cell Is Open and Dense

The excluded sets are the centre and the boundary sphere; both have empty interior in the three-dimensional ball. The mixed polarised states are therefore open and dense in the state slice. A generic state is mixed and polarised.

### I.16.k — Not Every Element of the Cell Is a State

The full informational cell has real dimension four and contains elements with $h_t$ arbitrary. The branch $N<0$ has eigenvalues of opposite signs and is not positive; the branch $N>0$ with $h_t<0$ has two negative eigenvalues. The state slice selects the positive unit-trace section and costs one dimension.

## The Limits

The cell is a region of Hermitian elements; the words *mixed* and *polarised* require the state slice and are not properties of the full algebra. The cell supplies no dynamics and no measurement. The linear entropy is a function of the spectrum, not a complete measure of mixedness for a general state space; here it is a convenient reading of the radius.

## Summary

- $\Sigma_{11}\cap\mathbb{B}_{\Psi}=\{h_te_t+i\vec h:\vec h\neq0,\ h_t^{2}\neq\lvert\vec h\rvert^{2}\}$, open and dense, real dimension $4$.
- Its spectrum is $\{h_t+\lvert\vec h\rvert,h_t-\lvert\vec h\rvert\}$, real, distinct and non-zero.
- On the state slice it is the interior of the Bloch ball $0<\lvert\vec s\rvert<1$: mixed ($\lvert\vec s\rvert<1$) and polarised ($\lvert\vec s\rvert>0$).
- The weights are $\tfrac12(1\pm\lvert\vec s\rvert)$; the linear entropy is $S_{\mathrm{lin}}=2N=\tfrac12(1-\lvert\vec s\rvert^{2})$.
- The radius fixes the spectrum, the direction fixes the polarisation axis.
- The full cell also has a non-positive branch with opposite-sign eigenvalues; it is not part of the state slice.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{11}$ | the open stratum $N\neq0$, $B^{2}\neq0$ |
| $N=h_t^{2}-\lvert\vec h\rvert^{2}$ | the norm |
| $B^{2}=-\lvert\vec h\rvert^{2}$ | the vector square |
| $\tilde Q=\tfrac12(e_t+i\vec s)$ | a state, $\lvert\vec s\rvert\le1$ |
| $\lvert\vec s\rvert$ | the radius, the degree of polarisation |
| $\vec s/\lvert\vec s\rvert$ | the polarisation direction |
| $S_{\mathrm{lin}}$ | the linear entropy, $2N$ on the state slice |

## Further Reading

[Introduction to the Spectral Strata and the N Norm in the Informational Sector](introduction-to-the-spectral-strata-and-the-n-norm-in-the-informational-sector.html) introduces the four cells and the state slice. The other three cells are read in [the centre](the-n-regular-spectrally-degenerate-stratum-in-the-informational-sector-the-maximally-mixed-state.html), [the boundary](the-n-degenerate-spectrally-regular-stratum-in-the-informational-sector-pure-states.html) and [the apex](the-n-degenerate-spectrally-degenerate-stratum-in-the-informational-sector-the-zero-element.html). [The Lorentz Group on the Bloch Ball](the-lorentz-group-on-the-bloch-ball.html) acts on the ball.
