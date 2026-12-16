# __The N-Degenerate, Spectrally Regular Stratum in the Informational Sector: Pure States__

----> <a href="../articles_physics_simplified/the-n-degenerate-spectrally-regular-stratum-in-the-informational-sector-pure-states_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The cell $\Sigma_{01}$ on the informational slice is defined by $N=0$ and $B^{2}\neq0$. Since $N=h_t^{2}-\lvert\vec h\rvert^{2}$ and $B^{2}=-\lvert\vec h\rvert^{2}$, the two conditions are

$$
h_t^{2}=\lvert\vec h\rvert^{2},\qquad \vec h\neq0.
$$

With $h_t\neq0$ and $\vec n=\vec h/h_t$ a real unit vector,

$$
\tilde Q=h_t\left(e_t+i\vec n\right),
\qquad \lvert\vec n\rvert=1.
$$

So the cell is the Hermitian cone with its apex removed:

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}
=\left\{h_t(e_t+i\vec n)\ :\ h_t\in\mathbb{R}^{\times},\ \lvert\vec n\rvert=1\right\}.
$$

It has real dimension three: one parameter for the scale and two for the direction. Its spectrum is $\{2h_t,0\}$.

**The idempotent.** Write $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$. It is Hermitian and satisfies $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$, and the element is

$$
\tilde Q=2h_t\,\tilde\Pi_{\mathrm{id}}.
$$

The cell is the scaled-idempotent sector on the informational slice: every element is a real multiple of a Hermitian projector. The projector is the one with weight $h_t=\tfrac12$; a general $h_t$ is a scaled projector, not a state.

**On the state slice** unit trace fixes $h_t=\tfrac12$, so $\tilde Q=\tilde\Pi_{\mathrm{id}}$ with $\lvert\vec s\rvert=1$. The cell becomes the boundary sphere of the Bloch ball: the pure states. Its weights are $\{1,0\}$, its norm is zero, its linear entropy vanishes, and it is the set of states of rank one.

**What is absent.** The cell contains no zero element; the apex is $\Sigma_{00}$. It contains no interior point of the ball; the mixed polarised states are $\Sigma_{11}$. The pure states are the boundary, not the open cell.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the scaled-idempotent sector: the cone, the idempotent and the scaling | [The N-Degenerate, spectrally regular stratum: Scaled Idempotent Elements](../articles_maths/the-n-degenerate-spectrally-regular-stratum-scaled-idempotent-elements.html) |
| the definition of the two predicates and the four strata | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the restriction to the informational slice and the state slice | [The Two Indefinite Slices, Dimensions, Mass and Purity](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-two-indefinite-slices.html) |
| the idempotents and the Hermitian projectors | [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone](../articles_maths/idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html) |
| the state reading and the Bloch ball | [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) |

## The Cone and Its Coordinates

The equation $N=0$ is $h_t^{2}=\lvert\vec h\rvert^{2}$; the inequality $B^{2}\neq0$ removes the apex $\vec h=0$ together with $h_t=0$. The remaining data are the scale $h_t\neq0$ and the direction $\vec n\in S^{2}$. The cell has two connected components, $h_t>0$ and $h_t<0$, exchanged by overall sign.

**The state slice** is the component with $h_t=\tfrac12$: the two-sphere of unit vectors $\vec s=\vec n$. The scale is fixed by trace, so the boundary of the ball is the section of the three-dimensional cell at $h_t=\tfrac12$.

## The Spectrum and the Projector

With $h_t^{2}=\lvert\vec h\rvert^{2}$ the characteristic polynomial is $\zeta(\zeta-2h_t)$, with roots

$$
\eta_{\pm}=\{2h_t,0\}.
$$

One eigenvalue vanishes, so the element has rank one. The spectral projection onto the non-zero eigenvalue is

$$
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2h_t}
=\tfrac12(e_t+i\vec n),
$$

