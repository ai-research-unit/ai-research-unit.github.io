# __The Square Roots of a Nonzero Complex Scalar__

## Introduction

This article computes the fibre of the squaring map over a **non-zero complex scalar** $\tilde Q=qe_t$ with $q\in\mathbb{C}^{\times}$. The scalar line $\vec Q=0$ is the exceptional locus of the fibre classification: the non-scalar reduction divides by $\vec Q$ and does not apply, the fibre has positive real dimension, and the roots do not all lie in the stratum of the radicand.

The scalar $qe_t$ with $q\neq0$ lies in the **scalar part** $\Sigma_{10}^{\mathrm s}$ of the regular non-radial stratum, because $N=q^2\neq0$ and $B^2=0$.

**The result.** The fibre is the union of two pieces:

1. the two **scalar roots** $\pm\sqrt{q}\,e_t$;
2. the **four-real-parameter family** of pure roots $\tilde{Ζ}=\vec{\mathsf Z}$ with
$$
(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2=-q,
$$
equivalently the pair of real equations
$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-\operatorname{Re}q,\qquad
(\vec\zeta,\vec\zeta')=-\tfrac12\operatorname{Im}q
$$
for $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$.

The family is non-empty for every $q\neq0$; for instance $\vec{\mathsf Z}=\sqrt{-q}\,\vec e_x$.

**The stratum split.** The scalar roots $\pm\sqrt q\,e_t$ lie in $\Sigma_{10}^{\mathrm s}$. A pure root $\tilde{Ζ}=\vec{\mathsf Z}$ has $N(\tilde{Ζ})=B^2(\tilde{Ζ})=(\vec{\mathsf Z},\vec{\mathsf Z})=-q\neq0$, so it lies in $\Sigma_{11}$. The fibre therefore mixes the two strata $\Sigma_{10}^{\mathrm s}$ and $\Sigma_{11}$, the only place in the classification where a root leaves the stratum of its square.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$; $\tilde Q=Q_te_t+\vec Q$, $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$, $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$.

## The Reduction on the Scalar Line

**For $\tilde Q=qe_t$ the vector equation is $2\mathsf Z_t\vec{\mathsf Z}=0$, which forces $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$; the two cases are disjoint and exhaustive, and they give the scalar roots and the pure roots.**

Assume $\vec Q=0$ and $Q_t=q$. The two equations $\tilde{Ζ}^2=\tilde Q$ are

$$
2\mathsf Z_t\vec{\mathsf Z}=0,\qquad \mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=q .
$$

Since $\mathbb{C}$ is a field, the first equation holds exactly when $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$.

- If $\vec{\mathsf Z}=0$, then $\tilde{Ζ}=\mathsf Z_te_t$ is a complex scalar and the second equation is $\mathsf Z_t^2=q$, giving $\mathsf Z_t=\pm\sqrt q$ and the **two scalar roots**.
- If $\mathsf Z_t=0$, then $\tilde{Ζ}=\vec{\mathsf Z}$ is pure and the second equation is $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$, giving the **pure family**.

So every root of $qe_t$ is of one of the two types, and the two types are disjoint.

## The Theorem

**Theorem (the fibre over a non-zero complex scalar).** Let $q\in\mathbb{C}^{\times}$. The square roots of $\tilde Q=qe_t$ are exactly

$$
\tilde{Ζ}=\pm\sqrt q\,e_t
$$

and the pure biquaternions $\tilde{Ζ}=\vec{\mathsf Z}$ with $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$. The pure family is a four-real-parameter family and is non-empty.

**Proof.** The reduction above shows the two cases and their equations; it remains to count the pure family and check non-emptiness.

Write $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$. Then

$$
(\vec{\mathsf Z},\vec{\mathsf Z})
=(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')+2i(\vec\zeta,\vec\zeta'),
$$

so the complex equation $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$ is the pair of real equations

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=-\operatorname{Re}q,\qquad
(\vec\zeta,\vec\zeta')=-\tfrac12\operatorname{Im}q .
$$

Six real unknowns with two real equations give a four-real-parameter set. For $q\neq0$, $\vec{\mathsf Z}=\sqrt{-q}\,\vec e_x$ satisfies $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2=-q$, so the family is non-empty. Conversely, each scalar root squares to $q e_t$ and each pure element of the family satisfies $\tilde{Ζ}^2=-(\vec{\mathsf Z},\vec{\mathsf Z})e_t=qe_t$, so all displayed elements are roots. ∎

**Proposition (the scalar roots and the pure roots lie in different strata).** For $q\neq0$:

- $\pm\sqrt q\,e_t\in\Sigma_{10}^{\mathrm s}$;
- every pure root $\tilde{Ζ}=\vec{\mathsf Z}$ with $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$ lies in $\Sigma_{11}$.

**Proof.** For a scalar root $r\,e_t$ with $r=\pm\sqrt q$, $N=r^2=q\neq0$ and $B^2=0$, so it is regular and non-radial and scalar: it lies in $\Sigma_{10}^{\mathrm s}$. For a pure root, $N=B^2=(\vec{\mathsf Z},\vec{\mathsf Z})=-q\neq0$, so it is regular and radial: it lies in $\Sigma_{11}$. ∎

## Why the Scalar Line Is Exceptional

Three properties separate the scalar line from the non-scalar strata:

1. **The reduction fails.** The elimination $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$ divides by $\vec Q$, which is zero here; the vector equation factorises instead of fixing $\mathsf Z_t$.
2. **The fibre is positive-dimensional.** The scalar roots are two points, but the pure roots form a four-real-parameter family. The non-scalar fibres are finite.
3. **The fibre leaves the stratum.** The square root of a scalar $qe_t$ does not have to be a scalar: the pure roots are regular radial, while the radicand is regular non-radial.

The two special non-zero scalars $q=+1$ and $q=-1$ are the central values treated in *The Square Roots of One in the Biquaternion Algebra* and *The Square Roots of Minus One in the Biquaternion Algebra*; the value $q=0$ is *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

## Worked Examples

**A complex coefficient.** For $\tilde Q=-1+i$ the scalar line applies with $q=-1+i$. The scalar roots are $\pm\sqrt{-1+i}\,e_t$; since

$$
\sqrt{-1+i}=\sqrt{\frac{\sqrt2-1}{2}}+i\sqrt{\frac{\sqrt2+1}{2}},
$$

the isolated roots are

$$
\tilde{Ζ}=\pm\Bigl(\sqrt{\tfrac{\sqrt2-1}{2}}+i\sqrt{\tfrac{\sqrt2+1}{2}}\Bigr)e_t.
$$

The pure family is $(\vec{\mathsf Z},\vec{\mathsf Z})=1-i$, that is

$$
(\vec\zeta,\vec\zeta)-(\vec\zeta',\vec\zeta')=1,\qquad
(\vec\zeta,\vec\zeta')=\tfrac12 .
$$

Squaring a displayed scalar root gives $-1+i$.

**A real scalar.** For $\tilde Q=2e_t$ the scalar roots are $\pm\sqrt2\,e_t$, and the pure family is $(\vec{\mathsf Z},\vec{\mathsf Z})=-2$, which contains $\vec{\mathsf Z}=\sqrt2\,\vec e_x$; indeed $(\sqrt2\,\vec e_x)^2=-2e_t$, so both pieces square to $2e_t$.

## Summary

For $q\in\mathbb{C}^{\times}$ the fibre of $\tilde Q=qe_t$ under the squaring map is

$$
S^{-1}(qe_t)=\{\pm\sqrt q\,e_t\}\ \cup\ \{\vec{\mathsf Z}:(\vec{\mathsf Z},\vec{\mathsf Z})=-q\}.
$$

- The scalar roots are two points in $\Sigma_{10}^{\mathrm s}$.
- The pure roots form a four-real-parameter family contained in $\Sigma_{11}$.
- The scalar line is the single locus where the roots of an element do not lie in its stratum, and the single locus where the fibre is positive-dimensional.
- At $q=0$ the same description gives the scalar root $0$ and the four-parameter pure null cone, that is the whole cone $\Sigma_{00}$; this is the roots-of-zero article.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=qe_t$ | Non-zero complex scalar radicand |
| $q\in\mathbb{C}^{\times}$ | The scalar coefficient |
| $\pm\sqrt q\,e_t$ | The two scalar square roots |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | A pure square root, with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$ |
| $(\vec{\mathsf Z},\vec{\mathsf Z})=\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2$ | The complex square of the vector part |
| $\Sigma_{10}^{\mathrm s}$ | The scalar part of the regular non-radial stratum |
| $\Sigma_{11}$ | The regular radial stratum |

## Further Reading

- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the scalar-line table and the comparison with the non-scalar fibres.
- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for $q=+1$.
- [The Square Roots of Minus One in the Biquaternion Algebra](the-square-roots-of-minus-one-in-the-biquaternion-algebra.html), for $q=-1$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for $q=0$.
- [The Two Quadratics of the Squaring Map of the Biquaternion Algebra](the-two-quadratics-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and the duality with the characteristic quadratic.
