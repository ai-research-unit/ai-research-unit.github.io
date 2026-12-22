# __Measurements: POVMs, Effects and the Positive Cone__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A\cong\bigoplus_i M_{n_i}(\mathbb C)$ with the canonical positive trace $\tau$. An **effect** is an element of $A^{+}$ between $0$ and $1$; a **POVM** is a finite family of effects summing to $1$. This article defines effects and POVMs, the probability rule, the sharp case, the Naimark dilation and the measurement channels. The abstract order is [Effect Algebras and Orthomodular Lattices](effect-algebras-and-orthomodular-lattices.html); the biquaternion instance is [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html).

## Effects and POVMs

**Definition.** An **effect** is an element $E\in A^{+}$ with $0\le E\le1$, that is $E\ge0$ and $1-E\ge0$. An effect is **sharp** or a **projection** when $E^{2}=E$; a **projection** is an idempotent $E=E^{*}=E^{2}$.

**Proposition.** For every state $\rho$ and every effect $E$,
$$
0\le\tau(\rho E)\le1.
$$

*Proof.* Since $\rho\ge0$ and $E\ge0$, $\tau(\rho E)=\tau(\rho^{1/2}E\rho^{1/2})\ge0$. Since $0\le E\le1$ and $\rho\ge0$, $\tau(\rho E)\le\tau(\rho)=1$. $\square$

**Definition.** A finite **POVM** is a finite family $\{E_i\}_{i=1}^{m}\subset A^{+}$ with $E_i\ge0$ and
$$
\sum_{i=1}^{m}E_i=1.
$$
The number $m$ is the **outcome count**.

**Proposition.** For a state $\rho$ and a POVM $\{E_i\}$, the numbers $p_i=\tau(\rho E_i)$ satisfy $p_i\ge0$ and $\sum_i p_i=1$.

*Proof.* Positivity is the proposition above; $\sum_i\tau(\rho E_i)=\tau(\rho\sum_iE_i)=\tau(\rho)=1$. $\square$

**Definition.** A POVM is **sharp** or **projective** if its effects are pairwise orthogonal projections: $E_iE_j=\delta_{ij}E_i$.

## Sharp Measurements and the Rank Obstruction

**Theorem (rank obstruction).** In $A=M_n(\mathbb C)$ a sharp measurement has at most $n$ nonzero outcomes. More precisely, if $E_1,\dots,E_m$ are nonzero mutually orthogonal projections summing to $1$, then $m\le n$.

*Proof.* Each $E_i$ has rank at least $1$. Orthogonal projections sum to $1$, so their ranges are mutually orthogonal and their dimensions add:
$$
n=\operatorname{rank}1=\sum_i\operatorname{rank}E_i\ge m.
$$
$\square$

The same statement holds block by block in $A\cong\bigoplus_i M_{n_i}(\mathbb C)$: a sharp POVM has at most $\sum_i n_i$ nonzero outcomes.

## Naimark Dilation

**Theorem (Naimark).** Let $\{E_i\}_{i=1}^{m}$ be a POVM on $A=M_n(\mathbb C)$ and let $H=\mathbb C^{n}$. There are a Hilbert space $H'=H\otimes\mathbb C^{m}$, an isometry $V:H\to H'$ and pairwise orthogonal projections $P_i$ of $H'$ with $\sum_iP_i=1$ such that
$$
E_i=V^{*}P_iV,\qquad i=1,\dots,m.
$$

*Proof.* Choose an orthonormal basis $(g_i)$ of $\mathbb C^{m}$ and define $V\psi=\sum_i(\sqrt{E_i}\psi)\otimes g_i$. Then $V^{*}V=\sum_iE_i=1$, so $V$ is an isometry. With $P_i$ the projection onto the $i$-th summand $H\otimes g_i$, one has $V^{*}P_iV=E_i$. $\square$

**Corollary.** Every POVM on $A$ is the compression of a sharp measurement on $A\otimes M_m(\mathbb C)$ by an isometry; in consequence every POVM arises from a projective measurement on an ancilla of dimension equal to the outcome count.

**Remark.** For a general finite-dimensional $\mathrm{C}^{*}$-algebra the statement is blockwise. The algebraic form of the dilation as a positive map is in [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html).

## Measurement Channels and Instruments

**Definition.** Let $\{E_i\}_{i=1}^{m}$ be a POVM. Its **Lüders channel** relative to the outcome $i$ is the completely positive map
$$
\mathcal L_i(a)=E_i^{1/2}aE_i^{1/2},
$$
and the sum $\sum_i\mathcal L_i$ is trace preserving because $\sum_iE_i=1$.

**Definition.** An **instrument** is a finite family $\{\mathcal I_i\}$ of completely positive maps $\mathcal I_i:A\to A$ such that $\sum_i\mathcal I_i$ is trace preserving. Its POVM is $E_i=\mathcal I_i^{*}(1)$, where $\mathcal I_i^{*}$ is the adjoint with respect to $\tau$; the probability of the outcome $i$ in the state $\rho$ is
$$
p_i=\tau(\rho E_i)=\tau(\mathcal I_i(\rho)).
$$

**Proposition.** For an instrument and a state $\rho$, the post-measurement state conditioned on the outcome $i$ is $\mathcal I_i(\rho)/\tau(\mathcal I_i(\rho))$ when the denominator is nonzero.

*Proof.* $\mathcal I_i(\rho)\ge0$ since $\mathcal I_i$ is completely positive, and $\tau(\mathcal I_i(\rho))=p_i$. $\square$

**Proposition (the effect algebra).** The effects of $A$ with the partial operation $E\oplus F=E+F$ defined when $E+F\le1$ and the orthocomplementation $E^{\perp}=1-E$ form an effect algebra in the sense of [Effect Algebras and Orthomodular Lattices](effect-algebras-and-orthomodular-lattices.html).

*Proof.* The axioms hold in the ordered real vector space $A^{+}$ with the cone $C_+$; direct computation. $\square$

## Summary

Effects are the elements of $A^{+}$ in $[0,1]$; POVMs are finite families of effects summing to $1$; the probability rule is $p_i=\tau(\rho E_i)$. A sharp POVM in $M_n(\mathbb C)$ has at most $n$ nonzero outcomes, and every POVM is the compression of a sharp measurement on an ancilla (Naimark). Instruments are the completely positive families whose adjoints give the POVM.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $E_i$ | effects |
| $E^{\perp}=1-E$ | complementary effect |
| $\{E_i\}$ | POVM |
| $V$ | Naimark isometry |
| $\mathcal I_i$ | instrument elements |
| $p_i=\tau(\rho E_i)$ | outcome probabilities |

## Further Reading

- [Effect Algebras and Orthomodular Lattices](effect-algebras-and-orthomodular-lattices.html). The abstract effect algebra.
- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). The order.
- [Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint](completely-positive-maps-of-a-hermitian-algebra-with-hermitian-adjoint.html). The completely positive maps.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). The instance.