which is Hermitian and idempotent. The element is $2h_t\tilde\Pi_{\mathrm{id}}$. The weight of the pure state is $h_t=\tfrac12$; a general scale $h_t$ gives a scaled projector with weights $\{2h_t,0\}$ and trace $2h_t$, and it is a state only when $2h_t=1$.

**Pure states are Hermitian idempotents.** The equivalence is exact on the state slice: a state is pure exactly when its Bloch radius is one, exactly when its norm vanishes, exactly when it is an idempotent of trace one.

## The Interpretations

### I.16.p — Pure States Are the Hermitian Idempotents

On the state slice the cell $\Sigma_{01}$ is the set of rank-one projectors $\tfrac12(e_t+i\vec n)$. They are the Hermitian idempotents of trace one, and the pure states of the two-level reading.

### I.16.q — The Boundary Sphere Is the Pure States

The Bloch ball has boundary $\lvert\vec s\rvert=1$. A state on the boundary has $\vec s$ of unit length, so its two weights are $1$ and $0$. The centre is maximally mixed; the boundary is pure.

### I.16.r — The Weight Is Fixed by Trace

The cell of the full slice is the three-dimensional cone of scaled projectors with arbitrary $h_t$. Unit trace selects $h_t=\tfrac12$ and gives the two-sphere of pure states. Off the state slice the same idempotent appears with a different scale and is not a state.

### I.16.s — The Pure States Have Zero Linear Entropy

On the boundary $N=0$ and $S_{\mathrm{lin}}=2N=0$; the state is rank one. The open interior has positive entropy and the pure boundary is its zero level set.

### I.16.t — Pure States Are Not in the Open Stratum

The cell $\Sigma_{01}$ is not $\Sigma_{11}$: the boundary has $N=0$ and the interior has $N\neq0$. The word *pure* belongs to the boundary and *mixed* to the interior; a state is never both.

## The Limits

The cell is a region of Hermitian elements; a pure state is its unit-trace section. The word *pure* is a reading on the state slice and does not describe arbitrary elements of the full cone. The cell supplies no dynamics and no measurement; a pure state is not an evolution.

## Summary

- $\Sigma_{01}\cap\mathbb{B}_{\Psi}=\{h_t(e_t+i\vec n):h_t\in\mathbb{R}^{\times},\lvert\vec n\rvert=1\}$, the Hermitian cone minus its apex, real dimension $3$.
- Its spectrum is $\{2h_t,0\}$; the element is $2h_t\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$ a Hermitian idempotent.
- On the state slice $h_t=\tfrac12$: the boundary sphere of the Bloch ball, the pure states, weights $\{1,0\}$, zero linear entropy.
- The full cell is a three-dimensional cone of scaled projectors; only the unit-trace section consists of states.
- Pure states belong to $\Sigma_{01}$, not to the open stratum $\Sigma_{11}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{01}$ | the cell $N=0$, $B^{2}\neq0$ |
| $\vec n$ | a real unit vector, the polarisation axis |
| $h_t$ | the scale, fixed to $\tfrac12$ on the state slice |
| $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec n)$ | the Hermitian idempotent, a pure state |
| $\eta_{\pm}=\{2h_t,0\}$ | the two eigenvalues |
| $S_{\mathrm{lin}}$ | the linear entropy, zero on the boundary |

## Further Reading

[Introduction to the Spectral Strata and the N Norm in the Informational Sector](introduction-to-the-spectral-strata-and-the-n-norm-in-the-informational-sector.html) introduces the cell. [The N-Regular, spectrally regular stratum in the Informational Sector: Mixed and Polarised States](the-n-regular-spectrally-regular-stratum-in-the-informational-sector-mixed-and-polarised-states.html) reads the open interior; [the centre](the-n-regular-spectrally-degenerate-stratum-in-the-informational-sector-the-maximally-mixed-state.html) reads the centre. [The N-Degenerate, spectrally regular stratum in the Material Sector: Massless in Motion](the-n-degenerate-spectrally-regular-stratum-in-the-material-sector-massless-in-motion.html) reads the same Hermitian idempotent as the shape attached to a null momentum.
