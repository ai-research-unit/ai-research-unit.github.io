# __The Material Sector of a Finite-Dimensional Informational Theory__

## Introduction

This article derives the material sector $A^{-}$ from the standing hypotheses of the finite-dimensional wing of [Informational Theory](finite-dimensional-informational-theory-states-channels-and-entropy.html). It is the first article of the Finite-Dimensional Theory wing of [Material Theory](material-theory-general-and-finite-dimensional.html) and the finite-dimensional companion of [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html) and [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html). The lead of the wing is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Standing hypotheses.** $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution; by the finite-dimensional Wedderburn–Artin theorem $A\cong\bigoplus_i M_{n_i}(\mathbb C)$. The involution is the conjugate transpose on each block. The **informational sector** is $A^{+}=\{a:a^{*}=a\}$, the **positive cone** is $C_+=\{\sum_j a_j^{*}a_j\}\subseteq A^{+}$, the order unit is $1$, and $\tau:A\to\mathbb C$ is the canonical positive trace, $\tau(ab)=\tau(ba)$, $\tau(a^{*}a)>0$ for $a\neq0$. A **state** is $\rho\in A^{+}$ with $\tau(\rho)=1$.

## The Decomposition

**Definition.** The **material sector** of $A$ is the anti-fixed space
$$
A^{-}=\{a\in A:a^{*}=-a\}.
$$

**Proposition (eigenspace decomposition).** $A=A^{+}\oplus A^{-}$ and $a=\tfrac12(a+a^{*})+\tfrac12(a-a^{*})$.

*Proof.* The involution is conjugate-linear of order two; the displayed formula is the projection onto the fixed and anti-fixed real subspaces; an element in both satisfies $a=-a$, so $a=0$. $\square$

The decomposition is real-linear because the involution is conjugate-linear. It also holds in every dimension (see the general wing).

## No Idempotents, No Positivity, No Order Unit

**Proposition.** There is no nonzero idempotent in $A^{-}$.

*Proof.* If $e\in A^{-}$ and $e^{2}=e$, then applying ${}^{*}$ to $e^{2}=e$ gives $(e^{*})^{2}=e^{*}$, that is $(-e)^{2}=-e$; since $(-e)^{2}=e^{2}=e$, we get $e=-e$ and $e=0$. $\square$

**Proposition.** $A^{-}\cap C_+=\{0\}$. For $x\in A^{-}$, $x^{2}=-x^{*}x\in -C_+$; a nonzero $x\in A^{-}$ is not positive and is not an order unit.

*Proof.* $C_+\subseteq A^{+}$, so $C_+\cap A^{-}=A^{+}\cap A^{-}=\{0\}$. For $x\in A^{-}$, $x^{*}=-x$ and $x^{*}x=-x^{2}\in C_+$, so $x^{2}=-x^{*}x\in -C_+$. $\square$

## The Products

**Proposition (closure table).** For $x,y\in A$,
$$
[A^{-},A^{-}]\subseteq A^{-},\quad
[A^{+},A^{+}]\subseteq A^{-},\quad
[A^{+},A^{-}]\subseteq A^{+},
$$
and
$$
A^{-}\bullet A^{-}\subseteq A^{+},\quad
A^{+}\bullet A^{+}\subseteq A^{+},\quad
A^{+}\bullet A^{-}\subseteq A^{-},
$$
where $x\bullet y=\tfrac12(xy+yx)$.

*Proof.* The involution is an anti-automorphism: $(xy)^{*}=y^{*}x^{*}$. Multiplying the sign patterns gives the six inclusions. $\square$

Thus $A^{-}$ is a real Lie algebra under the commutator and not an associative algebra; $A^{+}$ is a Jordan algebra under the symmetrized product.

## The Exchange and the Borrowed Spectrum

**Proposition (exchange).** Multiplication by the scalar $i$ bijects $A^{+}$ and $A^{-}$: $iA^{+}=A^{-}$ and $iA^{-}=A^{+}$.

*Proof.* $(ih)^{*}=-ih$ for $h\in A^{+}$ and $(ix)^{*}=ix$ for $x\in A^{-}$. $\square$

