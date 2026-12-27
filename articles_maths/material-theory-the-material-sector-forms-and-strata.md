# __Finite-Dimensional Material Theory: The Material Sector, Forms and Strata__

## Introduction

This is the lead of the Finite-Dimensional Theory wing of **Material Theory**. $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with its positive involution ${}^{*}$; $A^{+}=\{a:a^{*}=a\}$ is the informational sector, with positive cone $C_+=\{\sum_j a_j^{*}a_j\}$ and canonical positive trace $\tau$, and $A^{-}=\{a:a^{*}=-a\}$ is the **material sector**. The material sector is derived from the finite-dimensional informational hypotheses in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the parent lead is [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html) and the dimension-free wing is [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The biquaternion series [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html) is the instance at $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ and $\sigma={}^{*}$.

The finite-dimensional theory is the material counterpart of [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html) in the same Part V. Its object is not a physical substance and not a state space: it is the pair $(A,{}^{*})$, the derived anti-Hermitian Lie algebra $A^{-}$, the restrictions of the quadratic forms of $A$, the two predicates of N-regularity and radiality, the four strata, the null cone and level sets, the congruence action, and the analysis of the sector. It does not define matter, energy, momentum, a mass shell, a spacetime metric, a wave equation, a gauge field, a state, a channel, a measurement, an entropy or a probability; those belong to the relevant physics and informational articles and are not hypotheses of this series.

The finite-dimensional articles below supply the definitions and the general statements that the biquaternion material series specialises; the dimension-free statements are in [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). Neither defines matter, energy, momentum, a mass shell, a spacetime metric, a wave equation, a gauge field, a state, a channel, a measurement, an entropy or a probability; those belong to the relevant physics and informational articles and are not hypotheses of this series.

## The General Object

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution, and let $\sigma$ be its involution, a conjugate-linear anti-automorphism with $\sigma^2=\mathrm{id}$. Write
$$
A^{+}=\{x\in A:\sigma(x)=x\},\qquad
A^{-}=\{x\in A:\sigma(x)=-x\}.
$$
Because $2$ is invertible in the base field, the algebra decomposes as
$$
A=A^{+}\oplus A^{-},\qquad x=\tfrac12(x+\sigma(x))+\tfrac12(x-\sigma(x)).
$$
The subspace $A^{-}$ is the **material sector** of $(A,\sigma)$ and $A^{+}$ is the **informational sector**. Neither is in general a subalgebra of $A$. The commutator $[x,y]=xy-yx$ does close in $A^{-}$; $A^{-}$ is a real Lie algebra. The symmetrised product $x\bullet y=\tfrac12(xy+yx)$ lands in $A^{+}$ and gives the complementary product split. The sector contains no nonzero idempotent, no positive element and no order unit; the description of the sector as a real vector space is real-linear because the involution is conjugate-linear. The sector names are general; the letters $\mathbb B_\Phi$ and $\mathbb B_\Psi$ are reserved for the biquaternion instance.

The algebra is assumed to carry a non-degenerate quadratic form $N$ and a positive definite quadratic form $H$. In the principal instances $N$ is multiplicative (an algebra norm) and $H$ is positive definite; the general statements below say when multiplicativity is used. The restrictions of $N$ and $H$ to $A^{-}$ are written $N^{-}$ and $H^{-}$ when the notation needs the sector.

**The degree-two case.** For the strata, an element $x\in A^{-}$ is read through its reduced polynomial $p_x$ (the quadratic minimal/reduced polynomial in the degree-two case, and the characteristic polynomial in the matrix case). When $x$ is quadratic, $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$, and its discriminant is
$$
\Delta(x)=\tau(x)^{2}-4\nu(x).
$$
In the biquaternion instance the reduced quadratic polynomial of an element is $\eta^{2}-2\,\mathrm{Sc}(x)\eta+N(x)$ and its discriminant is $-4B^{2}$. In every case the characteristic polynomial of the left multiplication $L_x$ is not the radiality invariant: it repeats the reduced polynomial with the multiplicities of the regular representation and its discriminant vanishes for that reason.

## The Derivation from the Informational Hypotheses

The standing hypotheses of the finite-dimensional informational theory are $A$, $A^{+}$, $C_+$, $1$ and $\tau$; the material sector is their complement. The derivation is repeated here in one paragraph and proved in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html):
- $A=A^{+}\oplus A^{-}$ and $a=\tfrac12(a+a^{*})+\tfrac12(a-a^{*})$ (real-linear);
- $A^{-}$ contains no nonzero idempotent, $A^{-}\cap C_+=\{0\}$, and $x^{2}=-x^{*}x\in -C_+$ for $x\in A^{-}$;
- the six product inclusions, so $A^{-}$ is a Lie algebra for the commutator and $A^{+}$ a Jordan algebra for the symmetrised product;
- the scalar exchange $iA^{+}=A^{-}$ and the borrowed spectrum $x=ih$, $h=-ix\in A^{+}$, with spectral projections in $A^{+}$;
- what the sector inherits ($\tau^{-}$, the forms, the congruence action) and what it does not (states, channels, entropy).

