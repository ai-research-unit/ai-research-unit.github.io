# __The Square Roots of Minus One in the Biquaternion Algebra__

## Introduction

This article computes the square roots of the central value $-1$ in the biquaternion algebra $\mathbb{B}$: the elements $\tilde{Ζ}\in\mathbb{B}$ with

$$
\tilde{Ζ}^2=-e_t .
$$

The multiplication is the plain product $\tilde Q_1\tilde Q_2$ of *The Plain Bilinear Product*, and that product is the one read throughout.

**The fibre reading.** The value $-1$ is the non-zero complex scalar $qe_t$ with $q=-1$. The fibre of the squaring map over $-e_t$ is therefore the scalar line fibre of *The Square Roots of a Nonzero Complex Scalar*: the two scalar roots $\pm i$ together with the pure solutions of $(\vec{\mathsf Z},\vec{\mathsf Z})=1$. The reduction below computes exactly this, and the result is that every non-scalar root is pure.

**The results.** The roots of $-1$ are the two **central scalars** $\pm i$; the **real-vector roots** $\vec u$ over the real vectors with $\vec u^2=-e_t$, a two-real-parameter family; and the **non-Hermitian roots** $\vec\zeta+i\vec\zeta'$ with $\vec\zeta'\neq0$ and the two real conditions

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=1,\qquad
\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0,
$$

a four-real-parameter family. There are no others. The roots of $-1$ are exactly the images $i\tilde{Ζ}$ of the roots of $+1$ under the central imaginary, and conversely.

**The companion articles.** The roots of $+1$ are classified in *The Square Roots of One in the Biquaternion Algebra*; the roots of $0$ are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*. The general fibre is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*, and the fibre over the scalar line is *The Square Roots of a Nonzero Complex Scalar*. The idempotents of the algebra are classified in *The Idempotents of the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, basis relations $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and a root is $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The quaternionic conjugation is ${}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$, and the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$.

The equations name a product, so the roots are relative to it. The general definition of the power, the square and the root of a central value is in *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

## The Reduction

**For $\tilde Q=-e_t$ the equations are $2\mathsf Z_t\vec{\mathsf Z}=0$ and $\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=-1$. The first forces $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$. The scalar case gives the two central scalars $\pm i$; the pure case gives the pure solutions of $(\vec{\mathsf Z},\vec{\mathsf Z})=1$.**

Assume $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ satisfies $\tilde{Ζ}^2=-e_t$. The square is

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z},
$$

so the equation $\tilde{Ζ}^2=-e_t$ is the pair

$$
2\mathsf Z_t\vec{\mathsf Z}=0,\qquad \mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=-1 .
$$

- **Scalar roots.** If $\vec{\mathsf Z}=0$, then $\mathsf Z_t^2=-1$, so $\tilde{Ζ}=\pm i$, the two central scalars.
- **Pure roots.** If $\mathsf Z_t=0$, then $\tilde{Ζ}=\vec{\mathsf Z}$ and $(\vec{\mathsf Z},\vec{\mathsf Z})=1$.

Since $\mathbb{C}$ is a field, the first equation gives exactly one of the two cases, and the two cases are disjoint and exhaustive.

## The Theorem

**Theorem (the roots of $-1$).** The solutions of $\tilde{Ζ}^2=-e_t$ are exactly:

1. the two central scalars $\pm i$;
2. the pure elements $\tilde{Ζ}=\vec{\mathsf Z}$ with $(\vec{\mathsf Z},\vec{\mathsf Z})=1$.

