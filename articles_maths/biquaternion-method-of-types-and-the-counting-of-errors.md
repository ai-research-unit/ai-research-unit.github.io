# __Biquaternion Method of Types and the Counting of Errors__

## Introduction

The method of types counts sequences by their empirical frequency vector. In the biquaternion setting the sequences are outcome sequences of a fixed Peirce measurement on independent copies of a diagonal state. The type class of an empirical distribution $P$ has size $n!/\prod_a(nP(a))!$, asymptotic $2^{nH(P)}$ up to a polynomial factor; under a source $Q$ its probability is $2^{-n(H(P)+D(P\|Q))}$ per sequence and $2^{-nD(P\|Q)}$ per type class. This article proves these finite-$n$ formulas, applies them to binary and ternary error counts, and states the scope: the type calculus is classical for a selected Peirce alphabet, not a theorem about noncommuting states.

The entropy and relative-entropy conventions are those of *Informational Theory on Biquaternions* and *Biquaternion Large Deviations*. All logarithms in the counting formulas are base $2$ unless stated; $H$ denotes binary entropy in bits.

The general finite-dimensional counterpart is [The Method of Types on an Informational Sector](the-method-of-types-on-an-informational-sector.html).

## Types and Type Classes

**Definition.** Let $\mathcal A=\{1,\dots,r\}$ be a finite alphabet and let $x^n=(x_1,\dots,x_n)\in\mathcal A^n$. The **type** of $x^n$ is the empirical distribution
$$
P(a)=\frac1n\sum_{i=1}^n\mathbf 1_{\{x_i=a\}}.
$$
It is a probability vector with rational entries whose numerators sum to $n$. The **type class** $T(P)^n$ is the set of all sequences with type $P$, and its size is the multinomial coefficient
$$
|T(P)^n|=\frac{n!}{\prod_{a=1}^r(nP(a))!}.
$$

**Definition.** The number of distinct types of length $n$ is the number of weak compositions of $n$ into $r$ parts:
$$
\binom{n+r-1}{r-1}\le(n+1)^{r-1}.
$$
Thus there are only polynomially many types in $n$ for fixed $r$.

**Theorem (type-class size).** By Stirling's formula, for a type $P$ with all $P(a)>0$,
$$
|T(P)^n|
 =\frac{2^{nH(P)}}{\operatorname{poly}(n)}
\quad\text{more precisely}\quad
|T(P)^n|
 =\frac{2^{nH(P)}}{(2\pi n)^{(r-1)/2}\sqrt{\prod_aP(a)}}\bigl(1+O(1/n)\bigr).
$$
Consequently,
$$
\frac{2^{nH(P)}}{(n+1)^{(r-1)/2}}\le |T(P)^n|\le 2^{nH(P)}
$$
for all sufficiently large $n$, with the lower bound absorbing polynomial factors.

*Proof.* Insert $n!$ and each $(nP(a))!$ in Stirling's form $m!=(2\pi m)^{1/2}(m/e)^m(1+O(1/m))$. The powers of $e$ and $n$ give $\exp(n\ln n-\sum nP(a)\ln(nP(a)))=e^{nH_{\mathrm{nat}}(P)}=2^{nH_2(P)}$, and the square-root factors combine into the displayed polynomial denominator. The upper bound uses $(nP(a))!\ge1$ / the elementary bound; the lower bound uses the denominator estimate.

## Probability of a Type

Let $Q$ be a source distribution on $\mathcal A$, and let $Q^n$ be the i.i.d. product law.

**Proposition (exact probability).** Every sequence $x^n\in T(P)^n$ has probability
$$
Q^n(x^n)=\prod_{a=1}^rQ(a)^{nP(a)}
 =2^{-n(H(P)+D(P\|Q))},
$$
where $H(P)=-\sum_aP(a)\log_2P(a)$ and $D(P\|Q)=\sum_aP(a)\log_2(P(a)/Q(a))$. Hence
$$
Q^n\bigl(T(P)^n\bigr)
 =|T(P)^n|\,2^{-n(H(P)+D(P\|Q))}
 =\frac{2^{-nD(P\|Q)}}{\operatorname{poly}(n)}
 =\Theta\!\left(\frac{2^{-nD(P\|Q)}}{\operatorname{poly}(n)}\right).
$$

*Proof.* Take $\log_2$ of the product:
$$
\sum_a nP(a)\log_2Q(a)
 =-n\left(-\sum_aP(a)\log_2P(a)+\sum_aP(a)\log_2\frac{P(a)}{Q(a)}\right)
 =-n\bigl(H(P)+D(P\|Q)\bigr).
$$
Multiply by the type-class size and substitute the previous theorem.

