# __Representations, Weights and the Adjoint Action of the Material Lie Algebra__

## Introduction

Under the commutator the material slice $\mathbb{B}_\Phi=\{iq'_{1t}e_t+\vec q_1\}$ is a four-real-dimensional Lie algebra:
$$
[\tilde Q_1,\tilde Q_2]=[iq'_{1t}e_t+\vec q_1,\ iq'_{2t}e_t+\vec q_2]=2\,\vec q_1\times\vec q_2 .
$$
This article records the decomposition $\mathbb{B}_\Phi\cong\mathfrak{u}(2)\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)$, the adjoint action on the slice, the weights of a Cartan generator, and the place of the spin-one carrier $\mathfrak{k}=\mathbb{R}^3$ among the three carriers.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the orthogonal Lie algebra and its spin representations | [Spin Representations of the Orthogonal Lie Algebra with Inner Conjugation](spin-representations-of-the-orthogonal-lie-algebra-with-inner-conjugation.html) |
| Clifford modules with inner conjugation | [Spin Representations and Clifford Modules with Inner Conjugation](spin-representations-and-clifford-modules-with-inner-conjugation.html) |
| the carriers and their closures | [From the Spin to the Carriers and the Closures](from-the-spin-to-the-carriers-and-the-closures.html) |
| the element and its commutator | [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html) |
| the spin-one carrier | [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html) |

## The Decomposition

The centre of $\mathbb{B}_\Phi$ under the commutator is the imaginary scalar line $\mathfrak{z}=\mathbb{R}(ie_t)$, since $[ie_t,\tilde Q_2]=0$ for every $\tilde Q_2$. The derived algebra is the vector carrier
$$
[\mathbb{B}_\Phi,\mathbb{B}_\Phi]=\mathfrak{k}=\mathbb{R}^3,
$$
because cross products of vector parts span $\mathbb{R}^3$. Hence
$$
\mathbb{B}_\Phi=\mathfrak{z}\oplus\mathfrak{k}\cong\mathfrak{u}(1)\oplus\mathfrak{su}(2)\cong\mathfrak{u}(2).
$$
The isomorphism $\mathfrak{k}\to\mathfrak{su}(2)$ is $\vec q_1\mapsto 2\vec q_1\times(\cdot)$ in the vector representation; the factor $2$ is the commutator normalisation. The Killing form of $\mathfrak{u}(2)$ is degenerate on $\mathfrak{z}$ and negative definite on $\mathfrak{k}$.

## The Adjoint Action

For $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ and $\tilde Q_2=iq'_{2t}e_t+\vec q_2$,
$$
\operatorname{ad}_{\tilde Q}(\tilde Q_2)=[\tilde Q_1,\tilde Q_2]=2\,\vec q_1\times\vec q_2 .
$$
The scalar parts are invisible: $\operatorname{ad}_{\tilde Q}$ depends only on $\vec q_1$, vanishes for $\tilde Q_1\in\mathfrak{z}$, and preserves both $\mathfrak{z}$ and $\mathfrak{k}$. On $\mathfrak{k}$ it is the rotation operator $\vec q_2\mapsto2\vec q_1\times\vec q_2$, which is skew for the Euclidean form $\vec q_2\cdot\vec q_2$: $\vec q_1\times\vec q_2$ is orthogonal to $\vec q_2$. Under the adjoint group $U(2)$ the orbit of a non-zero element $\vec q_1\in\mathfrak{k}$ is the two-sphere of radius $|\vec q_1|$ centred at $0$; an element with $\vec q_1=0$ has a point orbit.

## Weights