A terminological note: in a complex algebra the exchange uses the scalar $i$ of the base field; the internal element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ is a real-algebra device, treated in [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html).

## The Forms and Two Quadratics

The two basic restrictions are the positive definite form $H^{-}$ and the indefinite (or definite, according to $N$) form $N^{-}$. Their polar forms are
$$
H^{-}(x,y)=\tfrac12\bigl(H(x+y)-H(x)-H(y)\bigr),\qquad
N^{-}(x,y)=\tfrac12\bigl(N(x+y)-N(x)-N(y)\bigr).
$$
If $2$ is invertible in $\mathbb R$ the quadratic and bilinear descriptions are equivalent, by [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html). The radical of $N^{-}$ is $A^{-}\cap (A^{-})^{\perp_N}$; $H^{-}$ is non-degenerate because $H$ is positive definite. The signatures, the orthogonal decomposition, the hyperbolic planes and the Witt index are treated in [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html).

The two quadratics carry the two predicates of the theory: $N$ decides regularity and its zero set is the null cone; the discriminant $\Delta$ of the minimal/reduced polynomial decides radiality and its zero set is the non-radial set. No third form is introduced. In the biquaternion instance the four algebra forms restrict to $H$, $P=-H$, $N$ and $\mathrm{Kr}=-N$; the identities special to that algebra are stated there, not in the general definitions.

## Regularity, Radiality and the Four Strata

**Definition.** Let $x\in A^{-}$. The element is **regular** when $N(x)\neq0$; when $N$ is an algebra norm whose zero set is the non-units (the division and central simple cases) this is equivalent to invertibility of $x$ in $A$, while in a product algebra such as the split-biquaternion algebra $N$ can be null-free and does not detect all zero divisors. The element is **radial** when its reduced polynomial has distinct roots; when the reduced polynomial is the quadratic polynomial above this is the condition $\Delta(x)\neq0$.

The two conditions give the four strata
$$
\Sigma_{11}=\{N\neq0,\ \Delta\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ \Delta=0\},\quad
\Sigma_{01}=\{N=0,\ \Delta\neq0\},\quad
\Sigma_{00}=\{N=0,\ \Delta=0\}.
$$
They are disjoint and exhaust $A^{-}$ by the two-valued definition. Which of the four is empty and what their dimensions and components are depends on $A$, $\sigma$ and the signature of $N$. The definitions, the closure properties and the general discussion are in [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html); the development of regularity as invertibility and radiality as the quadratic discriminant is in [N-Regularity and Radiality: The Two Quadratic Conditions](n-regularity-and-radiality-the-two-quadratic-conditions.html).

## The Null Cone and the Level Sets

The **null cone** of the material sector is
$$
\mathcal N^{-}=\{x\in A^{-}\setminus\{0\}:N(x)=0\}.
$$
The complement of $\mathcal N^{-}\cup\{0\}$ is the set of N-regular elements, when $N$ is the algebra norm; the point $0$ is N-null and lies in $\Sigma_{00}$. The level sets $N^{-1}(c)$ for $c\neq0$ are smooth hypersurfaces because $N$ is non-degenerate; in an orthonormal basis of signature $(p,q)$ they are the hyperboloids $u\cdot u-v\cdot v=c$, of dimensions $\dim A^{-}-1$. The cone, its components, its link at the apex and its singular locus are treated in [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html) and [The Topology of the N-Null Cone](the-topology-of-the-n-null-cone.html).

## The Congruence Action

For $g\in A^{\times}$ define the congruence
$$
C_{g}(x)=g\,x\,\sigma(g).
$$
Since $\sigma(gx\sigma(g))=g\,\sigma(x)\,\sigma(g)$ and $\sigma(x)=-x$ on $A^{-}$, the map $C_g$ sends $A^{-}$ into itself. It is linear and invertible with inverse $C_{g^{-1}}$. When $N$ is multiplicative and $\sigma$-invariant (real-valued case, $N(\sigma(g))=N(g)$),
$$
N(C_g(x))=N(g)N(x)N(\sigma(g))=N(g)^{2}N(x);
$$
in the complex-valued biquaternion case $N(\sigma(g))=\overline{N(g)}$ and the factor is $|N(g)|^{2}$. In both cases the elements with $|N(g)|=1$ preserve $N$. When $H$ is compatible with the involution in the sense $H(xy,z)=H(y,\sigma(x)z)$, the subgroup $U_\sigma=\{g:g\sigma(g)=1\}$ preserves $H$. The degenerate parameters $g$ with $N(g)=0$ are not in the group; they define a map that drops rank on the cone. The group, the orbits and the orthogonal group are developed in [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html) and [The Orthogonal Group and the Orbits on the Level Sets](the-orthogonal-group-and-the-orbits-on-the-level-sets.html).

## Analysis on a Material Sector

