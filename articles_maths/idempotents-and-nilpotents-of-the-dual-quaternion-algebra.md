# __Idempotents and Nilpotents of the Dual-Quaternion Algebra__

## Introduction

In a division algebra the idempotents are only $0$ and $1$ and the nilpotents only $0$. The dual quaternion algebra retains the trivial idempotents and gains the whole radical as nilpotents. This article proves both statements and describes the square roots of $0$ and of $1$.

## Idempotents

**Theorem.** The idempotents of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ are $0$ and $1$: $q^2=q$ implies $q=0$ or $q=1$.

*Proof.* Write $q=q_0+\varepsilon q_1$. Then $q^2=q_0^2+\varepsilon(q_0q_1+q_1q_0)$. If $q^2=q$, comparing primary parts gives $q_0^2=q_0$ in $\mathbb{H}$. Since $\mathbb{H}$ is a division algebra, $q_0=0$ or $q_0=1$. If $q_0=0$, comparing dual parts gives $0=q_1$, so $q=0$. If $q_0=1$, then $q_1+q_1=0$, hence $2q_1=0$ and $q_1=0$, so $q=1$.

**Corollary.** The algebra has no nontrivial Peirce decomposition: the only orthogonal idempotents are $0$ and $1$, and the algebra has no direct product decomposition.

## Nilpotents

**Theorem.** The nilpotent elements of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ are exactly the elements of $\varepsilon\mathbb{H}$. Every element of $\varepsilon\mathbb{H}$ has square zero.

*Proof.* If $q=\varepsilon q_1$, then $q^2=\varepsilon^2q_1^2=0$. Conversely if $q=q_0+\varepsilon q_1$ satisfies $q^n=0$, then the image $q_0$ in the quotient $\mathbb{H}$ satisfies $q_0^n=0$; $\mathbb{H}$ is a division algebra, so $q_0=0$.

**Corollary.** The algebra is reduced exactly when $\varepsilon\mathbb{H}=0$, which is false. The nilradical equals the Jacobson radical.

## Square Roots

**Proposition (square roots of zero).** The solutions of $q^2=0$ are exactly $q\in\varepsilon\mathbb{H}$.

*Proof.* This is the nilpotent theorem with exponent two.

**Proposition (square roots of one).** The solutions of $q^2=1$ in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ are exactly the elements $q_0+\varepsilon q_1$ with $q_0^2=1$ and $q_0q_1+q_1q_0=0$. The quaternion equation $q_0^2=1$ has the solutions $q_0=\pm1$, and for each the condition is $\pm2q_1=0$, giving $q_1=0$. The solutions of $q^2=1$ are therefore $\pm1$.

*Proof.* If $q_0=\pm1$ then $q_0q_1+q_1q_0=\pm2q_1$, so $q_1=0$. The quaternion equation $q_0^2=1$ has the solutions $q_0=\pm1$ because $q_0^2=1$ gives $(q_0-1)(q_0+1)=0$ and $\mathbb{H}$ is a division algebra.

## Summary

The only idempotents are $0$ and $1$, so the algebra has no Peirce decomposition; the nilpotents are exactly $\varepsilon\mathbb{H}$ and every element of the radical has square zero; the square roots of $0$ are the radical and the square roots of $1$ are $\pm1$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\varepsilon\mathbb{H}$ | Radical, the set of nilpotents |
| $e_t=1$ | Unit |

## Further Reading

- T. Y. Lam, *A First Course in Noncommutative Rings* (Springer, 2001).
