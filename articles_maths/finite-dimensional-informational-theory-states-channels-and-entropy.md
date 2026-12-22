# __Finite-Dimensional Informational Theory: States, Channels and Entropy__

## Introduction

This is the lead of the finite-dimensional wing of **Informational Theory**. It fixes the objects that every article of the wing uses: a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$, its informational sector $A^{+}$, the canonical positive trace $\tau$, the positive cone, the states, the entropy and the relative entropy. The general-classical wing is [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html); the definition of the sector is [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The structural requirements for a finite-dimensional algebra to carry this wing, and the minimal cases $M_2(\mathbb C)$ and $M_2(\mathbb R)$, are in [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html).

**Standing hypotheses.** $A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution. By the finite-dimensional Wedderburn–Artin theorem
$$
A\cong\bigoplus_i M_{n_i}(\mathbb C).
$$
The involution is the conjugate transpose on each block. The **informational sector** is $A^{+}=\{a:a^{*}=a\}$, the **positive cone** is $C_+=\{\sum_j a_j^{*}a_j\}\subset A^{+}$, and the **order unit** is $1$. Fix the canonical positive trace
$$
\tau:A\to\mathbb C,\qquad \tau(ab)=\tau(ba),\quad \tau(a^{*}a)>0\ \text{for } a\ne0,
$$
real-valued on $A^{+}$. A **state** is $\rho\in A^{+}$ with $\tau(\rho)=1$. In the matrix instances $\tau$ is the matrix trace; in the biquaternion instance $\tau=2\,\mathrm{Sc}$. The quantum layer is present exactly when $A$ contains a block $M_n(\mathbb C)$ with $n\ge2$; the commutative case is the classical wing. Real-type variants use a real $\mathrm{C}^{*}$-algebra with blocks $M_n(\mathbb R)$, $M_n(\mathbb C)$ as a real algebra, or $M_n(\mathbb H)$.

**Conventions.**

| Item | Convention |
|---|---|
| Entropy base | Nats in this wing; bits are $S/\ln2$; every display names the base when it is not the article's default |
| State | Positive element $\rho\in A^{+}$ with $\tau(\rho)=1$ |
| Trace | Canonical positive trace $\tau$; $\tau=\operatorname{tr}$ in the matrix instances; $\tau=2\,\mathrm{Sc}$ in the biquaternion instance |
| Channel | Completely positive trace-preserving map $\mathcal E$ between finite-dimensional $\mathrm{C}^{*}$-algebras |
| Relative entropy | Umegaki form $D(\rho\|\sigma)=\tau\bigl(\rho(\log\rho-\log\sigma)\bigr)$ |
| Informational sector | $A^{+}$, the fixed space of the involution |
| Tensor product | Over $\mathbb C$ in the complex case; over $\mathbb R$ in the real-type variants |

## States and the Positive Cone

**Definition.** The **positive cone** of $A^{+}$ is $C_+=\{\sum_j a_j^{*}a_j:a_j\in A\}$. It is a pointed closed convex cone with $1$ as order unit; in the matrix block, $C_+$ is the positive semidefinite cone. A **state** is $\rho\in C_+$ with $\tau(\rho)=1$.

**Proposition (spectral form).** Every state has a spectral resolution
$$
\rho=\sum_{k} p_k e_k,
$$
with $p_k\ge0$, the $e_k$ mutually orthogonal projections with $\sum_k e_k=1$, and $\tau(\rho)=1$.

*Proof.* $A^{+}$ is a finite-dimensional Euclidean Jordan algebra; the spectral theorem in the finite-dimensional Jordan algebra gives the orthogonal decomposition in the idempotents. The coefficients are nonnegative because $\rho\ge0$. $\square$

**Definition.** A state is **pure** when it is an extreme point of the state set; equivalently, in a matrix block, when $\rho$ is a rank-one projection with $\tau(\rho)=1$. The **purity** of a state is $\tau(\rho^{2})$.

**Proposition (extremal states).** Every extremal state of $A$ is a minimal projection in a block, normalised by $\tau$; conversely every normalised minimal projection is extremal.

*Proof.* The state space is the convex hull of the normalised minimal projections, since $A^{+}$ is spanned by its projections and each block is simple. A state that is not a single minimal projection is a nontrivial convex combination. $\square$

## Entropy and Relative Entropy

**Definition.** The **von Neumann entropy** of a state $\rho$ is
$$
S(\rho)=-\tau(\rho\log\rho),
$$
with $0\log0=0$. The **Umegaki relative entropy** of states $\rho,\sigma$ with $S(\rho),S(\sigma)$ finite is
$$
D(\rho\|\sigma)=\tau\bigl(\rho(\log\rho-\log\sigma)\bigr).
$$

**Theorem (nonnegativity).** $D(\rho\|\sigma)\ge0$, with equality if and only if $\rho=\sigma$.

*Proof.* Apply Klein's inequality for the trace in each matrix block; the sum over blocks gives the result. $\square$

**Theorem (data processing).** Let $\mathcal E:A\to B$ be a completely positive trace-preserving map. Then
$$
D(\mathcal E\rho\|\mathcal E\sigma)\le D(\rho\|\sigma),\qquad S(\mathcal E\rho)\ge S(\rho)\ \text{if }\mathcal E\ \text{is also unital}.
$$

*Proof.* The relative-entropy inequality is the monotonicity of Umegaki relative entropy under completely positive trace-preserving maps (Lieb–Ruskai); the entropy inequality follows by applying it to the maximally mixed state and using the definition block by block. Both statements are proved in the biquaternion instance in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html) and generalise verbatim. $\square$

