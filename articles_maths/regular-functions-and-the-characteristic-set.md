# __Regular Functions and the Characteristic Set__

## Introduction

On a material sector $V=A^{-}$ with its quadratic form $N$ of inertia $(p,q)$, the first-order Dirac-type operator and its scalar square define the regularity pair; regular functions satisfy a first-order system and hence a second-order wave or Laplace equation, while the characteristic set of the second-order operator is the N-null cone of $N$ in the dual variables. This article states the operators, the regularity pair, the analyticity and harmonicity statements, and the characteristic set. The biquaternion instance is [Biquaternion Regular Functions](biquaternion-regular-functions.html) and the operator construction is [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** Let $V$ be a real vector space of dimension $m$ with non-degenerate quadratic form $N$ of inertia $(p,q)$, polar form $b$, and coordinates $x=(x_1,\dots,x_m)$ adapted to an $N$-orthonormal basis $e_i$ with $N(e_i)=\varepsilon_i\in\{\pm1\}$, $p$ plus signs and $q$ minus signs. The partial derivatives are $\partial_i=\partial/\partial x_i$. The scalar **wave operator** is
$$
\Box_{N}=\sum_{i=1}^{m}\varepsilon_i\,\partial_i^{2},
$$
whose principal symbol is $N(\xi)=\sum_i\varepsilon_i\xi_i^{2}$.

## The First-Order Operator and the Regularity Pair

Assume given a real or complex representation $\rho$ of the Clifford algebra $\mathrm{Cl}(V,N)$ on a carrier space $W$, so that $\rho(v)^{2}=N(v)\,\mathrm{id}_W$ and $\rho(v)\rho(w)+\rho(w)\rho(v)=2b(v,w)\,\mathrm{id}_W$. In the $N$-orthonormal basis set $\gamma_i=\rho(e_i)$; then $\gamma_i^{2}=\varepsilon_i$ and $\gamma_i\gamma_j+\gamma_j\gamma_i=2\varepsilon_i\delta_{ij}$.

The **Dirac-type operator** (the first-order regularity operator) is
$$
D=\sum_{i=1}^{m}\gamma_i\,\partial_i.
$$
With respect to the positive form $H$, its formal adjoint is $D^{*}=D$ when the $\gamma_i$ are $H$-skew-adjoint and $D^{*}=-D$ when they are $H$-self-adjoint; with the Clifford relations,
$$
D^{2}=\sum_{i=1}^{m}\gamma_i^{2}\partial_i^{2}
+\sum_{i<j}(\gamma_i\gamma_j+\gamma_j\gamma_i)\partial_i\partial_j
=\sum_{i=1}^{m}\varepsilon_i\,\partial_i^{2}
=\Box_{N}.
$$
When the representation is definite ($q=0$ or $p=0$), the sign can be adjusted so that $D^{*}D=\Box_{N}$ is positive or negative elliptic; in the indefinite case $D$ is a hyperbolic Dirac-type operator.

**Definition (regular).** Let $\Omega\subseteq V$ be open and let $f:\Omega\to W$ be continuously differentiable. Then $f$ is **left-regular** (or **monogenic**) if
$$
Df=\sum_{i=1}^{m}\gamma_i\,\partial_i f=0
$$
on $\Omega$; it is **right-regular** if $\sum_i\partial_i f\,\gamma_i=0$. In this series regular without qualification means left-regular. The pair $(D,\Box_N)$ with $\Box_N=D^{2}$ is the **regularity pair**; the first-order equation $Df=0$ is the regularity equation and the second-order equation $\Box_N f=0$ is its scalar consequence.

## Analyticity and Harmonicity

- **Harmonicity.** Every regular function is harmonic for $\Box_N$: if $Df=0$, then $\Box_N f=D^{2}f=0$. Conversely, a solution of $\Box_N f=0$ need not satisfy $Df=0$; the first-order system is a strict refinement of the second-order equation (it is a Hodge-type or Cauchy–Riemann-type system whose compatibility operator is $\Box_N$).
- **Analyticity in the definite case.** If $N$ is definite, $D$ is elliptic; by elliptic regularity, every smooth (or distributional) solution of $Df=0$ is real analytic, and the Cauchy data on a non-characteristic hypersurface determine the solution locally. There are no non-trivial compactly supported regular functions.
- **Non-analyticity in the indefinite case.** If $p,q>0$, $D$ is hyperbolic and $\Box_N$ is a wave operator. Smooth regular functions need not be real analytic; they satisfy finite propagation of singularities and admit characteristic Cauchy problems along null hypersurfaces. The characteristic set is computed below.
- **Plane waves.** For $\xi\in V$ with $N(\xi)=0$ and a constant spinor $w\in W$ with $\rho(\xi)w=0$ (when such a $w$ exists), the plane wave $f(x)=e^{i\,b(x,\xi)}w$ is regular, since $Df=i\rho(\xi)f=0$. The existence of the spinor $w$ depends on the representation; the null condition $N(\xi)=0$ is necessary for a scalar exponential to solve $\Box_N$.

## The Characteristic Set

The characteristic set of the second-order operator $\Box_N$ is
$$
\operatorname{Char}(\Box_N)
=\{(x,\xi)\in T^{*}V:\ N(\xi)=0\}
=T^{*}V\times_{V}\mathcal N,
$$
where $\mathcal N=\{N=0\}\subseteq V$ is the null cone in the dual variables. Equivalently, the characteristic covectors at every point are the null covectors of $N$; the principal symbol is $N(\xi)=|\xi_+|^{2}-|\xi_-|^{2}$.

- If $N$ is definite, the only characteristic covector is $\xi=0$; the operator is elliptic and its characteristic set is the zero section.
- If $N$ is indefinite, the characteristic set is the cone of null covectors, a real algebraic hypersurface of dimension $m-1$ in each fibre; it is the dual null cone, identified with $\mathcal N$ using the non-degenerate polar form $b$.
- The characteristic set of $D$ is the same cone: for a Clifford representation the determinant of the principal symbol $\sum_i\gamma_i\xi_i$ vanishes exactly when $N(\xi)=0$ (the Clifford symbol squares to $N(\xi)\mathrm{id}_W$).
- The bicharacteristics of $\Box_N$ are the null geodesics of the pseudo-Riemannian metric $N$; the propagation of singularities of a regular function follows them.

The topology and components of the null cone are [The Topology of the N-Null Cone](the-topology-of-the-n-null-cone.html); the wave operator on the biquaternion sector is [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html); the Fourier transform and the symbol are [The Fourier Transform and Plancherel on a Material Sector](the-fourier-transform-and-plancherel-on-a-material-sector.html).

## Summary

Given a Clifford representation $\rho$ of $(V,N)$, the Dirac-type operator $D=\sum_i\gamma_i\partial_i$ satisfies $D^{2}=\Box_N=\sum_i\varepsilon_i\partial_i^{2}$. Regular functions ($Df=0$) are harmonic ($\Box_N f=0$) but not conversely. In the definite case $D$ is elliptic and regular functions are analytic; in the indefinite case $D$ is hyperbolic and smooth regular functions need not be analytic. The characteristic set of $\Box_N$ is the N-null cone of $N$ in the dual variables, $\{N(\xi)=0\}$, which for definite $N$ is only the zero section and for indefinite $N$ is a genuine cone of dimension $m-1$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $D$ | Dirac-type first-order operator |
| $\Box_N$ | wave/Laplace operator with symbol $N$ |
| $\gamma_i=\rho(e_i)$ | Clifford generators |
| $\operatorname{Char}(\Box_N)$ | characteristic set $\{N(\xi)=0\}$ |

## Further Reading

- [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html). The first-order derivative and the d'Alembertian.
- [Biquaternion Regular Functions](biquaternion-regular-functions.html). The biquaternion instance.
- [The Fourier Transform and Plancherel on a Material Sector](the-fourier-transform-and-plancherel-on-a-material-sector.html). The symbol and the Fourier transform.
- [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html). The geometry of $N=0$.