In real coordinates $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$, the pure roots are the solutions of the two real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,\qquad (\vec\zeta,\vec\zeta')=0,
$$

that is,

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=1,\qquad
\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0 .
$$

The pure family is a four-real-parameter family.

**Proof.** The reduction gives the scalar roots $\pm i$ and the equation $(\vec{\mathsf Z},\vec{\mathsf Z})=1$. For the real form, write $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$, so that

$$
(\vec{\mathsf Z},\vec{\mathsf Z})
=(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')+2i(\vec\zeta,\vec\zeta'),
$$

and separate real and imaginary parts; six real unknowns with two real equations give a four-real-parameter set. Non-emptiness is immediate: $\vec{\mathsf Z}=\vec e_x$ satisfies $(\vec e_x,\vec e_x)=1$. Conversely, each scalar root squares to $-e_t$ and each pure element of the family satisfies $\tilde{Ζ}^2=-(\vec{\mathsf Z},\vec{\mathsf Z})e_t=-e_t$, so all displayed elements are roots. ∎

## The Three Families

The pure equation $(\vec{\mathsf Z},\vec{\mathsf Z})=1$ with $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ reads

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,\qquad (\vec\zeta,\vec\zeta')=0 .
$$

It splits according to whether one of $\vec\zeta,\vec\zeta'$ vanishes.

| Case | Condition | Family | Real parameters |
|---|---|---|---|
| $\vec\zeta'=0$ | $(\vec\zeta,\vec\zeta)=1$ | real vectors $\vec\zeta$ with $\vec\zeta^2=-e_t$ | two |
| $\vec\zeta=0$ | $-(\vec\zeta',\vec\zeta')=1$ | empty (over the real vectors) | — |
| both non-zero | $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1$, $(\vec\zeta,\vec\zeta')=0$ | non-Hermitian roots | four |

The case $\vec\zeta'=0$ is the family $\vec u$ over the real vectors $\vec u$ with $\vec u^2=-e_t$, a two-real-parameter family (the unit sphere in the real vector space). The non-Hermitian family is written $-\vec\zeta'+i\vec\zeta$ in the notation of the roots of $+1$, with the sign of the first condition reversed; its elements have $\vec\zeta'\neq0$ (the imaginary coefficient is the one that is non-zero).

The table collects the roots.

| Equation | Solutions | Size | Relation to the roots of $+1$ |
|---|---|---|---|
| $\tilde{Ζ}^2=-e_t$ | $\pm i$; $\pm\vec u$ with $\vec u^2=-e_t$; $-\vec\zeta'+i\vec\zeta$ | two isolated, a two-parameter family, a four-parameter family | $i\{\text{the roots of }+1\}$ |

## The Bijection with the Roots of One

**Proposition (the central imaginary).** Multiplication by $i$ is a bijection from the roots of $+1$ onto the roots of $-1$, with inverse again multiplication by $i$ up to sign: $(i\tilde{Ζ})^2=-e_t$ when $\tilde{Ζ}^2=e_t$, and $\tilde{Ζ}\mapsto i\tilde{Ζ}$ maps the three families as follows:

$$
\pm e_t\longmapsto\pm i,\qquad
\pm i i\vec u=\mp\vec u,\qquad
\vec\zeta+i\vec\zeta'\longmapsto-\vec\zeta'+i\vec\zeta .
$$

**Proof.** Since $i$ is central, $(i\tilde{Ζ})^2=i^2\tilde{Ζ}^2=-\tilde{Ζ}^2=-e_t$ when $\tilde{Ζ}^2=e_t$. Since $i$ is invertible, the map is a bijection, and the inverse is $\tilde W\mapsto -i\tilde W$ (equivalently $i\tilde W$ up to sign), because $i(-i)=1$. The images of the three families are computed term by term: the trivial roots $\pm e_t$ go to $\pm i$; the purely imaginary roots $\pm i\vec u$ go to $\mp\vec u$; and the non-Hermitian roots go to $-\vec\zeta'+i\vec\zeta$. ∎

**The mechanism is not universal.** The argument needs a central scalar of square $-1$ that can be moved past the two slots of the product. In a sesquilinear product, where the second slot conjugates, scalar multiplication cannot flip the sign this way, and the roots of $-1$ are then read from the roots of $+1$ by no such map, or are absent altogether. The roots of $-1$ are quoted here and are used nowhere in this article.

## The Matrix Reading

**Proposition (the images of the roots).** Let $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ be the matrix model of $\mathbb{B}$. For a non-scalar root $\tilde W$ of $-1$,

$$
\operatorname{tr}\mathsf M_2(\tilde W)=0,\qquad \det\mathsf M_2(\tilde W)=1,\qquad \mathsf M_2(\tilde W)^2=-\mathrm I_2,
$$

and the eigenvalues of $\mathsf M_2(\tilde W)$ are $+i$ and $-i$. The two central roots $\pm i$ map to the scalar matrices $\pm i\mathrm I_2$.

**Proof.** A non-scalar root is pure, so its scalar part is $0$ and the trace is $0$. Its quaternionic norm is $N(\tilde W)=(\vec W,\vec W)=1$, which is the determinant. A $2\times2$ matrix with trace $0$ and determinant $1$ has characteristic polynomial $\lambda^2+1$, hence eigenvalues $\pm i$, and $\mathsf M_2(\tilde W)^2=-\mathrm I_2$ by Cayley--Hamilton. The scalar matrices $\pm i\mathrm I_2$ have trace $\pm2i$ and determinant $(\pm i)^2=-1$, hence eigenvalue $\pm i$ repeated; they satisfy $(\pm i\mathrm I_2)^2=-\mathrm I_2$. ∎

## Worked Examples

**The central roots.** $\tilde{Ζ}=\pm i$: indeed $i^2=-1$.

**A real-vector root.** $\tilde{Ζ}=\vec e_x$: indeed $\vec e_x^2=-e_t$, and $(\vec e_x,\vec e_x)=1$; more generally every real unit vector $\vec u$ is a root of $-1$.

**A genuine complex root.** $\tilde{Ζ}=\sqrt2\,\vec e_x+i\vec e_y$: then

$$
(\tilde{Ζ},\tilde{Ζ})=(\sqrt2)^2+i^2(1)^2=2-1=1,
$$

so $\tilde{Ζ}^2=-(\tilde{Ζ},\tilde{Ζ})e_t=-e_t$. It is neither scalar nor purely imaginary.

## Summary

The roots of $-1$ in $\mathbb{B}$ are:

1. the two central scalars $\pm i$;
2. the real vectors $\vec u$ with $\vec u^2=-e_t$, a two-real-parameter family;
3. the non-Hermitian roots $\vec\zeta+i\vec\zeta'$ with $\vec\zeta'\neq0$ and the two real conditions $(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1$, $(\vec\zeta,\vec\zeta')=0$, a four-real-parameter family.

All non-scalar roots are pure. The map $\tilde{Ζ}\mapsto i\tilde{Ζ}$ is a bijection from the roots of $+1$ onto the roots of $-1$, and it transfers the three families of $+1$ into the three families above. The roots of $-1$ are the scalar roots plus the pure solutions of $(\vec{\mathsf Z},\vec{\mathsf Z})=1$ in the fibre over the scalar line $q=-1$.

Unlike the roots of $+1$, the non-trivial roots of $-1$ do not correspond to idempotents under a halving map: if $\tilde{Ζ}^2=-e_t$, then $\bigl(\tfrac12(e_t+\tilde{Ζ})\bigr)^2=\tfrac12\tilde{Ζ}$, not $\tfrac12(e_t+\tilde{Ζ})$. The affine map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ is specific to the roots of $+1$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | The central scalar imaginary, $i^2=-1$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A root of $-1$, $\tilde{Ζ}^2=-e_t$ |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | Its vector part, with $\vec\zeta,\vec\zeta'$ real pure |
| $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$ | Quaternionic norm and vector square |
| $\mathsf M_2(\tilde Q)$ | The $2\times2$ matrix model |

## Further Reading

- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for the roots of $+e_t$ and the halving map.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotent cone.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the general scalar line fibre of which $q=-1$ is one value.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