**Proposition (chain rule and binary entropy).** For a block-diagonal state $\rho=\bigoplus_i p_i\rho_i$ with $p_i\ge0$, $\sum_i p_i=1$ and states $\rho_i$ in blocks,
$$
S(\rho)=H(p)+\sum_i p_i S(\rho_i).
$$

*Proof.* $\log\rho=\bigoplus_i(\log p_i\cdot1_i+\log\rho_i)$; take the trace against $\rho$ and use $\tau(\rho_i)=1$. $\square$

## Channels and Measurements

A **channel** is a completely positive trace-preserving map $\mathcal E:A\to B$. It has a finite Kraus form $\mathcal E(a)=\sum_\alpha K_\alpha a K_\alpha^{*}$ with $\sum_\alpha K_\alpha^{*}K_\alpha=1$ in the trace sense, and a Choi matrix whose rank is the **Choi rank**; the Kraus form and the Stinespring dilation are treated in [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html). An **effect** is $E\in A^{+}$ with $0\le E\le1$; a **POVM** is a finite family of effects summing to $1$, treated in [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). The probability rule is
$$
p_i=\tau(\rho E_i),
$$
with $\rho$ a state and $E_i$ the effects of the POVM.

## The Rest of the Wing

The menu divides the wing into [The Informational Sector](the-informational-sector-of-an-algebra-with-involution.html), [Channels and Measurements](channels-completely-positive-maps-kraus-choi-and-stinespring.html), [Composite Systems and Registers](registers-tensor-products-partial-trace-and-entanglement.html), [Entropy and Information](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), [Protocols](information-protocols-no-cloning-teleportation-and-error-correction.html), [Thermality and Information Thermodynamics](information-thermodynamics-erasure-work-and-the-demon.html), [Asymptotics and Tensor Powers](entropy-rates-and-tensor-powers-on-an-informational-sector.html) and [Instances](the-informational-sector-of-the-matrix-algebras.html).

## Summary

The finite-dimensional wing is the theory of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its canonical trace $\tau$: states are positive elements of trace one, entropy is $-\tau(\rho\log\rho)$ and relative entropy is the Umegaki form. Channels are completely positive trace-preserving maps, measurements are POVMs, and the biquaternion series is the instance $A=M_2(\mathbb C)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra |
| $A^{+}$ | informational sector |
| $\tau$ | canonical positive trace |
| $\rho,\sigma$ | states |
| $S(\rho)$ | von Neumann entropy, in nats |
| $D(\rho\|\sigma)$ | Umegaki relative entropy |
| $\mathcal E$ | channel, a CPTP map |

## Further Reading

- [Classical Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The classical wing.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The structural requirements and the minimal complex and real-type cases.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html), [States and Positive Functionals on an Involutive Algebra](states-and-positive-functionals-on-an-involutive-algebra.html). The algebraic prerequisites.
- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). The completely positive maps.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The instance at $\mathbb B=M_2(\mathbb C)$.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of the anti-fixed complement $A^{-}$ from $A^{+}$.
- [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html). The finite-dimensional wing of Material Theory.
- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing of Material Theory.
