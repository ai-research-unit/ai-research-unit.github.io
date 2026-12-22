# __The Four Strata of Regularity and Radiality__

## Introduction

Two quadratic conditions cut a material sector into four cells. The first is **regularity**, the non-vanishing of the norm $N$; in the division and central simple cases where $N$ detects the non-units this is equivalent to invertibility. The second is **radiality**, the distinctness of the roots of the reduced polynomial; in the degree-two case the reduced polynomial is quadratic and radiality is the non-vanishing of its discriminant $\Delta$. This article introduces the two definitions, forms the four strata $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$, states their elementary topological properties and their dependence on the algebra and the signature, and records the biquaternion and quaternion instances. The second-wave article [Regularity and Radiality: The Two Quadratic Conditions](regularity-and-radiality-the-two-quadratic-conditions.html) develops the independence, the discriminant identity and further examples; it does not introduce the definitions. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{-}$ is its material sector, and $N$ is a non-degenerate quadratic form on $A$ which is an algebra norm when multiplicativity is used. Each element $x\in A^{-}$ is read through its **reduced polynomial** $p_x$: in the degree-two case it is the quadratic minimal/reduced polynomial, and in the matrix case it is the characteristic polynomial of the matrix. The reduced polynomial is not the characteristic polynomial of the left multiplication $L_x$, which repeats it with the multiplicities of the regular representation. When $x$ is quadratic,
$$
p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x),
$$
and its discriminant is $\Delta(x)=\tau(x)^{2}-4\nu(x)$.

## Regularity

**Definition.** An element $x\in A^{-}$ is **regular** when $N(x)\neq0$. It is **non-regular** when $N(x)=0$.

**Proposition (invertibility).** If $N$ is an algebra norm with $N(x)=0$ exactly on the non-invertible elements of $A$, then $x\in A^{-}$ is regular if and only if $x$ is invertible in $A$.

*Proof.* The equivalence is the defining property of the norm. In the classical composition algebras (the complex numbers, quaternions, split quaternions and biquaternions) the statement is [Quadratic Forms over Algebras and Norms](quadratic-forms-over-algebras-and-norms.html), §*The Norm and Invertibility*. $\square$

The set of non-regular elements is the zero set of the quadratic form $N$; after removing the origin it is the null cone of [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html).

## Radiality

**Definition.** An element $x\in A^{-}$ is **radial** when its reduced polynomial $p_x$ has distinct roots in $\mathbb C$; it is **non-radial** when $p_x$ has a repeated root.

**Proposition (the quadratic case).** If $p_x$ is quadratic as above, then $x$ is radial if and only if $\Delta(x)\neq0$. In that case the roots of $p_x$ are $\tfrac12(\tau(x)\pm\sqrt{\Delta(x)})$.

*Proof.* A quadratic polynomial has a repeated root exactly when its discriminant vanishes, and the displayed roots are the classical formula. $\square$

**Warning (which polynomial).** The invariant is the reduced polynomial of $x$ (the quadratic minimal/reduced polynomial in the degree-two case, the characteristic polynomial of the matrix in the matrix case). It is not the characteristic polynomial of the left multiplication $L_x$ on $A$. In the biquaternion instance the characteristic polynomial of $L_x$ is a power of the quadratic factor and its discriminant vanishes identically through the repeated multiplicities of the regular representation; the biquaternion radiality is $\Delta=-4B^{2}$, where $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ is the vector square of the reduced polynomial. The general definition above is the one used throughout Material Theory; the matrix case is [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html).

## The Four Strata

**Definition.** The **four strata** of the material sector are
$$
\Sigma_{11}=\{x\in A^{-}:N(x)\neq0,\ \Delta(x)\neq0\},\qquad
\Sigma_{10}=\{x\in A^{-}:N(x)\neq0,\ \Delta(x)=0\},
$$
$$
\Sigma_{01}=\{x\in A^{-}:N(x)=0,\ \Delta(x)\neq0\},\qquad
\Sigma_{00}=\{x\in A^{-}:N(x)=0,\ \Delta(x)=0\}.
$$
The first index is regularity ($1$ for $N\neq0$), the second is radiality ($1$ for $\Delta\neq0$). Their names are regular radial ($\Sigma_{11}$), regular non-radial ($\Sigma_{10}$), non-regular radial ($\Sigma_{01}$) and non-regular non-radial ($\Sigma_{00}$).

**Proposition (the partition).** The four strata are pairwise disjoint and their union is $A^{-}$.

*Proof.* For each $x\in A^{-}$ each of the two predicates $N(x)\neq0$ and $\Delta(x)\neq0$ is either true or false, giving exactly one of the four combinations. $\square$

