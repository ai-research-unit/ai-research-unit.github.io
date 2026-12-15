# __The Method of Types and the Counting of Errors__

## Introduction

The method of types replaces a sum over exponentially many sequences by a sum over polynomially many empirical distributions. A type class has size exponentially close to $2^{nH(p)}$, and the probability of a sequence depends only on its type; this gives sharp finite-$n$ counts and the large-deviation exponents of the method of types. This article derives the counting statements, including the three-way error count whose exponent is $h(\gamma,\alpha,\beta)$ defined in *Information Theory: Entropy, Rate and Capacity*.

## Types and type classes

**Definition.** Let $\mathcal X$ be finite and let $x^n=(x_1,\dots,x_n)\in\mathcal X^n$. Its **type** is the empirical probability vector $P_{x^n}(a)=\frac1n\#\{\imath:x_{\imath}=a\}$. The **type class** $T(P)$ is the set of all $x^n$ with type $P$. A type $P$ is **$n$-rational** if $nP(a)\in\mathbb Z$ for every $a$.

**Proposition (size of a type class).** If $P$ is $n$-rational then

$$
(n+1)^{-|\mathcal X|}2^{nH(P)}\le |T(P)|\le 2^{nH(P)}.
$$

*Proof.* For $x^n\in T(P)$ one has $P_{x^n}(x^n)=\prod_a P(a)^{nP(a)}=2^{-nH(P)}$; summing over the class gives the lower bound only after the polynomial correction for the number of types. The exact count is the multinomial coefficient $|T(P)|=n!/\prod_a(nP(a))!$, and Stirling's formula gives the two-sided estimate.

**Proposition (probability of a type).** Under an i.i.d. source $Q$, for $x^n\in T(P)$ one has $Q^n(x^n)=2^{-n(H(P)+D(P\|Q))}$, and consequently

$$
Q^n(T(P))=|T(P)|\,2^{-n(H(P)+D(P\|Q))}
\doteq 2^{-nD(P\|Q)}.
$$

This is the finite-$n$ form of Sanov's theorem; the number of types is polynomial in $n$, so a union bound over types costs only a polynomial factor.

## Counting several error classes

Suppose an experiment produces $n$ independent coordinates, each in one of three classes: good ($\gamma n$), first error ($\alpha n$), second error ($\beta n$), with $\gamma+\alpha+\beta=1$. The number of sequences with these counts is the multinomial coefficient

$$
N_n(\gamma,\alpha,\beta)=\binom{n}{\gamma n,\alpha n,\beta n}
=\frac{n!}{(\gamma n)!(\alpha n)!(\beta n)!}.
$$

Stirling's formula gives

$$
N_n(\gamma,\alpha,\beta)=2^{n h(\gamma,\alpha,\beta)+o(n)},
\qquad
h(\gamma,\alpha,\beta)=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta .
$$

If the three classes have individual multiplicities $a,b,c$ (for example a fixed finite alphabet of error patterns), the count is

$$
N_n=\sum_{\gamma+\alpha+\beta=1}\binom{n}{\gamma n,\alpha n,\beta n}a^{\gamma n}b^{\alpha n}c^{\beta n},
$$

and the exponential rate is the maximum over the simplex of $h(\gamma,\alpha,\beta)+\gamma\log_2a+\alpha\log_2b+\beta\log_2c$. The maximum is attained at the corresponding Gibbs distribution. This is the exact finite-$n$ counting input.

**Proposition (finite-$n$ error count).** For fixed integers $a,b,c$ and $n$, the number of words with the prescribed numbers of symbols from the three classes is exactly the multinomial sum above; for the special case $a=b=c=1$ the sum over all three-way counts is $3^n$, because it is the value at $x=y=z=1$ of $(x+y+z)^n$. More generally the number with counts $(\gamma n,\alpha n,\beta n)$ is the coefficient of $x^{\gamma n}y^{\alpha n}z^{\beta n}$ in $(x+y+z)^n$. The exact count has no asymptotic error; the exponential form $2^{nh+o(n)}$ is obtained by Stirling.

**Corollary (method-of-types bound).** If $A\subseteq\mathcal X^n$ is a set of sequences whose types lie in a set $\mathcal P$ of $n$-rational distributions, then

$$
|A|\le (n+1)^{|\mathcal X|}\max_{P\in\mathcal P}2^{nH(P)}.
$$

This is the standard method-of-types bound: the polynomial factor is negligible against the exponential rate.

## Summary

A type class of empirical distribution $P$ has size $2^{nH(P)}$ up to a polynomial factor, and under a source $Q$ its probability is $2^{-nD(P\|Q)}$ up to a polynomial factor. Summing over types costs only polynomially many terms. For a three-way split, the count is the multinomial coefficient with exponential rate $h(\gamma,\alpha,\beta)$; the exact finite-$n$ count is the multinomial sum.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P_{x^n}$ | Type of the sequence $x^n$ |
| $T(P)$ | Type class |
| $H(P)$ | Shannon entropy of the type |
| $D(P\|Q)$ | Relative entropy |
| $N_n(\gamma,\alpha,\beta)$ | Multinomial count |
| $h(\gamma,\alpha,\beta)$ | Ternary entropy exponent |

## Further Reading

- Imre Csiszár and János Körner, *Information Theory: Coding Theorems for Discrete Memoryless Systems* (Academic Press, 1981), chapter on the method of types.
- Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory* (Wiley, 2nd ed. 2006).
- Neri Merhav, "The method of types", *IEEE Transactions on Information Theory* 44 (1998), 2471–2489.
- [Biquaternion Method of Types and the Counting of Errors](biquaternion-method-of-types-and-the-counting-of-errors.html). The lift to the diagonal Peirce specialization of finite biquaternion registers.
