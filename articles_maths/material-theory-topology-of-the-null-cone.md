# __The Topology of the Null Cone in the Material Sector__

## Introduction

The material null cone is
$$
\mathcal{N}_\Phi=\{\tilde Q=iq'_te_t+\vec q\in\mathbb{B}_\Phi\setminus\{0\}:\ N(\tilde Q)=0\}
=\{\tilde Q:\ q'_t{}^2=|\vec q|^2,\ \tilde Q\neq0\},
$$
whose closure $\mathcal{N}_\Phi\cup\{0\}$ is a double cone in $\mathbb{R}^4$ with apex $0$. This article records its decomposition, its link, its homotopy type and the components of its complement.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the topology of the zero-divisor cone | [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html) |
| the topology of the quaternion null cone | [The Topology of the P-Null Cone of the Quaternion Algebra](the-topology-of-the-p-null-cone-of-the-quaternion-algebra.html) |
| the strata of the material slice | [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html) |

## The Cone Minus the Apex

Write $\tilde Q=iq'_te_t+\vec q$. On $\mathcal{N}_\Phi$ one has $q'_t{}^2=|\vec q|^2$. The map
$$
S^2\times\mathbb{R}_{>0}\times\{\pm1\}\longrightarrow\mathcal{N}_\Phi,
\qquad
(\vec n,\lambda,\epsilon)\longmapsto\lambda\bigl(i\epsilon e_t+\vec n\bigr)
$$
is a homeomorphism. The inverse sends $\tilde Q$ with $\vec q\neq0$ to $(\vec q/|\vec q|,\ |q'_t|,\ \operatorname{sgn}q'_t)$. The two signs of $\epsilon$ give the future sheet $q'_t>0$ and the past sheet $q'_t<0$; they meet only at the apex.

## The Link

The link of the cone is its intersection with the Euclidean unit sphere $S^3$:
$$
L=\mathcal{N}_\Phi\cap S^3
=\bigl\{\tfrac1{\sqrt2}(ie_t+\vec n):\vec n\in S^2\bigr\}
\;\sqcup\;
\bigl\{-\tfrac1{\sqrt2}(ie_t+\vec n):\vec n\in S^2\bigr\}.
$$
The link is two disjoint two-spheres exchanged by the antipodal map of $S^3$. The closed cone $\mathcal{N}_\Phi\cup\{0\}$ is the cone on its link, so the punctured cone $\mathcal{N}_\Phi$ is homeomorphic to $\mathbb{R}_{>0}\times L$; the apex is the unique point where the two components of the link collapse together.

## Homotopy and Homology

The closed cone $\mathcal{N}_\Phi\cup\{0\}$ is contractible by the radial homotopy $\tilde Q\mapsto(1-s)\tilde Q$. The punctured cone $\mathcal{N}_\Phi$ has the homotopy type of $S^2\sqcup S^2$; its reduced homology is $\mathbb{Z}^2$ in degree $2$ and zero elsewhere, and $\pi_0$ is a two-point set, $\pi_1=0$ and $\pi_2=\mathbb{Z}^2$. The apex is the only singular point: the gradient of $N$ is $(-2q'_t,2\vec q)$, which vanishes at $0$ only on the cone.

## The Complement

The complement of the closed cone, $\mathbb{B}_\Phi\setminus(\mathcal{N}_\Phi\cup\{0\})$, is the set $N\neq0$. Since $N=-q'_t{}^2+|\vec q|^2$, it has three connected components: the spacelike region $N>0$ (connected), and the two timelike regions $N<0$ with $q'_t>0$ and $q'_t<0$. The slice punctured at the apex, $\mathbb{B}_\Phi\setminus\{0\}$, is connected, since the two null sheets can be passed around through the spacelike region.

## Limits

The topology is that of the real slice as a subset of $\mathbb{R}^4$ with the Euclidean metric. No Lorentzian metric, no physical time and no causal interpretation is used; the words future, past and spacelike are names of the signs of $q'_t$ and $N$.

## Summary

The material null cone $\mathcal{N}_\Phi$ is the punctured part of a double cone in $\mathbb{R}^4$. It is $S^2\times\mathbb{R}_{>0}\times\{\pm1\}$, its link is two disjoint two-spheres, and it has the homotopy type of $S^2\sqcup S^2$. The apex is the unique singular point, and the complement of the closed cone has three components.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal{N}_\Phi$ | the punctured material null cone $\{\tilde Q\in\mathbb{B}_\Phi\setminus\{0\}:N(\tilde Q)=0\}$ |
| $L$ | the link $\mathcal{N}_\Phi\cap S^3$ |
| $S^2$ | the direction sphere of $\vec q$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html). The ambient cone and its link $S^2\times S^3$.
- [The Topology of the P-Null Cone of the Quaternion Algebra](the-topology-of-the-p-null-cone-of-the-quaternion-algebra.html). The quaternion analogue.
- [The Non-Regular Radial Stratum in the Material Sector](material-theory-non-regular-radial-stratum.html). The cone as an algebraic stratum.