When the discriminant function $\Delta$ is polynomial in the coordinates (as in the degree-2 case and in matrix algebras), the four strata are semialgebraic: $\Sigma_{11}$ is open, $\Sigma_{10}$ and $\Sigma_{01}$ are relatively open in the zero sets of one of the two functions, and the boundaries lie in the union of the two zero sets. The closures, the dimensions and the component counts are not fixed by the involution alone; they depend on the algebra and on the signature of $N$.

**Remark (non-emptiness).** In the biquaternion material sector all four strata are non-empty. In the quaternion material sector $A^{-}=\operatorname{Im}\mathbb H$ the norm is positive definite and the reduced polynomial is $\eta^{2}+q^{2}$ with discriminant $-4q^{2}$. For $q\neq0$ the discriminant is non-zero; at $q=0$ the polynomial is $\eta^{2}$ and $\Delta=0$. Thus $\Sigma_{11}=A^{-}\setminus\{0\}$ and $\Sigma_{00}=\{0\}$, while $\Sigma_{10}$ and $\Sigma_{01}$ are empty. In an algebra with a positive definite norm and a non-radial non-zero element, $\Sigma_{10}$ is non-empty and $\Sigma_{01}$ is empty. The definitions are general; the list of non-empty cells is a property of the instance.

## The Biquaternion Instance

For $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, $\sigma={}^{*}$ and $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$,
$$
N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},\qquad
\mu_{\tilde Q}(\eta)=\eta^{2}-2\,\mathrm{Sc}(\tilde Q)\eta+N(\tilde Q),\qquad
\Delta(\tilde Q)=-4|\vec q|^{2}=-4B^{2}.
$$
Thus regularity is $N\neq0$ and radiality is $\vec q\neq0$. The four strata have real dimensions $4,1,3,0$ and the components listed in [The Four Strata of Regularity and Radiality in the Material Sector](material-theory-four-strata-of-regularity-and-radiality.html); the general construction reads on $\mathbb B_\Phi$ through the reduced quadratic polynomial, not through the characteristic polynomial of $L_{\tilde Q}$.

## The Quaternion and Matrix Instances

- **Quaternions.** $A^{-}=\operatorname{Im}\mathbb H\cong\mathfrak{su}(2)$, $N(x)=|x|^{2}>0$ for $x\neq0$, and $\Delta(x)=-4|x|^{2}$. The strata are $\Sigma_{11}=A^{-}\setminus\{0\}$ and $\Sigma_{00}=\{0\}$.
- **Matrices.** For $A=M_n(\mathbb R)$ with $\sigma(X)=X^{\mathsf T}$, $A^{-}$ is the space of antisymmetric matrices. The characteristic polynomial of a matrix has distinct roots exactly when the matrix has simple spectrum; $\Sigma_{11}$ is the open set of regular matrices with simple spectrum, and the discriminant is the discriminant of the characteristic polynomial, as in [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). This is the general simple-spectrum form of radiality; for $n=2$ it is the quadratic discriminant above.

## Summary

Regularity is $N(x)\neq0$ (invertibility when the zero set of $N$ is the non-units, as in the division and central simple cases); radiality is the distinctness of the roots of the reduced polynomial, and in the degree-two case it is $\Delta=\tau^{2}-4\nu\neq0$. The four strata $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ are the four combinations of the two predicates and partition $A^{-}$. Their non-emptiness, dimensions and closures depend on the instance: in the biquaternion material sector all four are non-empty of dimensions $4,1,3,0$, while in the quaternion material sector only $\Sigma_{11}$ and $\Sigma_{00}$ are non-empty. The radiality invariant is the discriminant of the minimal/reduced polynomial, not of the characteristic polynomial of the left multiplication $L_x$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N$ | norm on $A$, restricted to $A^{-}$ |
| $p_x$ | reduced polynomial of $x$ |
| $\tau(x),\nu(x)$ | coefficients of the quadratic reduced polynomial |
| $\Delta(x)$ | discriminant $\tau^{2}-4\nu$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four strata |
| $B^{2}$ | vector square in the biquaternion instance; $\Delta=-4B^{2}$ |

## Further Reading

- [Regularity and Radiality: The Two Quadratic Conditions](regularity-and-radiality-the-two-quadratic-conditions.html). Independence, the discriminant identity and further examples.
- [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html). The non-radial cone and the matrix case.
- [Potency Classes and the Four Strata](potency-classes-and-the-four-strata.html). The classification by nilpotent, idempotent and unipotent shapes.
- [The Null Cone and the Level Sets of the Norm](the-null-cone-and-the-level-sets-of-the-norm.html). The zero set of $N$.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html). The biquaternion four strata.
