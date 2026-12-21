# __The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra__

## Introduction

In the duo-complex algebra $\mathcal{D}$, with $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$ and product
$$
Q_1Q_2=Q_{1+}Q_{2+}\,Q_{\mathrm{id}}+Q_{1-}Q_{2+}\,Q_{\mathrm{nil}},
$$
the distinguished classes of element are the idempotents, the nilpotents, the square roots and the zero divisors. This article lists them and the annihilators.

Recall the convention of the corpus: a nonzero $Q$ is a **left zero divisor** if $QR=0$ for some nonzero $R$, and a **right zero divisor** if $RQ=0$ for some nonzero $R$.

## The Idempotents

**The idempotents are the zero and the right identities.**

**Theorem (idempotents).** The elements $E\in\mathcal{D}$ with $E^{2}=E$ are
$$
0\qquad\text{and}\qquad Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}},\quad \lambda\in\mathbb{C}.
$$

*Proof.* In coordinates $E^{2}=E$ is the two equations
$$
E_+^{2}=E_+,\qquad E_+E_-=E_-.
$$
If $E_+=0$, the second gives $E_-=0$. If $E_+=1$, the second holds for every $E_-$. ∎

**Corollary.** The nonzero idempotents are exactly the right identities of $\mathcal{D}$. No two nonzero idempotents are orthogonal: if $E_1=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$ and $E_2=Q_{\mathrm{id}}+\mu Q_{\mathrm{nil}}$, then $E_1E_2=E_1\neq0$.

## The Nilpotents

**The nilpotents are the nilradical line, and every nilpotent has square zero.**

**Theorem (nilpotents).** An element $Q$ is nilpotent if and only if $Q_+=0$. Thus the set of nilpotents is
$$
\mathbb{C}Q_{\mathrm{nil}}=\{Q_-Q_{\mathrm{nil}}:Q_-\in\mathbb{C}\},
$$
and every nilpotent satisfies $Q^{2}=0$.

*Proof.* The powers are $Q^{n}=Q_+^{\,n-1}Q$ for $n\ge1$, so $Q^{2}=Q_+Q$. If $Q_+=0$ then $Q^{2}=0$. If $Q_+\neq0$ and $Q\neq0$, then $Q^{n}=Q_+^{\,n-1}Q\neq0$ for every $n$. ∎

**Remark.** The nilpotent line is a complex line; it is the nilradical and the unique proper nonzero two-sided ideal of $\mathcal{D}$ (*The Ideals and the Nilradical of the Duo-Complex Algebra*).

## The Square Roots

**The equation $Q^{2}=R$ is solved coordinate by coordinate.**

**Theorem (square roots).** Let $R=R_+Q_{\mathrm{id}}+R_-Q_{\mathrm{nil}}\in\mathcal{D}$. The solutions of $Q^{2}=R$ are as follows.

1. If $R_+\neq0$, there are exactly two solutions:
$$
Q_+=\pm\sqrt{R_+},\qquad
Q_-=\frac{R_-}{Q_+}.
$$
2. If $R=0$, the solutions are all of $\mathbb{C}Q_{\mathrm{nil}}$; the nonzero ones are the nonzero nilpotents.
3. If $R_+=0$ and $R_-\neq0$, there is no solution.

*Proof.* The equation $Q^{2}=R$ in coordinates is
$$
Q_+^{2}=R_+,\qquad Q_+Q_-=R_-.
$$
If $R_+\neq0$, the first equation has the two roots $Q_+=\pm\sqrt{R_+}$ and the second determines $Q_-$. If $R=0$, the equations are $Q_+^{2}=0$ and $Q_+Q_-=0$, which give $Q_+=0$ and $Q_-$ arbitrary. If $R_+=0$ and $R_-\neq0$, the first equation gives $Q_+=0$ and then the second gives $0=R_-$, a contradiction. ∎

**Remark (the square map).** The image of $Q\mapsto Q^{2}$ is the whole algebra: every element $R$ with $R_+\neq0$ has a root, $0$ has roots, and the elements with $R_+=0$ and $R_-\neq0$ are the only elements without a root. The square roots of $0$ are exactly the nilpotents.

