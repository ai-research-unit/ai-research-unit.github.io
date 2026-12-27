# __Differential Calculus on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the derivative of a map is a linear map represented by a $4\times4$ Jacobian matrix; the local theorems (inverse, implicit function, Taylor) use the Jacobian and the Hessian, and the integral theorems are the Stokes theorem for forms and the $4$-dimensional divergence theorem. This article treats the derivative and the Jacobian, the local theorems, the differential forms and the change of variables. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *Differential Calculus on Normed Spaces*.

## The Derivative and the Jacobian

**The Fréchet derivative.** $F:\mathbb{R}^{4}\to\mathbb{R}^{4}$ is differentiable at $a$ if $F(a+h)=F(a)+DF(a)h+o(\lVert h\rVert)$ with $DF(a)$ linear; in the standard basis $DF(a)$ is the **Jacobian**
$$
J_{F}(a)=\bigl(\partial_{j}F_{i}(a)\bigr)_{1\le i,j\le4},
$$
a $4\times4$ matrix whose columns are $\partial_{1}F,\dots,\partial_{4}F$.

**Partial and directional derivatives.** $\partial_{i}F=\lim_{t\to0}\frac{F(a+te_{i})-F(a)}{t}$; the directional derivative is $DF(a)v$; $F$ is $C^{1}$ iff the partials exist and are continuous.

**The chain rule.** $D(G\circ F)(a)=DG(F(a))\,DF(a)$ (product of $4\times4$ matrices).

**The gradient.** For $f:\mathbb{R}^{4}\to\mathbb{R}$, $\nabla f=(\partial_{1}f,\dots,\partial_{4}f)$ and $Df(a)v=\nabla f(a)\cdot v$; the gradient is orthogonal to the level hypersurface.

## The Local Theorems

**The inverse function theorem.** If $F$ is $C^{1}$ near $a$ and $\det J_{F}(a)\neq0$, then $F$ is a local diffeomorphism with $D(F^{-1})(F(a))=J_{F}(a)^{-1}$.

**The implicit function theorem.** If $F:\mathbb{R}^{4}\to\mathbb{R}$ is $C^{1}$ near $a$, $F(a)=0$ and $\nabla F(a)\neq0$ (say $\partial_{4}F(a)\neq0$), then the hypersurface $\{F=0\}$ is locally the graph $x_{4}=g(x_{1},x_{2},x_{3})$ with $g$ of class $C^{1}$ and $\partial_{j}g=-\partial_{j}F/\partial_{4}F$. A regular level set of a map $\mathbb{R}^{4}\to\mathbb{R}^{2}$ is a smooth surface, of $\mathbb{R}^{4}\to\mathbb{R}^{3}$ a curve.

**Taylor and critical points.** For $f\in C^{2}$,
$$
f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12 h^{\mathsf T}H(a)\,h+o(\lVert h\rVert^{2}),
$$
$H$ the symmetric $4\times4$ **Hessian**. At a critical point the inertia of $H$ classifies the critical point: $4$ positive (minimum), $0$ positive (maximum), other signatures of $H$ are saddles, a zero eigenvalue is degenerate. The Morse lemma: near a nondegenerate critical point, $f$ is a quadratic form of the same inertia in suitable coordinates.

## Differential Forms, Operators and Change of Variables

**The operators.** $\operatorname{grad}f$, $\operatorname{div}F=\sum_{i=1}^{4}\partial_{i}F_{i}$, $\Delta f=\sum_{i=1}^{4}\partial_{i}^{2}f$. There is no single curl as a vector in $\mathbb{R}^{4}$; the exterior derivative on $1$-forms gives the $2$-form $d(\sum F_{i}dx_{i})$, whose self-dual and anti-self-dual parts replace the curl (the star on $2$-forms is the split $3+3$ at $(4,0)$ and $(2,2)$, complex at $(3,1)$) (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

**The Stokes theorem.** For an oriented $k$-dimensional surface $\Sigma$ with boundary $\partial\Sigma$ and a $(k-1)$-form $\omega$,
$$
\int_{\Sigma}d\omega=\int_{\partial\Sigma}\omega;
$$
in particular the **divergence theorem** in $\mathbb{R}^{4}$: $\int_{\Omega}\operatorname{div}F\,dV=\int_{\partial\Omega}F\cdot n\,dS$ for a region $\Omega\subset\mathbb{R}^{4}$ with boundary, and the $4$-form version $\int_{\Omega}d\omega=\int_{\partial\Omega}\omega$ for a $3$-form.

**The change of variables.** For a diffeomorphism $F:U\to V$ of open sets,
$$
\int_{V}g(y)\,dy=\int_{U}g(F(x))\,\lvert\det J_{F}(x)\rvert\,dx.
$$
In hyperspherical coordinates $x=(r\cos\theta,\ r\sin\theta\cos\theta_{\mathrm{azm}},\ r\sin\theta\sin\theta_{\mathrm{azm}}\cos\theta_{\mathrm{azm},2},\ r\sin\theta\sin\theta_{\mathrm{azm}}\sin\theta_{\mathrm{azm},2})$ the Jacobian is $r^{3}\sin^{2}\theta\sin\theta_{\mathrm{azm}}$, so $dx=r^{3}\sin^{2}\theta\sin\theta_{\mathrm{azm}}\,dr\,d\theta\,d\theta_{\mathrm{azm}}\,d\theta_{\mathrm{azm},2}$; the volume of the unit ball is $\pi^{2}/2$ and the area of $S^{3}$ is $2\pi^{2}$.

**Summary.** On $\mathbb{R}^{4}$ the derivative is a $4\times4$ Jacobian matrix with the chain rule as matrix product; an invertible Jacobian gives a local diffeomorphism and a nonzero gradient solves a scalar equation implicitly; the Hessian classifies nondegenerate critical points by inertia; the vector analysis uses grad, div and the Laplacian with the $4$-dimensional Stokes theorem, the curl being replaced by the exterior derivative on $1$-forms and the Hodge split; the change of variables uses the Jacobian determinant, with hyperspherical factor $r^{3}\sin^{2}\theta\sin\theta_{\mathrm{azm}}$.
