# __The Congruence Group and Its Four Classes of One-Parameter Subgroups__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

The congruence $C_g(x)=gx\sigma(g)$ preserves the material sector and multiplies the norm by $|N(g)|^2$. The preserving subgroup is the ambient norm-preserving group. This article identifies it, its Lie algebra and the four classes of one-parameter subgroups acting on the material sector.

## The preserving group

Assume $N$ is multiplicative and $\sigma$-invariant. Then
$$
N(C_g x)=N(g)N(x)N(\sigma(g))=|N(g)|^2N(x).
$$
Hence
$$
G_N=\{g\in A^\times:|N(g)|=1\}.
$$
In the biquaternion instance $G_N=\{g\in\mathbb B^\times:|N(g)|=1\}$; modulo the central phase kernel the effective group is the Lorentz group (projective $\mathrm{PSL}(2,\mathbb C)$, matrix image $\mathrm{SL}(2,\mathbb C)$). Its Lie algebra is the traceless part of $\mathbb B$,
$$
\mathfrak{sl}(2,\mathbb C)_{\mathbb R}
=\underbrace{A^-_{\mathrm{tr}}}_{\text{rotations }\mathfrak{su}(2)}
\oplus\underbrace{A^+_{\mathrm{tr}}}_{\text{boosts }i\mathfrak{su}(2)}.
$$

## Signature convention

On the material slice
$$
N(\tilde Q)=-q_t'^2+|\vec q|^2,\qquad \text{inertia }(3,1).
$$
The negative direction is the imaginary scalar line $i\mathbb R e_t$. A material element is timelike when $N<0$, spacelike when $N>0$ and null when $N=0$. The rotation generators are spacelike; the boost generators are timelike. The distinction between the material internal Lie algebra $A^-\cong\mathfrak u(2)$ and the congruence Lie algebra $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}$ is essential: the boost lies in $A^+_{\mathrm{tr}}$, not in $A^-$.

## The four classes

Let $X$ be a non-zero generator of the congruence Lie algebra acting on $A^-$. Up to conjugacy:

1. **Elliptic.** $X$ is conjugate to an anti-Hermitian traceless element (a rotation). $e^{tX}$ is periodic and its real orbits on the material sector are compact.
2. **Hyperbolic.** $X$ is conjugate to a Hermitian traceless element $i\vec u$ (a boost). $e^{tX}$ is non-compact; the real orbit is a hyperbola and the generator is timelike.
3. **Parabolic.** $X\neq0$ and $X^2=0$ (null). $e^{tX}$ is a null translation (unipotent).
4. **Loxodromic.** A generic element with rotation and boost parts not aligned. $e^{tX}$ has both a rotational and a hyperbolic factor.

The phrase "the generic material flow is hyperbolic" is therefore not correct. The pure hyperbolic class is the boost class; the pure elliptic class is the rotation class; a generic non-aligned congruence generator is loxodromic. There is no internal hyperbolic flow at all: the internal Lie algebra is $\mathfrak u(2)$.

## Boundary

No state, no positive cone, no Gibbs state and no entropy is defined here. The word "congruence" is used in its algebraic sense; "modular" is used only as the algebraic cousin and no Tomita--Takesaki flow on $\mathbb B$ is assumed.
