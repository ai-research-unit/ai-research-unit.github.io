# __The Absence of a Thermal Circle: Signature and Positive Cone__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

This article states the obstruction to a thermal circle on the material sector in the correct order. The primary chain is algebraic: the positive cone of the algebra lies in the informational sector and meets the material sector only at $0$; hence there is no positive cone on $A^{-}$, no state, no KMS condition, no imaginary-time circle and no discrete Matsubara ladder. In the biquaternion instance the norm on the material sector is indefinite of signature $(3,1)$, which independently forbids a positive-definite order there; but the signature is a biquaternion-specific strengthening, not the general reason. In the quaternion algebra the material sector has a positive-definite norm and still has no positive cone, so the primary obstruction cannot be the signature alone.

**Conventions.** $(A,\sigma)$ is a finite-dimensional complex algebra with involution, $A^{\pm}$ its sectors, and
$$
C_{+}=\left\{\sum_{j}a_j\sigma(a_j):a_j\in A\right\}\subseteq A^{+}
$$
the positive cone of sums of $\sigma$-squares. $N$ is the algebra norm and $H$ the positive-definite Hermitian form. In the biquaternion algebra $A=\mathbb B$ and $A^{-}=\mathbb B_{\Phi}=\{iq'_te_t+\vec q\}$, $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$. No state, Gibbs weight or entropy is constructed.

## The Chain in Its Correct Order

The obstruction has five steps, in this order:

1. **The positive cone is informational.** $C_{+}\subseteq A^{+}$, and $C_{+}\cap A^{-}=\{0\}$.
2. **No positive cone on the material sector.** A cone of squares in $A^{-}$ would have to lie in $A^{+}\cap A^{-}=\{0\}$; hence $A^{-}$ carries no positive cone and no order unit.
3. **No state on the material sector.** A state is a positive normalized linear functional; without a positive cone there is no positivity and no state.
4. **No KMS condition in the material sector.** The KMS condition is an analytic condition on a state; without a state there is no modular flow and no KMS strip.
5. **No thermal circle and no Matsubara ladder.** The circle of circumference $\beta$ and the frequencies $\omega_n=2\pi n/\beta$ are consequences of the KMS/Gibbs structure.

Steps 4 and 5 are conditional on the positive-cone theory; they are not independent failures. The non-compactness of the hyperbolic orbit and the absence of a real period are corollaries of the same structure (and, in the biquaternion case, of the indefinite signature), not separate obstructions.

**Proposition (the cone is informational).** For every $a\in A$, $a\sigma(a)\in A^{+}$. Hence $C_{+}\subseteq A^{+}$ and
$$
C_{+}\cap A^{-}=\{0\}.
$$

*Proof.* Since $\sigma$ is an anti-automorphism with $\sigma^{2}=\mathrm{id}$,
$$
\sigma\bigl(a\sigma(a)\bigr)=\sigma(\sigma(a))\sigma(a)=a\sigma(a),
$$
so $a\sigma(a)$ is fixed. A sum of fixed elements is fixed, hence lies in $A^{+}$. If $x\in C_{+}\cap A^{-}$, then $x\in A^{+}$ and $\sigma(x)=-x$, so $x=-x$ and $x=0$. $\square$

**Proposition (squares of material elements point into the negative cone).** For $x\in A^{-}$,
$$
x^{2}=-x\sigma(x)\in -C_{+},
$$
and $x$ has no non-zero idempotent: if $x^{2}=x$ then $x=0$.

*Proof.* Since $\sigma(x)=-x$, we have $x\sigma(x)=x(-x)=-x^{2}$, hence $x^{2}=-x\sigma(x)$. For an idempotent $x\in A^{-}$, $x=x^{2}=-x\sigma(x)\in -C_{+}$ while also $x\in A^{-}$; more directly, $\sigma(x^{2})=\sigma(x)^{2}=x^{2}=x$, so $x\in A^{+}$, and $x\in A^{+}\cap A^{-}=\{0\}$. $\square$

The cone $C_{+}$ is not merely absent from $A^{-}$: the product structure sends material squares into the negative of the informational cone. This is why $A^{-}$ cannot be given the order of the informational theory.

## The Biquaternion Signature

In the biquaternion instance the norm restricted to the material slice is
$$
N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}.
$$
The basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$ is orthogonal for $N$ with
$$
N(ie_t)=-1,\qquad N(\vec e_x)=N(\vec e_y)=N(\vec e_z)=+1,
$$
so the signature is $(3,1)$. The null cone $N=0$ is non-trivial: it consists of the null rays $q'_t=\pm\lvert\vec q\rvert$, and the scaled idempotents live there. There is no positive-definite quadratic form proportional to $N$ on $\mathbb B_{\Phi}$, and no order unit.

