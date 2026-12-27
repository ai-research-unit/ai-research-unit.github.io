# __Differential Calculus on $\mathbb{R}^{3}$__

## Introduction

On $\mathbb{R}^{3}$ the derivative of a map is a linear map represented by a $3\times3$ Jacobian matrix, and the vector analysis of gradient, divergence, curl and Laplacian, the integral theorems of Stokes and the divergence theorem, and the change of variables are the three-dimensional version of the plane theory. This article treats the derivative and the Jacobian, the local theorems, the vector analysis and the change of variables. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *Differential Calculus on Normed Spaces*.

## The Derivative and the Jacobian

**The Fréchet derivative.** $F:\mathbb{R}^{3}\to\mathbb{R}^{3}$ is differentiable at $a$ if $F(a+h)=F(a)+DF(a)h+o(\lVert h\rVert)$ with $DF(a)$ linear; in the standard basis $DF(a)$ is the **Jacobian**
$$
J_{F}(a)=\bigl(\partial_{j}F_{i}(a)\bigr)_{1\le i,j\le3},
$$
a $3\times3$ matrix whose columns are $\partial_{1}F,\partial_{2}F,\partial_{3}F$.

**Partial and directional derivatives.** $\partial_{i}F=\lim_{t\to0}\frac{F(a+te_{i})-F(a)}{t}$; the directional derivative is $DF(a)v$. $F$ is $C^{1}$ iff all partial derivatives exist and are continuous.

**The chain rule.** $D(G\circ F)(a)=DG(F(a))\,DF(a)$, the product of the $3\times3$ matrices.

**The gradient.** For $f:\mathbb{R}^{3}\to\mathbb{R}$, $\nabla f=(\partial_{1}f,\partial_{2}f,\partial_{3}f)$ and $Df(a)v=\nabla f(a)\cdot v$; the gradient is orthogonal to the level surface; the directional derivative along a unit $v$ is $\nabla f\cdot v$, maximal along the gradient.

## The Local Theorems

**The inverse function theorem.** If $F$ is $C^{1}$ near $a$ and $\det J_{F}(a)\neq0$, then $F$ is a local diffeomorphism, with $D(F^{-1})(F(a))=J_{F}(a)^{-1}$.

**The implicit function theorem.** If $F:\mathbb{R}^{3}\to\mathbb{R}$ is $C^{1}$ near $a$ with $F(a)=0$ and $\nabla F(a)\neq0$ (say $\partial_{3}F(a)\neq0$), then the surface $\{F=0\}$ is locally the graph $x_{3}=g(x_{1},x_{2})$ with $g$ of class $C^{1}$ and $\partial_{j}g=-\partial_{j}F/\partial_{3}F$; more generally a regular level set of a map $\mathbb{R}^{3}\to\mathbb{R}^{2}$ is a smooth curve.

**Taylor and critical points.** For $f\in C^{2}$,
$$
f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12 h^{\mathsf T}H(a)\,h+o(\lVert h\rVert^{2}),
$$
$H$ the symmetric $3\times3$ **Hessian**. At a critical point the inertia of $H$ classifies the critical point: $3$ positive (minimum), $0$ positive (maximum), $1$ or $2$ (saddle), a zero eigenvalue is degenerate. The Morse lemma: near a nondegenerate critical point, $f$ is a quadratic form of the same inertia in suitable coordinates.

## Vector Analysis and Change of Variables

**The operators.** $\operatorname{grad}f=\nabla f$; $\operatorname{div}F=\partial_{1}F_{1}+\partial_{2}F_{2}+\partial_{3}F_{3}$; $\operatorname{curl}F=\nabla\times F$ (a vector); $\Delta f=\partial_{1}^{2}f+\partial_{2}^{2}f+\partial_{3}^{2}f$. A field with $\operatorname{curl}F=0$ is locally a gradient; a field with $\operatorname{div}F=0$ is locally a curl.

**The integral theorems.** For a region $\Omega\subset\mathbb{R}^{3}$ with smooth boundary:
- **Gauss (divergence theorem):** $\iiint_{\Omega}\operatorname{div}F\,dV=\iint_{\partial\Omega}F\cdot n\,dS$;
- **Stokes (Kelvin–Stokes):** for a surface $\Sigma$ with boundary $\gamma$ and a unit normal $n$, $\iint_{\Sigma}\operatorname{curl}F\cdot n\,dS=\oint_{\gamma}F\cdot dx$;
- **Green's identities:** $\iiint_{\Omega}(f\Delta g+\nabla f\cdot\nabla g)=\iint_{\partial\Omega}f\,\partial_{n}g$, and its symmetric form.

The identity $d^{2}=0$ of the exterior derivative gives $\operatorname{curl}\operatorname{grad}=0$ and $\operatorname{div}\operatorname{curl}=0$ (*The Exterior Powers on $\mathbb{R}^{3}$*).

**The change of variables.** For a diffeomorphism $F:U\to V$ of open sets,
$$
\int_{V}g(y)\,dy=\int_{U}g(F(x))\,\lvert\det J_{F}(x)\rvert\,dx.
$$
In spherical coordinates $F(r,\theta,\theta_{\mathrm{azm}})=(r\sin\theta\cos\theta_{\mathrm{azm}},r\sin\theta\sin\theta_{\mathrm{azm}},r\cos\theta)$ the Jacobian is $r^{2}\sin\theta$, so $dx=r^{2}\sin\theta\,dr\,d\theta\,d\theta_{\mathrm{azm}}$.

**Summary.** On $\mathbb{R}^{3}$ the derivative is a $3\times3$ Jacobian matrix with the chain rule as matrix product; an invertible Jacobian gives a local diffeomorphism and a nonzero gradient solves a scalar equation implicitly; the Hessian classifies nondegenerate critical points by inertia; grad, div, curl and the Laplacian with the divergence theorem and Stokes's theorem are the vector analysis, and the change of variables uses the Jacobian determinant.
