# __The Derivative, Regularity and the d'Alembertian in the Material Sector__

## Introduction

The biquaternionic Cauchy–Riemann operator $\tilde\nabla_\Phi$ on the material slice carries the real coordinate $r'_t$ in its imaginary scalar coefficient and the spatial coordinates $\vec r$ in its vector coefficient. Its norm square is the scalar second-order operator $\Box_\Phi$, whose principal coefficient forms on the four reality types have the inertias met in the corpus. This article fixes the material coordinates, restricts $\tilde\nabla_\Phi$ and $\Box_\Phi$ to them, states the regularity equations, and gives the characteristic set and the d'Alembertian on the material sector together with the informational comparison.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| biquaternion analysis on the four slices | [Biquaternion Analysis](biquaternion-analysis.html) |
| regular functions | [Biquaternion Regular Functions](biquaternion-regular-functions.html) |
| the first-order root of the d'Alembertian | [The First-Order Root of the Biquaternion d'Alembertian](the-first-order-root-of-the-biquaternion-d-alembertian.html) |
| the symbol of a differential operator | [The Fourier Transform and the Symbol of a Differential Operator](the-fourier-transform-and-the-symbol-of-a-differential-operator.html) |
| the operator and calculus conventions | [Operator and Calculus Conventions](operator-and-calculus-conventions.html) |

## Material Coordinates

Write the material parameters as $r'_t\in\mathbb{R}$ and $\vec r\in\mathbb{R}^3$, and the material element as
$$
R=i r'_t e_t+\vec r .
$$
The scalar coefficient is purely imaginary and the three vector coefficients are real. The complementary choice, real scalar coefficient and purely imaginary vector coefficients, is the informational slice $Q=t e_t+i\vec s$ with $t,\vec s$ real; the four choices of reality type are compared in the inertia table below.

## The Gradient and the d'Alembertian

