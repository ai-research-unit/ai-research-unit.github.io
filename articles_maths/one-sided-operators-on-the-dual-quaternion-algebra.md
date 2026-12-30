# __One-Sided Operators on the Dual-Quaternion Algebra__

## Introduction

The left and right multiplications by $p$ are the one-sided operators of the algebra. This article computes their kernels, images, spectra and the relation with the dual-number extension of the quaternion operators.

## Kernels and Images

**Proposition.** Let $p=p_0+\varepsilon p_1$.
- If $p_0\neq0$, then $L_p$ and $R_p$ are invertible on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$.
- If $p_0=0$ and $p_1\neq0$, then $\ker L_p=\varepsilon\mathbb{H}$, $\operatorname{im}L_p=\varepsilon\mathbb{H}$, and similarly for $R_p$; the rank is four.
- If $p=0$, then $L_p=R_p=0$.

*Proof.* $L_p(q_0+\varepsilon q_1)=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$. If $p_0\neq0$, the map is triangular with invertible diagonal $L_{p_0}$ on both parts. If $p_0=0$, it is $\varepsilon p_1q_0$: the kernel is $q_0=0$, that is $\varepsilon\mathbb{H}$, and the image is $\varepsilon p_1\mathbb{H}=\varepsilon\mathbb{H}$ for $p_1\neq0$.

**Corollary.** The cokernel of $L_p$ or $R_p$ is zero when $p_0\neq0$ and has dimension four when $p_0=0$, $p_1\neq0$.

*Proof.* Rank-nullity over $\mathbb{R}^8$.

## Spectra

**Definition.** The spectrum of $L_p$ is the set of real numbers $\lambda$ for which $L_p-\lambda I$ is not invertible; the spectrum of $R_p$ is defined similarly.

**Proposition.** The real spectrum of $L_p$ is nonempty only when $p_0$ is a real scalar $a$; in that case
$$
\sigma(L_p)=\{a\},
$$
and the spectrum is empty when $p_0$ is not a real scalar.

*Proof.* $L_p-\lambda I=L_{p-\lambda}$, which is invertible iff $(p-\lambda)_0=p_0-\lambda\neq0$. For real $\lambda$ and non-scalar $p_0$, $p_0-\lambda$ is never zero, so the operator is invertible; for $p_0=a$, the value $\lambda=a$ makes the primary part zero and the operator non-invertible.

**Proposition.** The complex spectrum of $L_p$ as a complex-linear operator on $\mathbb{C}\otimes \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the set of complex roots of the quaternion characteristic polynomial of $p_0$, each with algebraic multiplicity two.

*Proof.* The complex representation of $L_p$ is the block matrix $\begin{pmatrix}L_{p_0}&0\\L_{p_1}&L_{p_0}\end{pmatrix}$; its characteristic polynomial is the square of that of $L_{p_0}$.

## The Quaternion Extension

**Proposition.** The operator $L_p$ is the dual-number extension of $L_{p_0}$:
$$
L_{p_0+\varepsilon p_1}=L_{p_0}+\varepsilon L_{p_1},
\qquad
L_{p_0+\varepsilon p_1}(q_0+\varepsilon q_1)=L_{p_0}q_0+\varepsilon(L_{p_0}q_1+L_{p_1}q_0).
$$
The same formula holds with $R_{p_k}$ in place of $L_{p_k}$.

*Proof.* Expand the product and collect the primary and dual parts.

## Summary

$L_p$ and $R_p$ are invertible iff $p_0\neq0$; if $p_0=0$ and $p_1\neq0$, both have kernel and image $\varepsilon\mathbb{H}$ of dimension four. The real spectrum is $\{a\}$ when $p_0=a$ and empty otherwise; the complex spectrum is the quaternion characteristic spectrum of $p_0$ with multiplicity two. The operators are the dual-number extension $L_{p_0}+\varepsilon L_{p_1}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $L_p$, $R_p$ | Left and right multiplication |
| $\varepsilon\mathbb{H}$ | Kernel and image in the singular case |
| $\sigma(L_p)$ | Spectrum |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
