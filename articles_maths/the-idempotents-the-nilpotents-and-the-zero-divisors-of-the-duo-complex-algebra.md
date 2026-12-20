# __The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra__

## Introduction

In the duo-complex algebra $\mathcal{D}$, with $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and product
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{id}}+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{nil}},
$$
the distinguished classes of element are the idempotents, the nilpotents, the square roots and the zero divisors. This article lists them and the annihilators.

Recall the convention of the corpus: a nonzero $Q$ is a **left zero divisor** if $QR=0$ for some nonzero $R$, and a **right zero divisor** if $RQ=0$ for some nonzero $R$.

## The Idempotents

**The idempotents are the zero and the right identities.**

**Theorem (idempotents).** The elements $E\in\mathcal{D}$ with $E^{2}=E$ are
$$
0\qquad\text{and}\qquad \Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}},\quad \lambda\in\mathbb{C}.
$$

*Proof.* In coordinates $E^{2}=E$ is the two equations
$$
E_{\mathrm{id}}^{2}=E_{\mathrm{id}},\qquad E_{\mathrm{id}}E_{\mathrm{nil}}=E_{\mathrm{nil}}.
$$
If $E_{\mathrm{id}}=0$, the second gives $E_{\mathrm{nil}}=0$. If $E_{\mathrm{id}}=1$, the second holds for every $E_{\mathrm{nil}}$. ∎

**Corollary.** The nonzero idempotents are exactly the right identities of $\mathcal{D}$. No two nonzero idempotents are orthogonal: if $E_1=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$ and $E_2=\Pi_{\mathrm{id}}+\mu\Pi_{\mathrm{nil}}$, then $E_1E_2=E_1\neq0$.

## The Nilpotents

**The nilpotents are the nilradical line, and every nilpotent has square zero.**

**Theorem (nilpotents).** An element $Q$ is nilpotent if and only if $Q_{\mathrm{id}}=0$. Thus the set of nilpotents is
$$
\mathbb{C}\Pi_{\mathrm{nil}}=\{Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}:Q_{\mathrm{nil}}\in\mathbb{C}\},
$$
and every nilpotent satisfies $Q^{2}=0$.

*Proof.* The powers are $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q$ for $n\ge1$, so $Q^{2}=Q_{\mathrm{id}}Q$. If $Q_{\mathrm{id}}=0$ then $Q^{2}=0$. If $Q_{\mathrm{id}}\neq0$ and $Q\neq0$, then $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q\neq0$ for every $n$. ∎

**Remark.** The nilpotent line is a complex line; it is the nilradical and the unique proper nonzero two-sided ideal of $\mathcal{D}$ (*The Ideals and the Nilradical of the Duo-Complex Algebra*).

## The Square Roots

**The equation $Q^{2}=R$ is solved coordinate by coordinate.**

**Theorem (square roots).** Let $R=R_{\mathrm{id}}\Pi_{\mathrm{id}}+R_{\mathrm{nil}}\Pi_{\mathrm{nil}}\in\mathcal{D}$. The solutions of $Q^{2}=R$ are as follows.

1. If $R_{\mathrm{id}}\neq0$, there are exactly two solutions:
$$
Q_{\mathrm{id}}=\pm\sqrt{R_{\mathrm{id}}},\qquad
Q_{\mathrm{nil}}=\frac{R_{\mathrm{nil}}}{Q_{\mathrm{id}}}.
$$
2. If $R=0$, the solutions are all of $\mathbb{C}\Pi_{\mathrm{nil}}$; the nonzero ones are the nonzero nilpotents.
3. If $R_{\mathrm{id}}=0$ and $R_{\mathrm{nil}}\neq0$, there is no solution.

*Proof.* The equation $Q^{2}=R$ in coordinates is
$$
Q_{\mathrm{id}}^{2}=R_{\mathrm{id}},\qquad Q_{\mathrm{id}}Q_{\mathrm{nil}}=R_{\mathrm{nil}}.
$$
If $R_{\mathrm{id}}\neq0$, the first equation has the two roots $Q_{\mathrm{id}}=\pm\sqrt{R_{\mathrm{id}}}$ and the second determines $Q_{\mathrm{nil}}$. If $R=0$, the equations are $Q_{\mathrm{id}}^{2}=0$ and $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$, which give $Q_{\mathrm{id}}=0$ and $Q_{\mathrm{nil}}$ arbitrary. If $R_{\mathrm{id}}=0$ and $R_{\mathrm{nil}}\neq0$, the first equation gives $Q_{\mathrm{id}}=0$ and then the second gives $0=R_{\mathrm{nil}}$, a contradiction. ∎