The Cauchy–Riemann operator and its natural conjugate on the material slice are
$$
\tilde\nabla_\Phi=-i\,e_t\frac{\partial}{\partial r'_t}+\sum_{k\in\{x,y,z\}}\vec e_k\frac{\partial}{\partial r_k},\qquad
(\tilde\nabla_\Phi)^{\natural}=-i\,e_t\frac{\partial}{\partial r'_t}-\sum_{k\in\{x,y,z\}}\vec e_k\frac{\partial}{\partial r_k}.
$$
The partial derivatives commute, and the two norm squares agree:
$$
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi-\frac{\partial^2}{\partial r'_t{}^2},
\qquad
\Delta_\Phi=\sum_{k\in\{x,y,z\}}\frac{\partial^2}{\partial r_k^2}.
$$
Thus
$$
\Box_\Phi=-\frac{\partial^2}{\partial r'_t{}^2}+\frac{\partial^2}{\partial r_x^2}+\frac{\partial^2}{\partial r_y^2}+\frac{\partial^2}{\partial r_z^2}=-\frac{\partial^2}{\partial r'_t{}^2}+\Delta_\Phi,
$$
the massless wave operator in the $(1,3)$ convention with the time coordinate $r'_t$ and the spatial Laplacian $\Delta_\Phi$.

The plain bilinear square $\tilde\nabla_\Phi^2$ is a different operator and is not the d'Alembertian: the spatial cross terms cancel, but the scalar and vector terms do not, so it carries a cross term,
$$
\tilde\nabla_\Phi^2=-\frac{\partial^2}{\partial r'_t{}^2}-\Delta_\Phi-2i\sum_{k\in\{x,y,z\}}\vec e_k\frac{\partial^2}{\partial r'_t\partial r_k}.
$$

## Regularity

A biquaternion-valued function $\Xi=fe_t+\vec F$ on a domain of the material slice is regular, or monogenic, when $\tilde\nabla_\Phi\Xi=0$. Writing out the left multiplication gives
$$
-i\frac{\partial f}{\partial r'_t}-\operatorname{div}\vec F=0,\qquad
-i\frac{\partial\vec F}{\partial r'_t}+\operatorname{grad}f+\operatorname{rot}\vec F=0,
$$
that is,
$$
-i\frac{\partial f}{\partial r'_t}=\operatorname{div}\vec F,\qquad
-i\frac{\partial\vec F}{\partial r'_t}=-\operatorname{grad}f-\operatorname{rot}\vec F .
$$
The coefficient $\Xi$ is not required to lie in a fixed subspace of values beyond being a field on the slice; the equations are the Cauchy–Riemann system of the slice. Applying $(\tilde\nabla_\Phi)^{\natural}$ gives $\Box_\Phi\Xi=0$, so every regular function is harmonic for $\Box_\Phi$.

## The Symbol and the Characteristic Set

On a plane wave $\exp\bigl(i(q_0r'_t-\vec q\cdot\vec r)\bigr)$ the substitutions $\partial/\partial r'_t\mapsto iq_0$ and $\partial/\partial r_k\mapsto-iq_k$ give the symbol of the gradient as left multiplication by
$$
\tilde K=q_0e_t-i\vec q,\qquad \tilde K^{\natural}=q_0e_t+i\vec q .
$$
Its quaternionic norm is
$$
N(\tilde K)=\tilde K^{\natural}\tilde K=\bigl(q_0^2-|\vec q|^2\bigr)e_t,\qquad
N(\tilde K^{\natural})=N(\tilde K),\qquad
\tilde K^{\natural}\tilde K=\tilde K\tilde K^{\natural}.
$$
The symbol of $\Box_\Phi$ is $N(\tilde K)=q_0^2-|\vec q|^2$, the symbol of $-\partial^2/\partial r'_t{}^2+\Delta_\Phi$; the symbol of the plain gradient square is $\tilde K^2=(q_0^2+|\vec q|^2)e_t-2iq_0\vec q$, not scalar in the vector part and equal to the symbol of $\tilde\nabla_\Phi^2$. The characteristic set of $\Box_\Phi$ on the material slice is the quadric
$$
\operatorname{Char}(\Box_\Phi)=\{(q_0,\vec q):q_0^2-|\vec q|^2=0\},
$$
the null cone of the quaternionic norm in the frequency variables, of inertia $(1,3)$ as a quadratic form in $(q_0,\vec q)$. At a non-zero point of the cone the symbol $\tilde K$ is a zero divisor, so the plane-wave map $\Xi\mapsto\tilde K\Xi$ is not invertible there; off the cone $\tilde K$ is invertible with inverse $\tilde K^{\natural}/N(\tilde K)$ and the map is invertible. This is the same cone as the material null cone of article 2, now in the dual variables; the characteristic set of the d'Alembertian is not a separate object.

## The Inertia on the Four Reality Types

The coefficient forms of the second-order expression on the four reality types are:

| type | coordinate reality | coefficient form | inertia | characteristic quadric |
|---|---|---|---|---|
| material | $r'_t\in\mathbb{R}$, $\vec r\in\mathbb{R}^3$ in $R=i r'_t e_t+\vec r$ | $-\xi_t^2+\xi_x^2+\xi_y^2+\xi_z^2$ | $(3,1)$ | $q_0^2-\lvert\vec q\rvert^2=0$ |
| informational | $t\in\mathbb{R}$, $\vec s\in\mathbb{R}^3$ in $Q=t e_t+i\vec s$ | $\xi_t^2-\xi_x^2-\xi_y^2-\xi_z^2$ | $(1,3)$ | $q_0^2-\lvert\vec q\rvert^2=0$ |
| complex | $x_\mu\in\mathbb{R}$ | $\sum_{\mu\in\{t,x,y,z\}}\xi_\mu^2$ | $(4,0)$ | $\sum_{\mu\in\{t,x,y,z\}}q_\mu^2=0$ |
| split | $x'_\mu\in\mathbb{R}$, coordinates $i x'_\mu$ | $-\sum_{\mu\in\{t,x,y,z\}}\xi_\mu^2$ | $(0,4)$ | $\sum_{\mu\in\{t,x,y,z\}}q_\mu^2=0$ |

The characteristic quadric is the same in the material and informational rows because it is the norm of the symbol; the two rows differ by the signs of the coefficient form, hence by the inertia. On the complex and split types the inertia is definite and the characteristic set has only the origin.

## Limits

The analysis is the biquaternion analysis of the corpus; no physical field equation is assumed, and the name "d'Alembertian" is the name of the operator $\Box_\Phi$, not a postulate of a wave equation. The plane waves are used as symbols only. The Fourier transform of the material fields is treated in article 8; the first-order root of $\Box_\Phi-m^2$ is treated in [The First-Order Root of the Biquaternion d'Alembertian](the-first-order-root-of-the-biquaternion-d-alembertian.html), where the algebra is shown to admit the factorisation and not a single square.

## Summary

On the material slice $R=i r'_t e_t+\vec r$, the Cauchy–Riemann operator is $\tilde\nabla_\Phi=-i e_t\partial/\partial r'_t+\sum_{k\in\{x,y,z\}}\vec e_k\partial/\partial r_k$, the d'Alembertian is $\Box_\Phi=-\partial^2/\partial r'_t{}^2+\Delta_\Phi$, and the plain square is $\tilde\nabla_\Phi^2=-\partial^2/\partial r'_t{}^2-\Delta_\Phi-2i\sum_{k\in\{x,y,z\}}\vec e_k\partial^2/(\partial r'_t\partial r_k)$. Regularity $\tilde\nabla_\Phi\Xi=0$ gives the Cauchy–Riemann system $-i\partial f/\partial r'_t=\operatorname{div}\vec F$ and $-i\partial\vec F/\partial r'_t=-\operatorname{grad}f-\operatorname{rot}\vec F$. The symbol is $\tilde K=q_0e_t-i\vec q$ with norm $q_0^2-|\vec q|^2$; the characteristic set is the null cone, where $\tilde K$ is a zero divisor.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $R=i r'_t e_t+\vec r$ | material element at parameters $r'_t$, $\vec r$ |
| $\tilde\nabla_\Phi$ | $-i e_t\partial/\partial r'_t+\sum_{k\in\{x,y,z\}}\vec e_k\partial/\partial r_k$ |
| $\Box_\Phi$ | $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=-\partial^2/\partial r'_t{}^2+\Delta_\Phi$ |
| $\tilde K$ | symbol $q_0e_t-i\vec q$ |
| $\operatorname{Char}(\Box_\Phi)$ | $\{q_0^2-\lvert\vec q\rvert^2=0\}$ |

## Further Reading

- [Biquaternion Analysis](biquaternion-analysis.html). The gradient, the d'Alembertian and the slices.
- [Biquaternion Regular Functions](biquaternion-regular-functions.html). Regularity and the Cauchy–Riemann system.
- [The First-Order Root of the Biquaternion d'Alembertian](the-first-order-root-of-the-biquaternion-d-alembertian.html). Factorization versus single square.
- [The Fourier Transform and the Symbol of a Differential Operator](the-fourier-transform-and-the-symbol-of-a-differential-operator.html). The symbol calculus.
