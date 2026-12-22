# __Entropy and Relative Entropy on an Informational Sector__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with the canonical positive trace $\tau$. For a state $\rho$ of $A$ the **von Neumann entropy** is $S(\rho)=-\tau(\rho\log\rho)$ and the **Umegaki relative entropy** of two states is $D(\rho\|\sigma)=\tau(\rho(\log\rho-\log\sigma))$. This article defines the two quantities, proves nonnegativity and the elementary identities, and records the data-processing inequality and its consequences. The state space is [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html); the channels are [Channels: Completely Positive Maps, Kraus Operators, Choi Rank and Stinespring Dilation](channels-completely-positive-maps-kraus-choi-and-stinespring.html); the biquaternion instance is [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html).

## Definition and First Properties

**Definition.** The **von Neumann entropy** of a state $\rho$ is
$$
S(\rho)=-\tau(\rho\log\rho),
$$
with the convention $0\log0=0$, computed by the spectral resolution $\rho=\sum_k\lambda_ke_k$ as $S(\rho)=-\sum_k\lambda_k\tau(e_k)\log\lambda_k$. The **Umegaki relative entropy** of states $\rho,\sigma$, with $\sigma$ faithful on the support of $\rho$, is
$$
D(\rho\|\sigma)=\tau\bigl(\rho(\log\rho-\log\sigma)\bigr);
$$
if $\sigma$ vanishes on a spectral projection of $\rho$ with positive trace, $D(\rho\|\sigma)=+\infty$.

**Proposition (range and purity).** $S(\rho)\ge0$, and $S(\rho)=0$ if and only if $\rho$ is pure.

*Proof.* In the spectral resolution each nonzero spectral projection $e_k$ has $\tau(e_k)\ge1$ (its rank in a matrix block is at least one), and $\lambda_k\tau(e_k)\le\tau(\rho)=1$, so $0\le\lambda_k\le1$. Thus $-\lambda_k\log\lambda_k\ge0$, and each term vanishes exactly when $\lambda_k\in\{0,1\}$. If several projections are nonzero, the corresponding terms are strictly positive and $S(\rho)>0$. $\square$

**Proposition (identity with the maximally mixed state).** Put $d=\tau(1)$. Then $d^{-1}1$ is a state, and for every state $\rho$
$$
S(\rho)=\log d-D\bigl(\rho\,\|\,d^{-1}1\bigr).
$$

*Proof.* $\tau(d^{-1}1)=1$; $\log(d^{-1}1)=-\log d\cdot1$; hence $D(\rho\|d^{-1}1)=\tau(\rho\log\rho)+\log d=-S(\rho)+\log d$. $\square$

**Proposition (chain rule for blocks).** Let $A=\bigoplus_iM_{n_i}(\mathbb C)$ with $\tau=\sum_i\operatorname{tr}_i$, a state $\rho=\bigoplus_ip_i\rho_i$ with $p_i\ge0$, $\rho_i$ states and $\sum_ip_i=1$. Then
$$
S(\rho)=H(p)+\sum_ip_iS(\rho_i),
$$
where $H(p)=-\sum_ip_i\log p_i$.

*Proof.* $\log\rho=\bigoplus_i(\log p_i\cdot1_i+\log\rho_i)$, and $\tau$ is the sum of the block traces. $\square$

**Proposition (commutative case).** If $A=\mathbb C^{m}$ (a commutative $\mathrm{C}^{*}$-algebra) with the counting trace, then $A^{+}=A$, states are probability vectors $p$ and $S(p)=-\sum_jp_j\log p_j$, the Shannon entropy in nats.

*Proof.* The trace is the sum of coordinates and $\log$ is the coordinatewise logarithm. $\square$

## Relative Entropy

**Theorem (nonnegativity).** For states $\rho,\sigma$,
$$
D(\rho\|\sigma)\ge0,
$$
with equality if and only if $\rho=\sigma$.

*Proof.* In each matrix block the trace inequality $\operatorname{tr}(A(\log A-\log B))\ge0$ holds for positive matrices (Klein's inequality), with equality iff $A=B$ on the block; summing over the blocks gives the result. For a state with support in a proper subspace, the infinite value is nonnegative. $\square$

**Theorem (data processing).** For a completely positive trace-preserving map $\mathcal E:A\to B$,
$$
D(\mathcal E\rho\|\mathcal E\sigma)\le D(\rho\|\sigma).
$$

*Proof.* This is the monotonicity of the Umegaki relative entropy under completely positive trace-preserving maps (Lieb–Ruskai); it follows from the joint convexity of $D$ and the Stinespring dilation of $\mathcal E$. The biquaternion instance is proved in [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). $\square$

**Corollary (monotonicity of entropy).** If $\mathcal E$ is a unital channel, then $S(\mathcal E\rho)\ge S(\rho)$.

*Proof.* Using the identity with the maximally mixed state, $S(\mathcal E\rho)=\log d-D(\mathcal E\rho\|d^{-1}1)\ge\log d-D(\rho\|d^{-1}1)=S(\rho)$. $\square$

**Proposition (joint convexity).** The map $(\rho,\sigma)\mapsto D(\rho\|\sigma)$ is jointly convex: for a convex combination of pairs of states,
$$
D\Bigl(\sum_i\lambda_i\rho_i\,\Big\|\,\sum_i\lambda_i\sigma_i\Bigr)\le\sum_i\lambda_iD(\rho_i\|\sigma_i).
$$

*Proof.* Operator convexity of $t\log t$ and the definition; the proof is the same as in the matrix case. $\square$

**Corollary (concavity of entropy).** $S$ is concave on the state set:
$$
S\Bigl(\sum_i\lambda_i\rho_i\Bigr)\ge\sum_i\lambda_iS(\rho_i).
$$

*Proof.* Apply the identity $S(\rho)=\log d-D(\rho\|d^{-1}1)$ and joint convexity of $D$. $\square$

## Base Conversion and Units

All formulas above are in **nats**. In **bits** replace $S$ by $S/\ln2$ and $D$ by $D/\ln2$, because $1$ bit $=\ln2$ nats. Every display in the corpus names the base when it is not the article's default.

## Summary

For a state $\rho$ of a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra $A$ with its canonical trace $\tau$, $S(\rho)=-\tau(\rho\log\rho)$ and $D(\rho\|\sigma)=\tau(\rho(\log\rho-\log\sigma))$. The entropy is nonnegative and vanishes exactly on pure states; $D$ is nonnegative, jointly convex, and nonincreasing under every CPTP map; $S$ is concave and nondecreasing under unital channels. On commutative algebras the theory reduces to Shannon entropy in nats.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S(\rho)$ | von Neumann entropy, in nats |
| $D(\rho\|\sigma)$ | Umegaki relative entropy |
| $d=\tau(1)$ | trace of the order unit |
| $H(p)$ | Shannon entropy in nats |
| $\mathcal E$ | CPTP map |

## Further Reading

- [Information Theory: Entropy, Rate and Capacity](information-theory-entropy-rate-and-capacity.html). The classical Shannon theory.
- [States and Positive Functionals on an Involutive Algebra](states-and-positive-functionals-on-an-involutive-algebra.html). The positive functionals.
- [Biquaternion Information Theory: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The instance.
