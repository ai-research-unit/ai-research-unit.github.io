# __The Derivative and the Wave Operator on a Material Sector__

## Introduction

The analysis of a material sector uses the quadratic form $N$ as its principal symbol. This article fixes the derivative, the first-order regularity operator when the sector is a Clifford module, and the second-order wave operator of signature $(p,q)$. It shows that the principal symbol of the wave operator is $N$ (in the dual variables), that its characteristic set is the null cone of [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html), and that every solution of the first-order equation is a solution of the second-order equation. No physical wave equation is assumed: the operators are the real analysis of the quadratic form. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $V=A^{-}$ is the material sector with non-degenerate $N$ of signature $(p,q)$. Choose an $N$-orthogonal basis $e_1,\ldots,e_m$ with
$$
N\Bigl(\sum x_i e_i\Bigr)=\sum_{i=1}^{p}x_i^{2}-\sum_{j=p+1}^{m}x_j^{2}=\sum_{i=1}^{m}\epsilon_i x_i^{2},\qquad \epsilon_i=\begin{cases}+1,&i\le p,\\-1,&i>p.\end{cases}
$$
The derivative $\partial_i=\partial/\partial x_i$ is the ordinary partial derivative in the real coordinates $x_i$.

## The Wave Operator and Its Symbol

**Definition.** The **wave operator** (or d'Alembertian) of $(V,N)$ is
$$
\Box_N=\sum_{i=1}^{m}\epsilon_i\partial_i^{2}.
$$
It is the Laplace–Beltrami operator of the flat metric $N$ up to the overall sign convention $\Box_N=-\sum_i\partial_i^{2}$ in the definite case. It is independent of the choice of the $N$-orthogonal basis up to an orthogonal change of coordinates.

**Proposition (principal symbol).** The principal symbol of $\Box_N$ is the quadratic form
$$
\sigma(\Box_N)(\xi)=\sum_{i=1}^{m}\epsilon_i\xi_i^{2}=N(\xi)
$$
on the dual space $V^{*}$, under the identification of $\xi$ with the coordinates of the covector in the dual orthogonal basis.

*Proof.* Under the standard symbol convention $\partial_i\mapsto\xi_i$, the principal symbol is $\sum_i\epsilon_i\xi_i^{2}=N(\xi)$. In the Fourier multiplier convention $\partial_i\mapsto i\xi_i$ it is $-N(\xi)$; the two conventions differ by the overall sign and have the same zero set. $\square$

**The characteristic set.** The characteristic set of $\Box_N$ is
$$
\operatorname{Char}(\Box_N)=\{\xi\in V^{*}\setminus\{0\}:N(\xi)=0\}=\mathcal N^{-}_{*},
$$
the null cone in the dual variables. In the definite case it is empty and the operator is elliptic; in the indefinite case it is the cone of the dual signature.

## The First-Order Operator and Regularity

When $V$ is a module for the Clifford algebra $\mathrm{Cl}(V,N)$ (equivalently, when the material sector carries a representation $c:V\to\operatorname{End}(S)$ satisfying $c(u)c(v)+c(v)c(u)=2b_N(u,v)\operatorname{id}_S$), the **Dirac operator** on smooth $S$-valued functions is
$$
D=\sum_{i=1}^{m}\epsilon_i\,c(e_i)\,\partial_i,
\qquad
D^{2}=\sum_{i=1}^{m}\epsilon_i\partial_i^{2}=\Box_N
$$
in the convention $c(e_i)^{2}=\epsilon_i\operatorname{id}$. For the opposite convention $c(e_i)^{2}=-\epsilon_i$, replace $\epsilon_i$ by $-\epsilon_i$; the characteristic set is still the null cone. A function $f$ is **regular** (or monogenic) when $Df=0$. Then $\Box_N f=D^{2}f=0$, so every regular function is harmonic for the wave operator.

In the biquaternion instance the algebra itself supplies the Clifford module: left multiplication by the orthonormal basis of $\mathbb B_\Phi$ gives the Cauchy–Riemann operator and the second-order d'Alembertian; the computation is [The Derivative, Regularity and the d'Alembertian in the Material Sector](material-theory-derivative-regularity-and-the-dalembertian.html). In a general material sector the existence of $D$ requires the Clifford-module structure; the second-order operator $\Box_N$ exists for every $(V,N)$ and is the canonical one. The regularity equations and the characteristic set are developed in [Regular Functions and the Characteristic Set](regular-functions-and-the-characteristic-set.html).

## The Signature Cases

| signature $(p,q)$ | $N$ | $\Box_N$ | characteristic set |
|---|---|---|---|
| definite $(m,0)$ or $(0,m)$ | definite | elliptic Laplacian (up to sign) | empty |
| Lorentzian $(m-1,1)$ or $(1,m-1)$ | indefinite | wave operator | the double cone |
| split $(p,q)$ with $p,q\ge1$ | indefinite | ultrahyperbolic operator | the cone with link $S^{p-1}\times S^{q-1}$ |

The inertia of $N$ on the material sector is that of [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html).

## Limits

The article treats the differential operators as operators on functions on the real vector space $V$ with the quadratic form $N$. No physical field equation, no mass parameter, no dispersion relation and no spacetime are assumed. The symbol and the characteristic set are algebraic objects of the dual quadratic form; the name d'Alembertian is the name of $\Box_N$ in the Lorentzian signature, not a postulate.

## Summary

For an $N$-orthogonal basis of signature $(p,q)$, the wave operator is $\Box_N=\sum_i\epsilon_i\partial_i^{2}$, its principal symbol is $N(\xi)=\sum_i\epsilon_i\xi_i^{2}$ in the dual variables, and its characteristic set is the dual null cone (empty in the definite case). When the material sector is a Clifford module, the first-order Dirac operator $D=\sum_i\epsilon_i c(e_i)\partial_i$ satisfies $D^{2}=\Box_N$ and its kernel is the regularity equation; every regular function is harmonic for $\Box_N$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $e_i,\epsilon_i$ | $N$-orthogonal basis and signs |
| $\Box_N$ | $\sum_i\epsilon_i\partial_i^{2}$ |
| $N(\xi)$ | principal symbol in the dual variables |
| $\operatorname{Char}(\Box_N)$ | dual null cone |
| $D$ | first-order Dirac operator on a Clifford module |

## Further Reading

- [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html). The dual cone.
- [Regular Functions and the Characteristic Set](regular-functions-and-the-characteristic-set.html). The regularity equation and its analytic properties.
- [Clifford Analysis](clifford-analysis.html). Dirac operators and monogenic functions.
- [The Derivative, Regularity and the d'Alembertian in the Material Sector](material-theory-derivative-regularity-and-the-dalembertian.html). The biquaternion instance.