**Finite-$n$ Sanov bound.** For any subset $E$ of types, the union bound gives
$$
Q^n\left(\bigcup_{P\in E}T(P)^n\right)
 \le\sum_{P\in E}2^{-nD(P\|Q)}
 \le|E|\,2^{-n\min_{P\in E}D(P\|Q)}
 \le(n+1)^{r-1}2^{-n\min_{P\in E}D(P\|Q)}.
$$
This is the finite-$n$ form of the Sanov theorem of *Biquaternion Large Deviations*; the polynomial factor $(n+1)^{r-1}$ is the only correction to the exponential rate.

**Maximum-likelihood type.** The type $P$ maximizing $Q^n(T(P)^n)$ minimizes $D(P\|Q)$ among empirical types; for an empirical type, $D(P\|Q)$ is squeezed between $0$ and $O(\log n/n)$ around the source $Q$. The set of typical types satisfies $D(P\|Q)\le O(\log n/n)$ and carries probability tending to $1$.

## Counting Several Error Classes

Suppose a sequence of $n$ trials has three possible outcomes: no error, an error of type $A$, or an error of type $B$. The empirical frequencies form a ternary type
$$
P=(P_0,P_A,P_B),\qquad P_0+P_A+P_B=1.
$$
Write $P_A=\alpha$ and $P_B=\beta$, with $P_0=\gamma=1-\alpha-\beta$. The number of sequences of this type is the trinomial coefficient
$$
\frac{n!}{(n\gamma)!(n\alpha)!(n\beta)!}
 \approx2^{n\,h(\gamma,\alpha,\beta)},
$$
where the **ternary entropy** is
$$
h(\gamma,\alpha,\beta)
 =-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta,
\qquad \gamma+\alpha+\beta=1.
$$
Equivalently, for a binary error indicator with probability $\alpha+\beta$, the count can be decomposed as
$$
\binom n{n(\alpha+\beta)}\binom{n(\alpha+\beta)}{n\alpha}
 =2^{n[h_2(\alpha+\beta)+(\alpha+\beta)h_2(\alpha/(\alpha+\beta))]+o(n)}
 =2^{n h(\gamma,\alpha,\beta)+o(n)}.
$$
The **exact finite-$n$ coefficient statement** is the multinomial theorem:
$$
\sum_{\substack{n_0,n_A,n_B\ge0\\n_0+n_A+n_B=n}}
 \frac{n!}{n_0!n_A!n_B!}=3^n.
$$
For a source $Q=(q_0,q_A,q_B)$, the probability of a single sequence of counts $(n_0,n_A,n_B)$ is
$$
q_0^{n_0}q_A^{n_A}q_B^{n_B}
 =2^{-n[h(P)+D(P\|Q)]},
$$
and summing over all types recovers $1$.

**Application to error exponents.** If a decoder fails whenever the number of type-$A$ errors exceeds $n\alpha$, then the error probability is at most the probability of the union of types with $P_A\ge\alpha$:
$$
P(\text{failure})\le(n+1)^2\,2^{-n\min_{P:P_A\ge\alpha}D(P\|Q)}.
$$
The exponent is the Cramér rate of *Biquaternion Large Deviations* specialized to the binary indicator of type-$A$ errors. More refined decoders use the full ternary type and the joint event; the polynomial prefactor remains $(n+1)^{r-1}$ and does not affect the exponential rate.

## Binary Type Tables

### $n=3$

The binary types are $k\in\{0,1,2,3\}$ where $k$ is the number of ones.

| type $P$ | type-class size | $H_2(P)$ bits |
| --- | ---: | ---: |
| $(0,1)$ | $\binom30=1$ | $0$ |
| $(1/3,2/3)$ | $\binom31=3$ | $0.918296$ |
| $(2/3,1/3)$ | $\binom32=3$ | $0.918296$ |
| $(1,0)$ | $\binom33=1$ | $0$ |
| sum | $1+3+3+1=8=2^3$ | |

There are $n+1=4$ types. The entropy approximation $2^{nH_2(P)}=2^{3\cdot0.918296}\approx6.75$ for the middle type overcounts the actual $3$; the polynomial prefactor is not negligible at $n=3$.

### $n=4$

The binary types are $k\in\{0,1,2,3,4\}$.

| type $P$ | type-class size | $H_2(P)$ bits |
| --- | ---: | ---: |
| $(0,1)$ | $\binom40=1$ | $0$ |
| $(1/4,3/4)$ | $\binom41=4$ | $0.811278$ |
| $(1/2,1/2)$ | $\binom42=6$ | $1$ |
| $(3/4,1/4)$ | $\binom43=4$ | $0.811278$ |
| $(1,0)$ | $\binom44=1$ | $0$ |
| sum | $1+4+6+4+1=16=2^4$ | |