Let $V=A^{-}$ with the quadratic form $N^{-}$ of signature $(p,q)$, and choose an $N$-orthogonal basis $e_1,\ldots,e_m$ with $N(\sum x_i e_i)=\sum\epsilon_i x_i^{2}$, $\epsilon_i=\pm1$. The second-order operator
$$
\Box_N=\sum_{i=1}^{m}\epsilon_i\frac{\partial^{2}}{\partial x_i^{2}}
$$
is the wave operator of signature $(p,q)$; its principal symbol is $N^{-}(\xi)=\sum\epsilon_i\xi_i^{2}$, and its characteristic set is the null cone in the dual variables. When $A^{-}$ is a module for the Clifford algebra $\mathrm{Cl}(V,N^{-})$, the first-order Dirac operator $D=\sum e_i\cdot\partial_i$ satisfies $D^{2}=\Box_N$ up to the standard sign convention, and its kernel is the regularity equation of the sector. The derivative, the regularity equation and the characteristic set are in [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html) and [Regular Functions and the Characteristic Set](regular-functions-and-the-characteristic-set.html); the Fourier transform and Plancherel are in [The Fourier Transform and Plancherel on a Material Sector](the-fourier-transform-and-plancherel-on-a-material-sector.html).

## The Biquaternion Instance

For $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ and $\sigma={}^{*}$, the involution is Hermitian conjugation, $A^{-}=\mathbb B_\Phi=\{iq'_te_t+\vec q\}$, $A^{+}=\mathbb B_\Psi=\{q_te_t+i\vec q'\}$, and the general definitions read as follows: $N(\tilde Q)=-q'_t{}^2+|\vec q|^{2}$ of inertia $(3,1)$, $H(\tilde Q)=q'_t{}^2+|\vec q|^{2}$ of inertia $(4,0)$, the minimal quadratic polynomial has discriminant $\Delta=-4|\vec q|^{2}=-4B^{2}$, and the congruence group with $|N(g)|=1$ acts effectively as $\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$. The particular series is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The general series does not replace it; the general statements are the ones that remain true for every $(A,\sigma)$ in the stated hypotheses, and the biquaternion article supplies the coordinate identities special to $\mathbb B$.

## Order of the Series

The core is the lead and six articles:

1. [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html)
2. [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html)
3. [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html)
4. [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html)
5. [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html)
6. [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html)

The thematic extensions are listed under the headings of `maths.md`; they develop the sector split, the signatures and orbits, the discriminant and potency classes, the carriers and annihilators, the transform, the squaring map and the symplectic form, and the instances.

## Limits

The theory is pure finite-dimensional algebra and its real analysis. It defines no physical model, no four-momentum, no mass shell, no energy, no time, no spacetime and no dynamics. "Material" is the name of the anti-fixed sector $A^{-}$, not of matter; "informational" is the name of $A^{+}$. The level sets of $N$ replace the mass shell, the congruence group replaces the Lorentz group, and the characteristic set replaces the dispersion relation only in the sense of the algebraic identifications stated in the articles. No state, positive cone, channel, measurement, entropy or probability is defined here.

The forms, the signatures, the strata, the congruence action and the analysis below are the finite-dimensional statements. In infinite dimension they fail or need new hypotheses, while the decomposition and the algebraic sector statements remain; the boundary is recorded in [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html) and the dimension-free statements in [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html).

## Summary

The object of Finite-Dimensional Material Theory is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its involution ${}^{*}$ and non-degenerate quadratic forms $N$ and $H$ on the underlying real vector space, with $H$ positive definite. The material sector is the anti-fixed space $A^{-}$; it is a Lie algebra for the commutator and not in general a subalgebra. Regularity is $N(x)\neq0$, radiality is the distinctness of the roots of the reduced polynomial (for a quadratic element, $\Delta=\tau^{2}-4\nu\neq0$), and the two conditions give the four strata $\Sigma_{ij}$. The null cone is $\{N=0\}\setminus\{0\}$; the congruence $C_g(x)=gx\sigma(g)$ preserves $N$ when $|N(g)|=1$ and the unitary subgroup preserves $H$; the wave operator of signature $(p,q)$ has symbol $N$ and characteristic set the dual null cone. The biquaternion series is the instance $A=\mathbb B$, $\sigma={}^{*}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $(A,{}^{*})$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with involution |
| $A^{+},A^{-}$ | informational and material sectors |
| $N,H$ | non-degenerate and positive definite quadratic forms on $A$ |
| $N^{-},H^{-}$ | their restrictions to $A^{-}$ |
| $[x,y],x\bullet y$ | commutator and symmetrised product |
| $p_x,\Delta(x)$ | reduced polynomial of $x$ and its discriminant |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four strata |
| $\mathcal N^{-}$ | the material N-null cone |
| $C_g$ | $x\mapsto gx\sigma(g)$ |
| $\Box_N$ | wave operator of signature $(p,q)$ |

## Further Reading

- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The parent lead.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free statements.
- [What Survives and What Fails in Infinite Dimension](what-survives-and-what-fails-in-infinite-dimension.html). The limits.
- [The Anti-Hermitian Part of an Algebra](the-anti-hermitian-part-of-an-algebra.html). The sector decomposition, the commutator Lie algebra and the closure table.
- [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html). Quadratic forms, polar forms and Sylvester inertia.
- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The discriminant of a minimal/characteristic polynomial and the spectral strata.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). The biquaternion instance of the present theory.