## The Zero Divisors

**Every nonzero element is a left zero divisor, and the right zero divisors are the nonzero nilpotents.**

**Theorem (left zero divisors).** Every nonzero $Q\in\mathcal{D}$ is a left zero divisor. The element $0$ is not a zero divisor by definition.

*Proof.* For every $Q$ one has $QQ_{\mathrm{nil}}=0$, and $Q_{\mathrm{nil}}\neq0$. ∎

**Theorem (right zero divisors).** A nonzero $Q\in\mathcal{D}$ is a right zero divisor if and only if $Q_+=0$, that is if and only if $Q\in\mathbb{C}Q_{\mathrm{nil}}$.

*Proof.* For $R\in\mathcal{D}$,
$$
RQ=Q_+R.
$$
If $Q_+=0$, then $RQ=0$ for every $R$, so any nonzero $R$ is a witness. If $Q_+\neq0$, then $RQ=0$ forces $R=0$; no nonzero witness exists. ∎

**Corollary.** The right zero divisors are exactly the nonzero nilpotents. Every nonzero element is a left zero divisor because $Q_{\mathrm{nil}}$ is a universal right annihilator.

## The Annihilators

**The annihilators are the kernels of the left and right multiplications.**

For $Q\in\mathcal{D}$ define
$$
\operatorname{Ann}_{\ell}(Q)=\{R\in\mathcal{D}:QR=0\},\qquad
\operatorname{Ann}_{r}(Q)=\{R\in\mathcal{D}:RQ=0\}.
$$

**Theorem (annihilators).**

1. If $Q_+\neq0$, then $\operatorname{Ann}_{\ell}(Q)=\mathbb{C}Q_{\mathrm{nil}}$ and $\operatorname{Ann}_{r}(Q)=0$.
2. If $Q_+=0$ (including $Q=0$), then $\operatorname{Ann}_{\ell}(Q)=\mathcal{D}$ and $\operatorname{Ann}_{r}(Q)=\mathcal{D}$.

*Proof.* The product is $QR=R_+Q$ and $RQ=Q_+R$. If $Q_+\neq0$, then $QR=0$ iff $R_+=0$ (since $Q\neq0$ in this case) and $RQ=0$ iff $R=0$. If $Q_+=0$, then $Q=Q_-Q_{\mathrm{nil}}$ with $Q_+=0$, so $QR=0$ for every $R$; and $RQ=0$ for every $R$ because $Q_+=0$. ∎

**Remark.** The left annihilator of a nonzero element with nonzero idempotent coefficient is the nilradical line; the right annihilator is zero. The two annihilators coincide only for the elements of the nilradical line, where both are the whole algebra.

## Summary

The idempotents of $\mathcal{D}$ are $0$ and the right identities $Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$. The nilpotents are exactly $\mathbb{C}Q_{\mathrm{nil}}$, and they all satisfy $Q^{2}=0$. The square roots of $R$ are two when $R_+\neq0$, all nilpotents when $R=0$, and none when $R_+=0$ and $R_-\neq0$. Every nonzero element is a left zero divisor because $QQ_{\mathrm{nil}}=0$, while the right zero divisors are the nonzero nilpotents. The annihilators are $\operatorname{Ann}_{\ell}(Q)=\mathbb{C}Q_{\mathrm{nil}}$ and $\operatorname{Ann}_{r}(Q)=0$ for $Q_+\neq0$, and both are $\mathcal{D}$ for $Q\in\mathbb{C}Q_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $E^{2}=E$ | the idempotents: $0$ and $Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$ |
| $Q^{2}=0$ | the nilpotents: all of $\mathbb{C}Q_{\mathrm{nil}}$ |
| $Q^{2}=R$ | the square-root equation, solved in coordinates |
| $\operatorname{Ann}_{\ell}(Q)=\{R:QR=0\}$ | the left annihilator |
| $\operatorname{Ann}_{r}(Q)=\{R:RQ=0\}$ | the right annihilator |
| $QQ_{\mathrm{nil}}=0$ | the universal right annihilation, making every nonzero element a left zero divisor |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the nilradical and the ideal lattice.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the powers and the product formula.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the kernels of the multiplications.