**Remark (the square map).** The image of $Q\mapsto Q^{2}$ is the whole algebra: every element $R$ with $R_{\mathrm{id}}\neq0$ has a root, $0$ has roots, and the elements with $R_{\mathrm{id}}=0$ and $R_{\mathrm{nil}}\neq0$ are the only elements without a root. The square roots of $0$ are exactly the nilpotents.

## The Zero Divisors

**Every nonzero element is a left zero divisor, and the right zero divisors are the nonzero nilpotents.**

**Theorem (left zero divisors).** Every nonzero $Q\in\mathcal{D}$ is a left zero divisor. The element $0$ is not a zero divisor by definition.

*Proof.* For every $Q$ one has $Q\Pi_{\mathrm{nil}}=0$, and $\Pi_{\mathrm{nil}}\neq0$. ∎

**Theorem (right zero divisors).** A nonzero $Q\in\mathcal{D}$ is a right zero divisor if and only if $Q_{\mathrm{id}}=0$, that is if and only if $Q\in\mathbb{C}\Pi_{\mathrm{nil}}$.

*Proof.* For $R\in\mathcal{D}$,
$$
RQ=Q_{\mathrm{id}}R.
$$
If $Q_{\mathrm{id}}=0$, then $RQ=0$ for every $R$, so any nonzero $R$ is a witness. If $Q_{\mathrm{id}}\neq0$, then $RQ=0$ forces $R=0$; no nonzero witness exists. ∎

**Corollary.** The right zero divisors are exactly the nonzero nilpotents. Every nonzero element is a left zero divisor because $\Pi_{\mathrm{nil}}$ is a universal right annihilator.

## The Annihilators

**The annihilators are the kernels of the left and right multiplications.**

For $Q\in\mathcal{D}$ define
$$
\operatorname{Ann}_{\ell}(Q)=\{R\in\mathcal{D}:QR=0\},\qquad
\operatorname{Ann}_{r}(Q)=\{R\in\mathcal{D}:RQ=0\}.
$$

**Theorem (annihilators).**

1. If $Q_{\mathrm{id}}\neq0$, then $\operatorname{Ann}_{\ell}(Q)=\mathbb{C}\Pi_{\mathrm{nil}}$ and $\operatorname{Ann}_{r}(Q)=0$.
2. If $Q_{\mathrm{id}}=0$ (including $Q=0$), then $\operatorname{Ann}_{\ell}(Q)=\mathcal{D}$ and $\operatorname{Ann}_{r}(Q)=\mathcal{D}$.

*Proof.* The product is $QR=R_{\mathrm{id}}Q$ and $RQ=Q_{\mathrm{id}}R$. If $Q_{\mathrm{id}}\neq0$, then $QR=0$ iff $R_{\mathrm{id}}=0$ (since $Q\neq0$ in this case) and $RQ=0$ iff $R=0$. If $Q_{\mathrm{id}}=0$, then $Q=R_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ with $Q_{\mathrm{id}}=0$, so $QR=0$ for every $R$; and $RQ=0$ for every $R$ because $Q_{\mathrm{id}}=0$. ∎

**Remark.** The left annihilator of a nonzero element with nonzero idempotent coefficient is the nilradical line; the right annihilator is zero. The two annihilators coincide only for the elements of the nilradical line, where both are the whole algebra.

## Summary

The idempotents of $\mathcal{D}$ are $0$ and the right identities $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$. The nilpotents are exactly $\mathbb{C}\Pi_{\mathrm{nil}}$, and they all satisfy $Q^{2}=0$. The square roots of $R$ are two when $R_{\mathrm{id}}\neq0$, all nilpotents when $R=0$, and none when $R_{\mathrm{id}}=0$ and $R_{\mathrm{nil}}\neq0$. Every nonzero element is a left zero divisor because $Q\Pi_{\mathrm{nil}}=0$, while the right zero divisors are the nonzero nilpotents. The annihilators are $\operatorname{Ann}_{\ell}(Q)=\mathbb{C}\Pi_{\mathrm{nil}}$ and $\operatorname{Ann}_{r}(Q)=0$ for $Q_{\mathrm{id}}\neq0$, and both are $\mathcal{D}$ for $Q\in\mathbb{C}\Pi_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $E^{2}=E$ | the idempotents: $0$ and $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$ |
| $Q^{2}=0$ | the nilpotents: all of $\mathbb{C}\Pi_{\mathrm{nil}}$ |
| $Q^{2}=R$ | the square-root equation, solved in coordinates |
| $\operatorname{Ann}_{\ell}(Q)=\{R:QR=0\}$ | the left annihilator |
| $\operatorname{Ann}_{r}(Q)=\{R:RQ=0\}$ | the right annihilator |
| $Q\Pi_{\mathrm{nil}}=0$ | the universal right annihilation, making every nonzero element a left zero divisor |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the nilradical and the ideal lattice.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the powers and the product formula.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the kernels of the multiplications.
