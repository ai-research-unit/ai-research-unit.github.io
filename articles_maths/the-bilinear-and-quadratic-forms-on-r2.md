# __The Bilinear and Quadratic Forms on $\mathbb{R}^{2}$__

## Introduction

A bilinear form on $\mathbb{R}^{2}$ is a $2\times2$ matrix; the symmetric forms are classified by inertia $(2,0)$, $(1,1)$ or $(0,2)$, and the alternating forms are the multiples of the determinant. This article treats the classification at $n=2$, the quadratic forms, the isotropic lines of the indefinite form and the matrices of the forms. The space is *The n-Dimensional Real Vector Space* at $n=2$; the general theory is *Bilinear Forms* and *Quadratic Forms and Polarisation*; the alternating form is *The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$*.

## Bilinear Forms

**Definition.** A **bilinear form** on $\mathbb{R}^{2}$ is a map $b:\mathbb{R}^{2}\times\mathbb{R}^{2}\to\mathbb{R}$ linear in each argument; in the standard basis it is the $2\times2$ matrix $B=(b(e_{i},e_{j}))$ and $b(x,y)=x^{T}By$. The bilinear forms form the space $\operatorname{Bil}(\mathbb{R}^{2})\cong M_{2}(\mathbb{R})$ of dimension $4$, and the change of basis is the congruence $B\mapsto P^{T}BP$.

**The symmetric and the alternating parts.** Every form splits as $b=b^{+}+b^{-}$ with $b^{+}$ symmetric and $b^{-}$ alternating; the dimensions are $3+1=4$:
$$
\operatorname{Bil}(\mathbb{R}^{2})=\operatorname{Sym}^{2}(\mathbb{R}^{2})^{*}\oplus\Lambda^{2}(\mathbb{R}^{2})^{*}.
$$
The alternating form is a multiple of $\det$.

**The symmetric forms: classification by inertia.** The nondegenerate symmetric forms on $\mathbb{R}^{2}$ are three up to congruence, classified by inertia:
$$
\begin{array}{c|c|c}
\text{inertia} & \text{normal form} & \text{quadratic form}\\
\hline
(2,0) & x_{1}^{2}+x_{2}^{2} & \text{positive definite}\\
(1,1) & x_{1}^{2}-x_{2}^{2} & \text{indefinite, hyperbolic}\\
(0,2) & -x_{1}^{2}-x_{2}^{2} & \text{negative definite}
\end{array}
$$
with the degenerate cases of rank $1$ (inertia $(1,0)$ or $(0,1)$) and rank $0$.

**The discriminant.** $\det B$ is the discriminant: $\det B>0$ gives the definite cases (the sign of the trace splitting $(2,0)$ from $(0,2)$), $\det B<0$ the hyperbolic case $(1,1)$.

**The alternating forms.** The alternating forms are $c\det$, $c\in\mathbb{R}$, one-dimensional; every nonzero alternating form is nondegenerate (matrix $\begin{pmatrix}0&c\\-c&0\end{pmatrix}$, determinant $c^{2}$) and its isometry group is $\mathrm{SL}_{2}(\mathbb{R})$, the maps preserving the area. There is no nonzero alternating form in odd dimension.

## Quadratic Forms

**Definition.** A **quadratic form** on $\mathbb{R}^{2}$ is $q(x)=b(x,x)$ for a symmetric bilinear form $b$; by polarisation $b(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$. The set $\{q=0\}$ is the **isotropic cone**; when $q$ is indefinite it is the union of two lines.

**The classification by inertia.**
- $(2,0)$: $q>0$ on $\mathbb{R}^{2}\setminus\{0\}$, no isotropic lines;
- $(1,1)$: $q=0$ on the two lines $x_{1}=\pm x_{2}$ in the normal form, the **null directions**;
- $(0,2)$: $q<0$ on $\mathbb{R}^{2}\setminus\{0\}$.

**The hyperbolic form.** The form $q=x_{1}x_{2}$ of inertia $(1,1)$ is the simplest hyperbolic form; its isotropic lines are the coordinate axes, and a hyperbolic quadratic form is determined by its two isotropic lines up to a scalar.

**The polar form and the gradient.** The gradient of $q$ with respect to a metric is the application of the symmetric matrix $B$; the quadratic form is the potential of the linear map $B$. The metric cases are *The Euclidean Plane* and *The Lorentzian Plane*.

## The Orbits of the Forms

**The congruence orbits.** The orbits of $\mathrm{GL}_{2}(\mathbb{R})$ on the symmetric forms are given by the inertia; on the alternating forms the orbits are $\{0\}$ and the two half-lines $c>0$ and $c<0$. The form $c\det$ and $-c\det$ are congruent only by a map of negative determinant.

**Summary.** On $\mathbb{R}^{2}$ the bilinear forms are $2\times2$ matrices (dimension $4$), split into the symmetric forms (dimension $3$) and the alternating forms (dimension $1$, the multiples of $\det$); the symmetric forms are classified by inertia $(2,0)$, $(1,1)$, $(0,2)$ with the rank-one and zero degenerate cases; the indefinite case $(1,1)$ has two isotropic lines; the quadratic forms are the diagonal values and are classified the same way.