Here $2^{nH_2(1/2)}=2^4=16$ while the exact type-class size is $6$; the Poisson/Multinomial correction is again polynomial.

## Ternary Multinomial Check

Take $n=3$ and the type $(1,1,1)$ on three symbols. The type-class size is
$$
\frac{3!}{1!1!1!}=6.
$$
There are $3^3=27$ total sequences, split among all types according to the multinomial theorem; the uniform source $Q=(1/3,1/3,1/3)$ gives each sequence probability $1/27$, so the type probability is $6/27=2/9$. The entropy is $h(1/3,1/3,1/3)=\log_23\approx1.584963$ bits, and $n h=3\log_23\approx4.754888$, so $2^{nh}=3^3=27$; the exact class $6$ differs by the multinomial polynomial factor.

Take $n=4$ and the type $(2,1,1)$. The type-class size is
$$
\frac{4!}{2!1!1!}=12.
$$
The ternary entropy is $h(1/2,1/4,1/4)=1.5$ bits, and $2^{4\cdot1.5}=64$, compared with the exact $12$. Under the source $Q=(1/2,1/4,1/4)$, each sequence of this type has probability $(1/2)^2(1/4)^2=1/64$ and the type class has probability $12/64=0.1875$. This is the $n=4$ finite-size correction to the asymptotic formula $2^{-nD(P\|Q)}$ with $D=0$.

## Stirling Bounds

The estimates used above follow from the elementary bounds
$$
\sqrt{2\pi}\,n^{n+1/2}e^{-n}
 \le n!
 \le e\,n^{n+1/2}e^{-n}
\qquad(n\ge1),
$$
or the more precise Stirling series. Applying these to $n$ and to each $nP(a)$ gives
$$
\frac{1}{\operatorname{poly}(n)}\,
2^{nH(P)}
 \le |T(P)^n|
 \le 2^{nH(P)}
$$
for all types, with the polynomial depending on $r$ and on the smallest positive $P(a)$ when some $P(a)\to0$.

## Scope: Classical Types for a Chosen Measurement

The type calculus above is a statement about a finite classical alphabet. In the biquaternion application:

1. **Fixed Peirce measurement.** Choose a Peirce basis $\{\widetilde\Pi_{\mathrm{id},a}\}$ and consider the outcome probabilities $p_a=2\,\mathrm{Sc}(\widetilde\Pi_{\mathrm{id},a}\tilde\rho)$ of a diagonal state $\tilde\rho=\sum p_a\widetilde\Pi_{\mathrm{id},a}$. Then the $n$-copy outcome string has the product law $p^{\otimes n}$, and all type statements apply exactly.
2. **General diagonal state and POVM.** For a diagonal state and a general POVM, the outcome probabilities are still a finite probability vector, but the correspondence between the outcome alphabet and orthogonal Peirce projectors is replaced by the POVM effects; the type calculus still applies to the outcomes, with source $p_a=2\,\mathrm{Sc}(E_a\tilde\rho)$.
3. **Noncommuting states.** For a general noncommuting state, a measurement still produces a classical outcome sequence with a product law for fixed POVM, so the type calculus applies to the *measured* distribution. It does not give type classes of the state itself, and no assertion is made about a noncommuting method of types.

The distinction is the same as in *Biquaternion Measurements*: probabilities are defined by effects and states; sequences of outcomes are classical once the measurement is fixed.

## Summary

| object | formula | check |
| --- | --- | --- |
| type class size | $n!/\prod_a(nP(a))!$ | $n=4$ binary center: $6$ |
| asymptotic size | $2^{nH(P)}/\operatorname{poly}(n)$ | $n=4$ center: $6$ vs $16$ |
| sequence probability | $2^{-n(H(P)+D(P\|Q))}$ | uniform ternary: $1/27$ |
| type probability | $|T(P)^n|2^{-n(H+D)}$ | $n=3$ ternary $(1,1,1)$: $6/27$ |
| number of types | $\le(n+1)^{r-1}$ | binary: $n+1$ |
| ternary entropy | $h(\gamma,\alpha,\beta)=-\sum P_i\log_2P_i$ | $h(1/2,1/4,1/4)=1.5$ |
| multinomial sum | $\sum\binom{n}{n_0,n_A,n_B}=3^n$ | $n=3$: $27$ |

## Further Reading

- [Biquaternion Large Deviations and the Rate Function](biquaternion-large-deviations-and-the-rate-function.html). Sanov's theorem and the rate $D(P\|Q)$.
- [Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html). Error-counting bounds and capacity.
- [The Method of Types and the Counting of Errors](the-method-of-types-and-the-counting-of-errors.html). The general Part III article.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). Outcome probabilities for a fixed POVM.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The general finite-dimensional upstream.
