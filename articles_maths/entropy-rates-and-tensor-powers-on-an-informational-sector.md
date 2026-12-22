# __Entropy Rates and Tensor Powers on an Informational Sector__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with its canonical trace $\tau$, and consider states $\rho_n$ of $A^{\otimes n}$. This article defines the tensor power, the entropy rate and the relative-entropy rate, and proves additivity, subadditivity across a cut and the existence of the entropy-rate limit. The entropy is [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html), the tensor products are [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html), the classical source is [Entropy Rates and the Shannon–McMillan–Breiman Theorem](entropy-rates-and-the-shannon-mcmillan-breiman-theorem.html), and the biquaternion instance is [Biquaternion Entropy Rates and Tensor Powers](biquaternion-entropy-rates-and-tensor-powers.html).

## Tensor Powers and Additivity

**Definition.** For a state $\rho$ of $A$, the **$n$-fold tensor power** is the state $\rho^{\otimes n}$ of $A^{\otimes n}$. For a sequence $\rho_n$ of states of $A^{\otimes n}$, the **entropy rate** is the limit
$$
h(\rho)=\lim_{n\to\infty}\frac{S(\rho_n)}{n}
$$
when the limit exists; its existence is proved below for every subadditive sequence.

**Theorem (additivity).** For states $\rho_1,\dots,\rho_n$ on finite-dimensional $\mathrm{C}^{*}$-algebras,
$$
S(\rho_1\otimes\cdots\otimes\rho_n)=\sum_{i=1}^{n}S(\rho_i).
$$

*Proof.* It suffices to treat two factors. By functional calculus $\log(\rho_1\otimes\rho_2)=\log\rho_1\otimes1+1\otimes\log\rho_2$; taking the trace against $\rho_1\otimes\rho_2$ and using $\tau(\rho_1\otimes\rho_2)=\tau(\rho_1)\tau(\rho_2)=1$ gives the identity. Induction gives $n$ factors. $\square$

**Corollary.** For a tensor power, $S(\rho^{\otimes n})=n\,S(\rho)$ and the entropy rate is $S(\rho)$.

## Consistent Sequences and the Rate Limit

**Definition.** A sequence $\rho_n$ on $A^{\otimes n}$ is **subadditive** if
$$
S(\rho_{n+m})\le S(\rho_n)+S(\rho_m)\qquad(n,m\ge1),
$$
and **consistent** if the partial trace over the last factor,
$$
\operatorname{Tr}_{n}:\ A^{\otimes n}\to A^{\otimes (n-1)},
$$
sends $\rho_n$ to $\rho_{n-1}$ for every $n\ge2$. A **stationary** sequence is consistent and has the state of every block of length $m$ independent of the position of the block.

**Proposition (stationary sequences are subadditive).** For a stationary sequence put $a_n=S(\rho_{1\ldots n})$. Then
$$
a_{n+m}\le a_n+a_m,\qquad n,m\ge1.
$$

*Proof.* Split the block of length $n+m$ into the first $n$ and the last $m$ sites. Subadditivity across this cut gives $S(\rho_{1\ldots n+m})\le S(\rho_{1\ldots n})+S(\rho_{n+1\ldots n+m})$, and stationarity identifies the second term with $S(\rho_{1\ldots m})=a_m$. $\square$

**Lemma (Fekete).** If $(a_n)$ satisfies $a_{n+m}\le a_n+a_m$, then the limit $\lim_{n\to\infty}a_n/n$ exists and equals $\inf_n a_n/n$.

*Proof.* Put $c=\inf_na_n/n$. Fix $m$ and write $n=qm+r$ with $0\le r<m$; subadditivity gives $a_n\le qa_m+a_r$, hence
$$
\limsup_{n\to\infty}\frac{a_n}{n}\le\frac{a_m}{m}+\frac{a_r}{n}.
$$
Letting $n\to\infty$ and then $m\to\infty$ gives $\limsup a_n/n\le c$; since $c\le\liminf$, the limit exists and equals $c$. $\square$

**Corollary.** Every subadditive sequence has an entropy rate,
$$
h(\rho)=\lim_{n\to\infty}\frac{S(\rho_n)}{n}=\inf_{n}\frac{S(\rho_n)}{n}\ge0.
$$
For a product sequence $\rho_n=\rho^{\otimes n}$, $h(\rho)=S(\rho)$.

## Relative Entropy Rate

**Proposition (product sequences).** For product sequences $\rho_n=\rho^{\otimes n}$ and $\sigma_n=\sigma^{\otimes n}$ with $\sigma$ faithful,
$$
\frac{1}{n}D(\rho^{\otimes n}\|\sigma^{\otimes n})=D(\rho\|\sigma)
$$
for every $n$, so the **relative-entropy rate** is $D(\rho\|\sigma)$.

*Proof.* Additivity of $D$ on tensor products follows from $\log(\rho\otimes\rho')=\log\rho\otimes1+1\otimes\log\rho'$; iterating gives the identity. $\square$

**Remark.** For non-product sequences the limit of $D(\rho_n\|\sigma_n)/n$ requires an additional subadditivity hypothesis on the pair of sequences (a boundary term); the statement is not asserted here in the general case.

## The Classical Specialization

When $A=\mathbb C^{d}$ is commutative with the counting trace, the algebra $A^{\otimes n}$ is $\mathbb C^{d^{n}}$, a state $\rho_n$ is a probability distribution on $n$ coordinates, and the entropy rate is the classical entropy rate of a stationary source. The Shannon–McMillan–Breiman theorem and the source-coding interpretation are in [Entropy Rates and the Shannon–McMillan–Breiman Theorem](entropy-rates-and-the-shannon-mcmillan-breiman-theorem.html); they are the classical wing and are not reproved here.

## Summary

For a state $\rho$ of $A$ the tensor power has $S(\rho^{\otimes n})=nS(\rho)$. For any stationary sequence of states on $A^{\otimes n}$ (or any sequence whose block entropies are subadditive) the block entropies satisfy $a_{n+m}\le a_n+a_m$, so the entropy rate $h=\lim S(\rho_n)/n=\inf S(\rho_n)/n$ exists and is nonnegative. The relative-entropy rate exists and equals $D(\rho\|\sigma)$ on product sequences. The commutative case is the classical entropy-rate theorem.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A^{\otimes n}$ | $n$-fold tensor power |
| $\rho_n$ | state of the register |
| $a_n=S(\rho_n)$ | block entropy |
| $h(\rho)$ | entropy rate |
| $\operatorname{Tr}_n$ | partial trace over the last factor |

## Further Reading

- [Entropy Rates and the Shannon–McMillan–Breiman Theorem](entropy-rates-and-the-shannon-mcmillan-breiman-theorem.html). The classical entropy rate.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). The tensor powers and partial traces.
- [Biquaternion Entropy Rates and Tensor Powers](biquaternion-entropy-rates-and-tensor-powers.html). The instance.