This signature is a **biquaternion-specific** fact. It reinforces the general obstruction and explains the Lorentzian geometry of the congruence orbits, but it is not the general reason for the absence of a cone:

- In the quaternion algebra $\mathbb H$ with quaternion conjugation, $A^{-}=\operatorname{Im}\mathbb H$ has the positive-definite norm $\lvert\vec q\rvert^{2}$, and still $C_{+}\cap A^{-}=\{0\}$: the positive cone is $\mathbb R_{\ge0}$ in $A^{+}=\mathbb R$. So positive-definite signature alone does not produce a positive cone on $A^{-}$.
- In a general complex $\mathrm{C}^{*}$-algebra the material sector is compact and skew-Hermitian, but the positive cone remains in $A^{+}$; the absence of a cone on $A^{-}$ is the sector statement, not a signature statement.

The correct order is therefore: **sector membership of the cone** $\to$ no cone on $A^{-}$ $\to$ no state on $A^{-}$ $\to$ no KMS on $A^{-}$ $\to$ no thermal circle; and, in the biquaternion instance, the indefinite signature is an additional structural confirmation of the same absence.

## What a Thermal Circle Would Require

A thermal circle of circumference $\beta$ on the informational sector requires both:

1. a **positive cone and a state**, to form the Gibbs weight $\rho_\beta=e^{-\beta H}/Z$ and the modular flow;
2. a **compact imaginary-time direction**, to identify the modular parameter modulo $\beta$ and to quantize the Matsubara frequencies.

On the material sector neither is available. The hyperbolic congruence is non-compact and has no period; the internal elliptic rotations are periodic in their real flow angle, but they have no state, no KMS condition and no imaginary-time identification. A periodic internal rotation is not a thermal circle: its period is an angle in $\mathfrak u(2)$, not an inverse temperature $\beta$, and it does not produce a discrete Matsubara ladder.

## The Internal Rotations Are Not Thermal Circles

In the biquaternion algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is a compact Lie algebra; every internal one-parameter subgroup has compact closure, and a single-frequency rotation is periodic. It is important not to read this as a thermal circle:

- the internal generator is anti-Hermitian, $X\in A^{-}_{\mathrm{tr}}$, while the boost generator is Hermitian, $H\in A^{+}_{\mathrm{tr}}$; the compact flow is the rotation class, not the hyperbolic class;
- the internal period is a rotation angle, not an inverse temperature;
- there is no positive cone, no state, no KMS condition and no Gibbs weight on $\mathbb B_{\Phi}$.

The periodic internal flow and the absent thermal circle are compatible: compactness of the internal Lie algebra says nothing about positivity or states.

## Boundary

No state, positive cone, Gibbs state, partition function or entropy is defined on the material sector. The word "circle" appears only in the negation. The signature $(3,1)$ and the absence of a positive cone are structural facts about the algebra, not a thermal phase.

## Summary

The positive cone $C_{+}$ lies in the informational sector $A^{+}$ and meets $A^{-}$ only at $0$; material squares lie in $-C_{+}$; there are no non-zero idempotents in $A^{-}$. Hence $A^{-}$ has no positive cone, no state, no KMS condition, no thermal circle and no discrete Matsubara ladder. In the biquaternion instance $N$ on $\mathbb B_{\Phi}$ has signature $(3,1)$ and no positive-definite order, which reinforces the absence but is not the general reason: the quaternion material sector has positive-definite norm and still no positive cone. Internal elliptic rotations are periodic in real time but are not thermal circles.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $C_{+}$ | positive cone of sums $a\sigma(a)$ in $A^{+}$ |
| $C_{+}\cap A^{-}=\{0\}$ | the primary obstruction: no cone on the material sector |
| $N=-q_t'^{2}+\lvert\vec q\rvert^{2}$ | biquaternion material norm, signature $(3,1)$ |
| $x^{2}=-x\sigma(x)\in -C_{+}$ | material squares point into the negative cone |
| $\beta$ | inverse temperature of the informational thermal circle, absent on $A^{-}$ |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The sector decomposition and the positivity statements.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The cone $C_{+}$ and its properties.
- [The Idempotents of the Informational Sector and the Material N-Null Cone](the-idempotents-of-the-informational-sector-and-the-material-n-null-cone.html). Idempotents and the material null cone.
- [The Internal Lie Algebra of the Material Sector Is Compact](the-internal-lie-algebra-of-the-material-sector-is-compact.html). Internal compact rotations.
- [KMS-type Analytic Identities without Positivity](kms-type-analytic-identities-without-positivity.html). What survives of the analytic identity without a cone.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). The biquaternion instance.
