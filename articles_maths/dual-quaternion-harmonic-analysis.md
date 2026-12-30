# __Dual-Quaternion Harmonic Analysis__

## Introduction

The additive group of the dual quaternion algebra is $\mathbb{R}^8$, so harmonic analysis is the Fourier analysis of $\mathbb{R}^8$ with values in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ or in its complexification. This article defines the full Fourier transform, its kernel and its invertibility, and separates the primary and dual variables.

## The Fourier Transform

**Definition.** For $f:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\mathbb{C}$ in $L^1(\mathbb{C}_{\mathrm{dln}}\mathbb{H})$, the **Fourier transform** is
$$
\hat f(\xi)=\int_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}} f(x)e^{-2\pi i\langle x,\xi\rangle}\,dx,
\qquad x,\xi\in \mathbb{C}_{\mathrm{dln}}\mathbb{H},
$$
where the pairing is the dual-number-valued form
$$
\langle x,\xi\rangle=\operatorname{Sc}(\xi^c x)
=B(\xi_0,q_0)+\varepsilon\bigl(B(\xi_0,q_1)+B(\xi_1,q_0)\bigr)
$$
for $x=q_0+\varepsilon q_1$ and $\xi=\xi_0+\varepsilon\xi_1$. Its eight real components form a non-degenerate real bilinear form, so the characters are the characters of the additive group $\mathbb{R}^8$.

**Proposition.** The kernel $\chi_\xi(x)=e^{-2\pi i\langle x,\xi\rangle}$ is a character of the additive group $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; the transform is linear and bounded on $L^1$, and for $f$ in the Schwartz class the inversion formula holds:
$$
f(x)=\int_{\mathbb{C}_{\mathrm{dln}}\mathbb{H}}\hat f(\xi)e^{2\pi i\langle x,\xi\rangle}\,d\xi.
$$

*Proof.* The additive group of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is $\mathbb{R}^8$; the characters of $\mathbb{R}^8$ are the exponentials of a non-degenerate real pairing, and the Fourier inversion theorem for $\mathbb{R}^8$ gives the formula. For $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-valued $f$, apply the transform to the eight real components.

**Proposition.** The transform is an isometry of $L^2$ up to the Plancherel constant, and convolution in the additive group becomes multiplication.

*Proof.* Plancherel and the convolution theorem for $\mathbb{R}^8$.

## The Transform in the Dual Direction

**Definition.** Write $x=q_0+\varepsilon q_1$ and $\xi=p_0+\varepsilon p_1$ with $q_0,q_1,p_0,p_1\in\mathbb{H}$; the pairing separates as
$$
\langle x,\xi\rangle=B(p_0,q_0)+\varepsilon\bigl(B(p_0,q_1)+B(p_1,q_0)\bigr).
$$

**Proposition.** When $f$ depends only on the primary part, the transform reduces to the quaternion Fourier transform in $q_0$ with kernel $e^{-2\pi i B(p_0,q_0)}$; when $f$ depends only on the dual part, the transform is the quaternion Fourier transform in $q_1$ with the dual-number correction.

*Proof.* Substitute $f(q_0,q_1)=g(q_0)$ or $f(q_0,q_1)=h(q_1)$ in the integral; the pairing becomes the corresponding quaternion inner product.

**Proposition.** The full transform on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is invertible on $L^2$; the dual-number dependence is first order in $\varepsilon$, so the dual component of $\hat f$ is the linearisation of the quaternion transform in the dual direction.

*Proof.* Invertibility is that of the Fourier transform on $\mathbb{R}^8$. Expanding the exponential using $\varepsilon^2=0$ shows that the dual part of the transform is linear in the dual component of $f$ and in the dual part of the frequency.

## Summary

The Fourier transform on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the Fourier transform on $\mathbb{R}^8$ with the non-degenerate pairing $\langle x,\xi\rangle=\operatorname{Sc}(\xi^c x)=B(\xi_0,q_0)+\varepsilon(B(\xi_0,q_1)+B(\xi_1,q_0))$. It is unitary on $L^2$, turns convolution into multiplication, reduces to the quaternion transforms on the primary and dual parts, and its dual part is the linearisation in the dual direction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\hat f(\xi)=\int f(x)e^{-2\pi i\langle x,\xi\rangle}dx$ | Fourier transform |
| $\langle x,\xi\rangle=B(\xi_0,q_0)+\varepsilon(B(\xi_0,q_1)+B(\xi_1,q_0))$ | Pairing |
| $\chi_\xi(x)=e^{-2\pi i\langle x,\xi\rangle}$ | Character |

## Further Reading

- Elias M. Stein and Rami Shakarchi, *Fourier Analysis: An Introduction* (Princeton University Press, 2003).
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