**Proposition (borrowed spectrum).** Every $x\in A^{-}$ is $x=ih$ with $h=-ix\in A^{+}$; every Hermitian $h$ gives $ih\in A^{-}$. The spectrum of $x$ lies in $i\mathbb R$; if $h=\sum_k\lambda_k e_k$ with $\lambda_k\in\mathbb R$ and $e_k\in A^{+}$ pairwise orthogonal projections (the finite spectral resolution of $h$), then $x=i\sum_k\lambda_k e_k$. The spectral projections of $x$ lie in $A^{+}$, not in $A^{-}$.

*Proof.* $h=-ix$ is Hermitian when $x$ is anti-Hermitian; the spectral theorem in the finite-dimensional $\mathrm{C}^{*}$-algebra gives the resolution of $h$ in $A^{+}$; multiplying by $i$ gives $x$. $\square$

## What the Material Sector Inherits

From $A$ the material sector inherits: the underlying real vector space of dimension $\dim_{\mathbb C}A$; the restrictions $\tau^{-}$, $N^{-}$, $H^{-}$ of the trace, the algebra norm and the positive definite form; the congruence action $x\mapsto gxg^{*}$ for $g\in A^{\times}$; the commutator Lie algebra; the squaring map $A^{-}\to -C_+\subseteq A^{+}$; the zero divisors, annihilators and carriers; and the analysis on the real vector space $A^{-}$. These are developed in the wing articles on the forms [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html), the strata [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html), the congruence [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html) and the analysis [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html).

## What Does Not Transfer

The material sector does not inherit: the positive cone (except $0$), an order, an order unit, nonzero idempotents, states as trace-one positive elements, the entropy, the relative entropy, channels, measurements, pure states as rank-one projections. These are the content of the informational sector $A^{+}$ and of [Informational Theory](finite-dimensional-informational-theory-states-channels-and-entropy.html). No state, channel, measurement or entropy is defined on $A^{-}$.

## The Real-Type Case

For a finite-dimensional real $\mathrm{C}^{*}$-algebra with blocks $M_n(\mathbb R)$, $M_n(\mathbb C)$ as a real algebra, or $M_n(\mathbb H)$ and a positive real-linear involution, the decomposition, the no-idempotent statement, the commutator statement and the no-positive-element statement hold. There is no scalar exchange inside $A$; it requires the complexification. The minimal real-type example with a nontrivial sector is $M_2(\mathbb R)$ with the transpose, $A^{+}=\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$ and $A^{-}=\mathfrak{so}(2)$.

## The Instance Pointers

The instances are [The Quaternion Material Sector](the-quaternion-material-sector.html), [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html), [The Biquaternion Material Sector](the-biquaternion-material-sector.html), [The Split-Biquaternion Material Sector](the-split-biquaternion-material-sector.html) and [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html). The biquaternion instance is $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$, $A^{+}=\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$, $A^{-}=\mathbb B_\Phi\cong\mathfrak u(2)$; its series is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## Limits

No physics: no matter, energy, momentum, mass shell, spacetime or dynamics. No state, positive cone, channel, measurement, entropy or probability is defined on $A^{-}$. The derivation is one-way: the material sector is the complement of the informational sector, and its thinness relative to $A^{+}$ is a theorem about the pair $(A^{+},A^{-})$, not an omission of the exposition.

## Summary

From a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its informational sector $A^{+}$, trace $\tau$ and positive cone $C_+$, the material sector is $A^{-}=\{a:a^{*}=-a\}$. It has the decomposition $A=A^{+}\oplus A^{-}$, no nonzero idempotent, no positive element, no order unit, a commutator Lie algebra, the symmetrized product landing in $A^{+}$, the exchange $iA^{+}=A^{-}$, and a spectrum borrowed from the projections of $A^{+}$ ($x=ih$ with $h=-ix\in A^{+}$). It inherits the trace, the forms and the congruence action; it inherits none of the positive informational objects.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra |
| $A^{+},A^{-}$ | informational and material sectors |
| $C_+$ | positive cone of $A^{+}$ |
| $\tau$ | canonical positive trace |
| $\tau^{-},N^{-},H^{-}$ | restrictions to $A^{-}$ |
| $x\bullet y$ | symmetrized product $\tfrac12(xy+yx)$ |

## Further Reading

- [Material Theory: The General and the Finite-Dimensional Cases](material-theory-general-and-finite-dimensional.html). The parent lead.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The dimension-free statements.
- [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The finite-dimensional wing lead.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The informational sector.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The structural requirements and the minimal cases.
- [The Material Sector of a C*-Algebra](the-material-sector-of-a-c-star-algebra.html). The infinite-dimensional case.