Complexify the vector carrier, $\mathfrak{k}_{\mathbb C}=\mathbb{C}^3$, and choose a Cartan direction, say the line of $\vec e_z$ in $\mathfrak{k}$. The operator $\operatorname{ad}_{\vec e_z}$ acts on the basis $\vec e_x,\vec e_y,\vec e_z$ by
$$
\vec e_z\times\vec e_x=\vec e_y,\qquad
\vec e_z\times\vec e_y=-\vec e_x,\qquad
\vec e_z\times\vec e_z=0.
$$
On the complex combinations $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ it is diagonal:
$$
\operatorname{ad}_{\vec e_z}(\vec e_x+i\vec e_y)=-2i(\vec e_x+i\vec e_y),\qquad
\operatorname{ad}_{\vec e_z}(\vec e_x-i\vec e_y)=2i(\vec e_x-i\vec e_y),\qquad
\operatorname{ad}_{\vec e_z}(\vec e_z)=0.
$$
The weights are $-2i$, $+2i$ and $0$; up to the factor $2$ and the central $i$ of the commutator normalisation they are the weights $-1$, $+1$, $0$ of the spin-one representation. The central line $\mathfrak{z}$ carries the zero weight only. The adjoint representation of $\mathbb{B}_\Phi$ is therefore the sum of the trivial representation on $\mathfrak{z}$ and the spin-one representation on $\mathfrak{k}$.

## The Three Carriers

The carrier roster of the algebra has dimensions $1$, $2$, $3$ for spins $0$, $\frac12$, $1$:

| carrier | dimension | spin | action |
| --- | ---: | ---: | --- |
| the line $\mathbb{R}e_t$ | $1$ | $0$ | trivial |
| the plane $\Sigma(\vec u)$ | $2$ | $\frac12$ | left multiplication about its axis |
| the vector part $\mathfrak{k}$ | $3$ | $1$ | conjugation and commutator |

The material slice takes the spin-one carrier $\mathfrak{k}$ and adjoins the central line $\mathfrak{z}=i\mathbb{R}e_t$; the resulting four-dimensional Lie algebra is $\mathfrak{u}(2)$. The adjoint action on $\mathbb{B}_\Phi$ uses only the spin-one block $\mathfrak{k}$; the spin-$\frac12$ carrier belongs to the spinor plane and is not a subrepresentation of the adjoint action of $\mathbb{B}_\Phi$ on itself. The identity $2s+1=\dim_{\mathbb{R}}(\text{carrier})$ holds on the carrier column and not on the closures.

## Limits

The representations are real Lie-algebra representations of the four-dimensional real Lie algebra $\mathbb{B}_\Phi$. No quantum mechanics, no particle multiplets, no spin-statistics and no unitary or positive structure is assumed; the weights are the eigenvalues of a real-linear operator after complexification and carry no probabilistic reading.

## Summary

$\mathbb{B}_\Phi$ is $\mathfrak{u}(1)\oplus\mathfrak{su}(2)$ with centre $i\mathbb{R}e_t$ and derived algebra $\mathfrak{k}=\mathbb{R}^3$. The adjoint action vanishes on the centre and acts on $\mathfrak{k}$ by $2\vec q_1\times\cdot$, whose complexified weights are $-2i$, $+2i$, $0$, the spin-one weights $-1$, $+1$, $0$ up to normalisation. The adjoint representation is the trivial line plus the spin-one carrier; the spin-$\frac12$ carrier is not part of it.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathfrak{u}(2)$ | the material Lie algebra under the commutator |
| $\mathfrak{z}=i\mathbb{R}e_t$ | the centre |
| $\mathfrak{k}=\mathbb{R}^3$ | the derived algebra and spin-one carrier |
| $\operatorname{ad}_{\tilde Q}(\tilde Q_2)=[\tilde Q_1,\tilde Q_2]$ | the adjoint action |
| weights $-2i,+2i,0$ | eigenvalues of $\operatorname{ad}_{\vec e_z}$ on $\mathfrak{k}_{\mathbb C}$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Element, the Conjugations and the Lie Algebra in the Material Sector](material-theory-element-conjugations-and-the-lie-algebra.html). The commutator and the derived algebra.
- [The Carriers, the Zero-Divisor Cone and the Annihilators in the Material Sector](material-theory-carriers-and-the-zero-divisor-cone.html). The carrier roster and the spin-one carrier.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the slice.
