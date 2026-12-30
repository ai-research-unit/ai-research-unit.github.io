# __The Dual-Quaternion Fourier Transform and Its Degenerate Set__

## Introduction

The Fourier transform on the dual quaternion algebra has a kernel of complex scalars with nonzero primary part and reduces to the quaternion Fourier transform on the quotient. The only degenerate frequencies are those in the radical, where the characters lose dependence on the dual coordinate.

## The Kernel and Frequencies

**Definition.** The **Fourier kernel** is
$$
\chi_\xi(x)=e^{-2\pi i\langle x,\xi\rangle},\qquad \xi\in \mathbb{C}_{\mathrm{dln}}\mathbb{H},
\qquad
\langle x,\xi\rangle=\operatorname{Sc}(\xi^c x)
=B(\xi_0,q_0)+\varepsilon\bigl(B(\xi_0,q_1)+B(\xi_1,q_0)\bigr),
$$
and the **frequency set** is the real dual space of the additive group, identified with $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ by this non-degenerate pairing.

**Proposition.** For every $\xi$ and $x$ the primary part of $\chi_\xi(x)$ is the complex scalar $e^{-2\pi i B(\xi_0,q_0)}\neq0$; consequently $\chi_\xi(x)$ is invertible in $\mathbb{C}\otimes \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and is never a zero divisor. The kernel meets the zero-divisor set in no value.

*Proof.* The primary part is the exponential of the primary scalar $B(\xi_0,q_0)$, which is nonzero; an element with invertible primary part is a unit in $\mathbb{C}\otimes \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ because $\mathbb{C}\otimes\mathbb{H}\cong M_2(\mathbb{C})$ and a nonzero scalar matrix is invertible.

## The Degenerate Set

**Definition.** The **degenerate set** of the transform is the set of frequencies $\xi$ for which the character $\chi_\xi$ depends only on the primary part of $x$.

**Theorem.** The degenerate set is the radical $\varepsilon\mathbb{H}\subset \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ in the frequency variable. For $\xi=\varepsilon p_1$,
$$
\chi_\xi(q_0+\varepsilon q_1)
=\exp\bigl(-2\pi i\,\varepsilon B(p_1,q_0)\bigr)
=1-2\pi i\,\varepsilon B(p_1,q_0),
$$
which is independent of $q_1$. Equivalently, the transform at a radical frequency sees only the primary coordinate; it is the primary Fourier transform of the fibre integral over the dual coordinate.

*Proof.* For $\xi=\varepsilon p_1$ the primary part $\xi_0$ vanishes, so the pairing is $\langle x,\xi\rangle=\varepsilon B(p_1,q_0)$. Since $\varepsilon^2=0$ the exponential truncates at first order and the character depends only on $q_0$, not on $q_1$.

**Proposition.** The frequencies in the primary subspace $\{\xi_1=0\}$ give characters whose dual part is supported on the dual coordinate; they are not degenerate but their dual component is first order in $\varepsilon$. The frequencies in the radical are exactly those whose kernel is constant on the fibres of the projection $x\mapsto q_0$.

*Proof.* The pairing with $\xi=\xi_0$ is $B(\xi_0,q_0)+\varepsilon B(\xi_0,q_1)$; the dual part depends on $q_1$. For $\xi=\varepsilon\xi_1$ the dual part depends on $q_0$ only, as above.

## Reduction to the Quaternion Transform

**Proposition.** The transform of a function $f$ that is constant along the dual coordinate reduces to the quaternion Fourier transform of its primary part:
$$
\hat f(p_0)=\int_{\mathbb{H}}f_0(q_0)e^{-2\pi i B(p_0,q_0)}\,dq_0.
$$
The transform on the quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ is the quaternion Fourier transform; the radical frequencies contribute only the fibre-integrated primary transform.

*Proof.* The quotient identifies the primary coordinates; the pairing on the quotient is $B(p_0,q_0)$; integrating over $q_1$ gives the displayed formula.

## Summary

The kernel $\chi_\xi(x)$ is always a unit with primary part $e^{-2\pi iB(\xi_0,q_0)}$, so it never meets the zero divisors. The degenerate set is the radical $\varepsilon\mathbb{H}$ in frequency space: for $\xi=\varepsilon p_1$, the character is $1-2\pi i\varepsilon B(p_1,q_0)$ and is independent of the dual coordinate. On the quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}$ the transform is the quaternion Fourier transform.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\chi_\xi(x)=e^{-2\pi i\langle x,\xi\rangle}$ | Fourier kernel |
| $\varepsilon\mathbb{H}$ | Degenerate frequencies |
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ | Quotient transform |

## Further Reading

- Elias M. Stein and Rami Shakarchi, *Fourier Analysis: An Introduction* (Princeton University Press, 2003).
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
