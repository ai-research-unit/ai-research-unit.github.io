# __The Dual Pairing and the Adjoint on $\mathbb{R}^{2}$__

## Introduction

On $\mathbb{R}^{2}$ the dual $(\mathbb{R}^{2})^{*}$ has dimension $2$, the evaluation pairing is the canonical bilinear map $(\mathbb{R}^{2})^{*}\times\mathbb{R}^{2}\to\mathbb{R}$, and the transpose of an endomorphism is an endomorphism of the dual. Once a nondegenerate bilinear form is fixed, the adjoint $T^{*}$ is defined by $b(Tx,y)=b(x,T^{*}y)$ and is $G^{-1}T^{\mathsf T}G$. This article treats these objects at $n=2$ for the Euclidean form of inertia $(2,0)$ and the hyperbolic form of inertia $(1,1)$. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *The Dual Pairing and the Adjoint*.

## The Dual Space and the Pairing

**The dual.** $(\mathbb{R}^{2})^{*}=\operatorname{Hom}_{\mathbb{R}}(\mathbb{R}^{2},\mathbb{R})$, of dimension $2$; a functional is $f(x)=a_{1}x_{1}+a_{2}x_{2}$ for a unique pair $(a_{1},a_{2})$, and the dual basis $e^{1},e^{2}$ satisfies $e^{i}(e_{j})=\delta^{i}_{j}$.

**The pairing.** $(f,x)\mapsto f(x)$ is bilinear and nondegenerate: if $f(x)=0$ for all $x$ then $f=0$, and if $f(x)=0$ for all $f$ then $x=0$. It needs no form and no identification of the dual with the space.

**The matrix form.** In the standard basis a functional is a row vector $(a_{1},a_{2})$ and $f(x)=(a_{1},a_{2})\binom{x_{1}}{x_{2}}$, so the dual is the space of rows and the space is the space of columns. Under a basis change $P$ the dual basis changes by $(P^{\mathsf T})^{-1}$.

**Annihilators.** For a subspace $U\subset\mathbb{R}^{2}$ the annihilator $U^{\circ}=\{f:f|_{U}=0\}$ has dimension $2-\dim U$: a line annihilates a line in the dual plane (the **dual line**), and $\{0\}$ annihilates everything, $\mathbb{R}^{2}$ annihilates only $0$ (*The Subspaces of $\mathbb{R}^{2}$*).

**The transpose.** For $T\in\operatorname{End}(\mathbb{R}^{2})$ the transpose $T^{\mathsf T}:(\mathbb{R}^{2})^{*}\to(\mathbb{R}^{2})^{*}$ is $f\mapsto f\circ T$; its matrix in the dual basis is the transpose of the matrix of $T$ in the standard basis. The transpose reverses products, $(ST)^{\mathsf T}=T^{\mathsf T}S^{\mathsf T}$, and has the same determinant and characteristic polynomial as $T$.

## The Adjoint Relative to a Form

**Definition.** Let $G$ be the matrix of a nondegenerate symmetric bilinear form $b$ (inertia $(2,0)$ or $(1,1)$). The **adjoint** of $T$ relative to $b$ is the unique endomorphism $T^{*}$ with
$$
b(Tx,y)=b(x,T^{*}y)\quad\text{for all }x,y\in\mathbb{R}^{2},
$$
and in coordinates $T^{*}=G^{-1}T^{\mathsf T}G$.

**The Euclidean case.** $G=I_{2}$: $T^{*}=T^{\mathsf T}$. The self-adjoint endomorphisms are the symmetric $2\times2$ matrices, a space of dimension $3$; the adjoint of a rotation-dilation block $\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$ is its transpose $\begin{pmatrix}a&b\\ -b&a\end{pmatrix}$. A map is orthogonal iff $T^{*}T=I$, i.e. $T^{\mathsf T}T=I$: the group $\mathrm{O}(2)$, the rotations and reflections (*The Matrix Groups on $\mathbb{R}^{2}$*).

**The hyperbolic case.** $G=\begin{pmatrix}1&0\\ 0&-1\end{pmatrix}$ of inertia $(1,1)$: if $T=\begin{pmatrix}\alpha&\beta\\ \gamma&\delta\end{pmatrix}$ then $T^{*}=\begin{pmatrix}\alpha&-\gamma\\ -\beta&\delta\end{pmatrix}$. The self-adjoint $T$ satisfy $\beta=-\gamma$; the maps with $T^{*}T=I$ form $\mathrm{O}(1,1)$, the hyperbolic rotations and the reflections in the null or non-null directions.

**The symmetric and skew parts.** Every $T$ splits relative to a form as $T=\tfrac12(T+T^{*})+\tfrac12(T-T^{*})$, a $b$-self-adjoint and a $b$-skew part; for the Euclidean form these are the symmetric and the skew-symmetric matrices, the skew part being $a\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$, the infinitesimal rotations $\mathfrak{so}(2)$ of dimension $1$.

## The Adjoint, the Dual and the Lines

**The identification.** The form $b$ gives the isomorphism $\flat:\mathbb{R}^{2}\to(\mathbb{R}^{2})^{*}$, $x\mapsto b(x,\cdot)$; in matrix terms $x\mapsto Gx$ (as a row $x^{\mathsf T}G$). The adjoint $T^{*}$ is the endomorphism making the diagram with $\flat$ commute: $T^{*}=(\flat)^{-1}\circ T^{\mathsf T}\circ\flat$. In the Euclidean case $\flat$ is the identity of columns and rows; in the hyperbolic case it flips the sign of the second coordinate.

**The dual line and the orthogonal complement.** For a line $U$ and the form $G$, the annihilator $U^{\circ}$ is identified through $\flat$ with the $G$-orthogonal complement $U^{\perp}$: the line is the set of $G$-orthogonal vectors to $U$. In the plane, $U^{\perp}$ is a line; it equals $U$ exactly for the null lines of the $(1,1)$ form.

**Examples.** The transpose of a reflection in a line is the reflection in the line (a reflection is symmetric); the transpose of a rotation by $\theta$ is the rotation by $-\theta$; the adjoint of a hyperbolic rotation $\begin{pmatrix}\cosh t&\sinh t\\ \sinh t&\cosh t\end{pmatrix}$ is itself, while the Lorentzian skew maps are the multiples of $\begin{pmatrix}0&1\\ 1&0\end{pmatrix}$.

**Summary.** On $\mathbb{R}^{2}$ the dual has dimension $2$ with the canonical evaluation pairing and the annihilator of a line is a dual line; the transpose is the dual map; relative to a form of inertia $(2,0)$ or $(1,1)$ the adjoint is $T^{*}=G^{-1}T^{\mathsf T}G$, the Euclidean adjoint being the transpose and the hyperbolic adjoint flipping the sign of the off-diagonal entries.
