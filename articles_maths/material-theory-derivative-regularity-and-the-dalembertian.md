# __The Derivative, Regularity and the d'Alembertian in the Material Sector__

## Introduction

The biquaternionic Cauchy–Riemann operator $\tilde\nabla_\Phi$ on the material slice carries the real coordinate $r'_t$ in its imaginary scalar coefficient and the spatial coordinates $\vec r$ in its vector coefficient. Its norm square is the scalar second-order operator $\Box_\Phi$, whose principal symbols on the four real slices have the inertias met in the corpus. This article fixes the material coordinates, restricts $\tilde\nabla_\Phi$ and $\Box_\Phi$ to them, states the regularity equations, and gives the characteristic set and the d'Alembertian on the material sector together with the informational comparison.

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

Write the material coordinate as $R_t=i r'_t$, $R_k=r_k$ ($k=x,y,z$), and the material element as
$$
R=i r'_t e_t+\vec r,\qquad r'_t\in\mathbb{R},\ \vec r\in\mathbb{R}^3 .
$$
Equivalently $R_t=i r'_t$ and $R_k=r_k$ in the general notation $\tilde Q=Q_te_t+\sum_k Q_k\vec e_k$. The coordinate $Q_t$ is purely imaginary on the slice; the three $Q_k$ are real. The differential operators satisfy
$$
\frac{\partial}{\partial R_t}=-i\frac{\partial}{\partial r'_t},\qquad
\frac{\partial}{\partial R_k}=\frac{\partial}{\partial r_k},\qquad
\frac{\partial^2}{\partial R_t^2}=-\frac{\partial^2}{\partial r'_t{}^2}.
$$
The complementary choice, $R_t$ real and $R_k$ imaginary, is the informational slice; the four choices of reality type are compared in the inertia table below.

## The Gradient and the d'Alembertian

The Cauchy–Riemann operator and its natural conjugate on the four-dimensional real slice are
$$
\tilde\nabla_\Phi=\sum_\mu e_\mu\frac{\partial}{\partial R_\mu}=e_t\frac{\partial}{\partial R_t}+\sum_k\vec e_k\frac{\partial}{\partial R_k},\qquad
(\tilde\nabla_\Phi)^{\natural}=e_t\frac{\partial}{\partial R_t}-\sum_k\vec e_k\frac{\partial}{\partial R_k},
$$
with $\varepsilon=(1,-1,-1,-1)$ as in the general conventions. The partial derivatives commute, and the two norm squares agree:
$$
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\sum_\mu\frac{\partial^2}{\partial R_\mu^2}=\frac{\partial^2}{\partial R_t^2}+\Delta_\Phi,
$$
where $\Delta_\Phi=\sum_k\partial^2/\partial R_k^2$. On the material slice this is
$$
\Box_\Phi=-\frac{\partial^2}{\partial r'_t{}^2}+\frac{\partial^2}{\partial r_x^2}+\frac{\partial^2}{\partial r_y^2}+\frac{\partial^2}{\partial r_z^2}=-\frac{\partial^2}{\partial r'_t{}^2}+\Delta,
$$
the massless wave operator in the $(1,3)$ convention with the time coordinate $r'_t$ and the spatial Laplacian $\Delta$. The plain bilinear norm $\tilde\nabla_\Phi^2=\partial^2/\partial R_t^2-\Delta_\Phi$ is a different operator and is not the d'Alembertian; on the material slice it reads $-\partial^2/\partial r'_t{}^2-\Delta$.

## Regularity

A biquaternion-valued function $\Xi=fe_t+\vec F$ on a domain of the material slice is regular, or monogenic, when $\tilde\nabla_\Phi\Xi=0$. Writing out the left multiplication gives the four first-order equations
$$
\frac{\partial f}{\partial R_t}-\operatorname{div}\vec F=0,\qquad
\frac{\partial\vec F}{\partial R_t}+\operatorname{grad}f+\operatorname{rot}\vec F=0 .
$$
On the material slice, with $R_t=i r'_t$ and $\partial/\partial R_t=-i\partial/\partial r'_t$,
$$
-i\frac{\partial f}{\partial r'_t}=\operatorname{div}\vec F,\qquad
-i\frac{\partial\vec F}{\partial r'_t}=-\operatorname{grad}f-\operatorname{rot}\vec F .
$$
The coefficient $\Xi$ is not required to lie in a fixed subspace of values beyond being a field on the slice; the equations are the Cauchy–Riemann system of the slice. Applying $(\tilde\nabla_\Phi)^{\natural}$ gives $\Box_\Phi\Xi=0$, so every regular function is harmonic for $\Box_\Phi$.

## The Symbol and the Characteristic Set

On a plane wave $\exp\bigl(i(q_0r'_t-\vec q\cdot\vec r)\bigr)$ the substitutions $\partial/\partial R_t\mapsto q_0$ and $\partial/\partial R_k\mapsto-iq_k$ give the symbol of the gradient as left multiplication by
$$
\tilde K=q_0e_t-i\vec q,\qquad \tilde K^{\natural}=q_0e_t+i\vec q .
$$
Its quaternionic norm is
$$
N(\tilde K)=\tilde K^{\natural}\tilde K=\bigl(q_0^2-|\vec q|^2\bigr)e_t,\qquad
N(\tilde K^{\natural})=N(\tilde K),\qquad
\tilde K^{\natural}\tilde K=\tilde K\tilde K^{\natural}.
$$
The symbol of $\Box_\Phi$ is $N(\tilde K)=q_0^2-|\vec q|^2$, the symbol of $-\partial_{r'_t}^2+\Delta$; the symbol of the plain gradient square is $\tilde K^2=(q_0^2+|\vec q|^2)e_t-2iq_0\vec q$, not scalar in the vector part and equal to the operator $\tilde\nabla_\Phi^2$ on waves. The characteristic set of $\Box_\Phi$ on the material slice is the quadric
$$
\operatorname{Char}(\Box_\Phi)=\{(q_0,\vec q):q_0^2-|\vec q|^2=0\},
$$
the null cone of the quaternionic norm in the frequency variables, of inertia $(1,3)$ as a quadratic form in $(q_0,\vec q)$. At a non-zero point of the cone the symbol $\tilde K$ is a zero divisor, so the plane-wave map $\Xi\mapsto\tilde K\Xi$ is not invertible there; off the cone $\tilde K$ is invertible with inverse $\tilde K^{\natural}/N(\tilde K)$ and the map is invertible. This is the same cone as the material null cone of article 2, now in the dual variables; the characteristic set of the d'Alembertian is not a separate object.

## The Inertia on the Four Slices

The d'Alembertian and the characteristic quadric on the four real slices are:

| slice | coordinates | $\Box_\Phi$ | inertia of $\Box_\Phi$ | characteristic quadric |
|---|---|---|---|---|
| material | $R_t=ir'_t$, $R_k=r_k$ | $-\partial_{r'_t}^2+\Delta$ | $(3,1)$ | $q_0^2-\lvert\vec q\rvert^2=0$ |
| informational | $R_t=t$, $R_k=ir_k$ | $\partial_t^2-\Delta$ | $(1,3)$ | $q_0^2-\lvert\vec q\rvert^2=0$ |
| complex (all $R_\mu$ real) | $R_\mu=x_\mu$ | $\sum_\mu\partial_{x_\mu}^2$ | $(4,0)$ | $\sum_\mu q_\mu^2=0$ |
| split (all $R_\mu$ imaginary) | $R_\mu=i x'_\mu$ | $-\sum_\mu\partial_{{x'}_\mu}^2$ | $(0,4)$ | $\sum_\mu q_\mu^2=0$ |

The characteristic quadric is the same in the material and informational rows because it is the norm of the symbol; the two rows differ by which two real coordinates are chosen as time and space, i.e. by the inertia of the operator. On the complex and split slices the inertia is definite and the characteristic set has only the origin.

## Limits

The analysis is the biquaternion analysis of the corpus; no physical field equation is assumed, and the name "d'Alembertian" is the name of the operator $\Box_\Phi$, not a postulate of a wave equation. The plane waves are used as symbols only. The Fourier transform of the material fields is treated in article 8; the first-order root of $\Box_\Phi-m^2$ is treated in [The First-Order Root of the Biquaternion d'Alembertian](the-first-order-root-of-the-biquaternion-d-alembertian.html), where the algebra is shown to admit the factorisation and not a single square.

## Summary

On the material slice $R_t=ir'_t$, $R_k=r_k$, the Cauchy–Riemann operator is $\tilde\nabla_\Phi=e_t\partial_{R_t}+\sum\vec e_k\partial_{R_k}$, the d'Alembertian is $\Box_\Phi=-\partial_{r'_t}^2+\Delta$, and the plain square is $\tilde\nabla_\Phi^2=-\partial_{r'_t}^2-\Delta$. Regularity $\tilde\nabla_\Phi\Xi=0$ gives the Cauchy–Riemann system $-i\partial_{r'_t}f=\operatorname{div}\vec F$ and $-i\partial_{r'_t}\vec F=-\operatorname{grad}f-\operatorname{rot}\vec F$. The symbol is $\tilde K=q_0-i\vec q$ with norm $q_0^2-|\vec q|^2$; the characteristic set is the null cone, where $\tilde K$ is a zero divisor.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $R_t=ir'_t$, $R_k=r_k$ | material coordinates |
| $\tilde\nabla_\Phi$ | $e_t\partial_{R_t}+\sum_k\vec e_k\partial_{R_k}$ |
| $\Box_\Phi$ | $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=-\partial_{r'_t}^2+\Delta$ |
| $\tilde K$ | symbol $q_0e_t-i\vec q$ |
| $\operatorname{Char}(\Box_\Phi)$ | $\{q_0^2-\lvert\vec q\rvert^2=0\}$ |

## Further Reading

- [Biquaternion Analysis](biquaternion-analysis.html). The gradient, the d'Alembertian and the slices.
- [Biquaternion Regular Functions](biquaternion-regular-functions.html). Regularity and the Cauchy–Riemann system.
- [The First-Order Root of the Biquaternion d'Alembertian](the-first-order-root-of-the-biquaternion-d-alembertian.html). Factorization versus single square.
- [The Fourier Transform and the Symbol of a Differential Operator](the-fourier-transform-and-the-symbol-of-a-differential-operator.html). The symbol calculus.
