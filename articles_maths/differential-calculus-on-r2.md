# __Differential Calculus on $\mathbb{R}^{2}$__

## Introduction

On $\mathbb{R}^{2}$ the differential of a map at a point is a linear map $\mathbb{R}^{2}\to\mathbb{R}^{2}$, represented by the $2\times2$ Jacobian matrix, and the local theorems (inverse, implicit function, Taylor) take the form of statements about this matrix and the Hessian. This article treats the derivative and the Jacobian, the local theorems, the vector analysis and the change of variables. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *Differential Calculus on Normed Spaces*.

## The Derivative and the Jacobian

**The Fréchet derivative.** A map $F:\mathbb{R}^{2}\to\mathbb{R}^{2}$ is differentiable at $a$ if there is a linear map $DF(a):\mathbb{R}^{2}\to\mathbb{R}^{2}$ with $F(a+h)=F(a)+DF(a)h+o(\lVert h\rVert)$. The map $DF(a)$ is represented in the standard basis by the **Jacobian**
$$
J_{F}(a)=\begin{pmatrix}\partial_{1}F_{1}(a)&\partial_{2}F_{1}(a)\\ \partial_{1}F_{2}(a)&\partial_{2}F_{2}(a)\end{pmatrix},
$$
whose columns are the partial derivatives $\partial_{1}F,\partial_{2}F$.

**Partial and directional derivatives.** $\partial_{i}F=\lim_{t\to0}\frac{F(a+te_{i})-F(a)}{t}$; the directional derivative in a direction $v$ is $DF(a)v$. All partial derivatives exist and are continuous ($C^{1}$) exactly when $F$ is continuously differentiable.

**The chain rule.** For $G:\mathbb{R}^{2}\to\mathbb{R}^{2}$ differentiable at $F(a)$ and $F$ at $a$, $D(G\circ F)(a)=DG(F(a))\,DF(a)$: the product of the $2\times2$ matrices.

**The gradient.** For a scalar $f:\mathbb{R}^{2}\to\mathbb{R}$, $\nabla f=(\partial_{1}f,\partial_{2}f)$ and $Df(a)v=\nabla f(a)\cdot v$; the gradient is orthogonal to the level curve.

## The Local Theorems

**The inverse function theorem.** If $F$ is $C^{1}$ near $a$ and $J_{F}(a)$ is invertible ($\det J_{F}(a)\neq0$), then $F$ is a local diffeomorphism: there are neighbourhoods $U$ of $a$ and $V$ of $F(a)$ with $F|_{U}:U\to V$ a bijection whose inverse is $C^{1}$, with $D(F^{-1})(F(a))=J_{F}(a)^{-1}$.

**The implicit function theorem.** If $F:\mathbb{R}^{2}\times\mathbb{R}\to\mathbb{R}$ is $C^{1}$ near $(a,b)$ with $F(a,b)=0$ and $\partial_{y}F(a,b)\neq0$, then there is a unique $C^{1}$ function $y$ on a neighbourhood of $a$ with $y(a)=b$ and $F(x,y(x))=0$; $y'(a)=-\partial_{x}F/\partial_{y}F$. The geometric form: a regular level set of a map $\mathbb{R}^{2}\to\mathbb{R}$ is a smooth curve.

**Taylor and critical points.** For $f$ of class $C^{2}$,
$$
f(a+h)=f(a)+\nabla f(a)\cdot h+\tfrac12 h^{\mathsf T}H(a)\,h+o(\lVert h\rVert^{2}),
$$
with the Hessian $H(a)=\bigl(\partial_{i}\partial_{j}f(a)\bigr)$ a symmetric $2\times2$ matrix. At a critical point ($\nabla f=0$) the discriminant $\det H$ decides the type: $\det H>0$ and $\operatorname{tr}H>0$ is a minimum, $\det H>0$ and $\operatorname{tr}H<0$ a maximum, $\det H<0$ a saddle; $\det H=0$ is the degenerate case. The Morse lemma: at a nondegenerate critical point $f$ is, in suitable coordinates, a quadratic form of the same inertia.

## Vector Analysis and Change of Variables

**The operators.** $\operatorname{grad}f=(\partial_{1}f,\partial_{2}f)$, $\operatorname{div}F=\partial_{1}F_{1}+\partial_{2}F_{2}$, the scalar **curl** $\operatorname{curl}F=\partial_{1}F_{2}-\partial_{2}F_{1}$, and the Laplacian $\Delta f=\partial_{1}^{2}f+\partial_{2}^{2}f$. For a vector field $F=(P,Q)$ a potential $f$ with $\nabla f=F$ exists locally iff $\operatorname{curl}F=0$.

**Green's theorem.** For a positively oriented Jordan curve $\gamma$ bounding a region $\Omega$ and a $C^{1}$ field $F$,
$$
\oint_{\gamma}F\cdot dx=\iint_{\Omega}(\partial_{1}Q-\partial_{2}P)\,dx_{1}dx_{2},
$$
the two-dimensional Stokes theorem; the divergence theorem is $\oint_{\gamma}F\cdot n\,ds=\iint_{\Omega}\operatorname{div}F$.

**The change of variables.** For a diffeomorphism $F:U\to V$ of open sets,
$$
\int_{V} g(y)\,dy=\int_{U}g(F(x))\,\lvert\det J_{F}(x)\rvert\,dx.
$$
In polar coordinates $F(r,\theta)=(r\cos\theta,r\sin\theta)$ the Jacobian is $r$, so $dx_{1}dx_{2}=r\,dr\,d\theta$; in general $\lvert\det J_{F}\rvert$ is the area distortion.

**Summary.** On $\mathbb{R}^{2}$ the derivative is a $2\times2$ Jacobian matrix, with the chain rule as matrix product; an invertible Jacobian gives a local diffeomorphism and a nonzero partial derivative solves a scalar equation implicitly; the Hessian classifies the nondegenerate critical points, Green's theorem is the Stokes theorem of the plane, and the change of variables uses the Jacobian determinant.
