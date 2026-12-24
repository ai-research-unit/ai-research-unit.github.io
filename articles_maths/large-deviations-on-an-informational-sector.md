# __Large Deviations on an Informational Sector__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$. Large deviations assign an exponential rate to the probability of an empirical fluctuation away from its mean. In the finite-dimensional informational theory the simplest setting is a finite POVM $\{E_a\}_{a=1}^{r}$ whose outcome probabilities are $p_a=\tau(E_a\rho)$ on i.i.d. copies of a state $\rho$; the empirical frequency of outcome $a$ fluctuates, and the probability that it lies near a candidate distribution $q$ decays like $e^{-nD(q\|p)}$. This article states the Cramér and Gärtner–Ellis theorems, proves the finite-alphabet Sanov theorem, identifies the relative entropy of a diagonal state as the rate for a projective measurement, and records the Bernoulli example.

The entropy and relative-entropy conventions are those of [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html); the measurement conventions are those of [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html); the tensor-power conventions are those of [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html) and [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html).

## Cramér and Gärtner–Ellis

**Definition.** Let $X_1,\dots,X_n$ be i.i.d. real random variables with law $P$ and mean $\mu$. The **logarithmic moment generating function** is
$$
\Lambda(t)=\ln\mathbb E_P[e^{tX_1}],
$$
finite on a neighborhood of $0$. The **rate function** is the Legendre transform
$$
I(x)=\sup_{t\in\mathbb R}\bigl(tx-\Lambda(t)\bigr).
$$
It is convex, nonnegative and $I(\mu)=0$.

**Theorem (Cramér).** For every closed set $F\subseteq\mathbb R$,
$$
\limsup_{n\to\infty}\frac1n\ln\mathbb P\left(\frac1n\sum_{i=1}^nX_i\in F\right)
 \le-\inf_{x\in F}I(x),
$$
and for every open set $G$,
$$
\liminf_{n\to\infty}\frac1n\ln\mathbb P\left(\frac1n\sum_{i=1}^nX_i\in G\right)
 \ge-\inf_{x\in G}I(x).
$$
Thus the empirical mean satisfies a large-deviation principle with rate $I$.

**Theorem (Gärtner–Ellis, finite-dimensional).** Let $X_i$ take values in $\mathbb R^d$, put
$$
\Lambda(t)=\ln\mathbb E[e^{\langle t,X_1\rangle}],
\qquad t\in\mathbb R^d,
$$
and assume $\Lambda$ is finite and differentiable on $\mathbb R^d$ with a steep gradient (automatic when the support is bounded). Then the empirical mean satisfies the large-deviation principle with rate
$$
I(x)=\sup_{t\in\mathbb R^d}\bigl(\langle t,x\rangle-\Lambda(t)\bigr).
$$
At a differentiability point, $x=\nabla\Lambda(t)$ and $I(x)=\langle t,x\rangle-\Lambda(t)$.

**The exponential tilting identity.** For any $t$, let $P_t$ be the tilted law with density proportional to $e^{\langle t,X\rangle}$. For a sample $x_1,\dots,x_n$,
$$
\frac{dP_t^{\otimes n}}{dP^{\otimes n}}(x_1,\dots,x_n)
 =\exp\left(\left\langle t,\sum_{i=1}^nX_i\right\rangle-n\Lambda(t)\right).
$$
Under $P_t$, the mean of $X$ is $\nabla\Lambda(t)$. This identity converts an upper bound into Markov's inequality and gives the Cramér upper bound; the lower bound is obtained by tilting to a point where the mean equals the candidate value and applying the law of large numbers under $P_t$.

## Sanov's Theorem for a Finite Alphabet

**Definition.** Let $p=(p_1,\dots,p_r)$ be a probability vector on a finite alphabet $\mathsf A=\{1,\dots,r\}$, and let $X_1,\dots,X_n$ be i.i.d. with law $p$. The **type** or empirical distribution is
$$
\hat p_n(a)=\frac1n\sum_{i=1}^n\mathbf 1_{\{X_i=a\}}.
$$

**Theorem (Sanov, finite alphabet).** For every set $G$ of probability vectors whose interior and closure are measurable, the empirical distribution satisfies the large-deviation principle with rate
$$
D(q\|p)=\sum_{a=1}^r q(a)\ln\frac{q(a)}{p(a)}.
$$
In particular, for a single $q$ in the interior of the simplex,
$$
\mathbb P\bigl(\hat p_n\approx q\bigr)
 =\exp\bigl(-nD(q\|p)+o(n)\bigr).
$$

*Proof sketch.* The type class of a rational empirical distribution $q$ with denominator $n$ has size
$$
\frac{n!}{\prod_a(nq(a))!}.
$$
By Stirling's formula this is $\exp(nH(q)+o(n))$, where $H(q)=-\sum_aq(a)\ln q(a)$. The probability of any sequence of type $q$ is $\prod_a p(a)^{nq(a)}=\exp(-nD(q\|p)-nH(q))$. Multiplying by the size of the type class gives $\exp(-nD(q\|p)+o(n))$; the general statement follows by summing over the types in $G$ and using the smoothness of $D(\cdot\|p)$ on the simplex.

**The rate is nonnegative.** By Gibbs' inequality, $D(q\|p)\ge0$ with equality iff $q=p$. Thus the typical type has rate zero and all other types have exponentially small probability.

## Measurement Statistics

Let $\{E_a\}_{a=1}^{r}$ be a finite POVM of $A$ and let $\rho$ be a state of $A$. On $n$ identical copies, the outcome probability of a sequence $x_1,\dots,x_n$ is
$$
\prod_{i=1}^n p_{x_i},
\qquad p_a=\tau(E_a\rho).
$$
The empirical outcome frequency is therefore an i.i.d. finite-alphabet model with law $p$.

**Theorem (measurement Sanov).** The empirical outcome frequencies satisfy the large-deviation principle with rate
$$
D(q\|p)=\sum_a q(a)\ln\frac{q(a)}{\tau(E_a\rho)}.
$$

*Proof.* This is Sanov's theorem applied to the finite alphabet of outcomes.

**Proposition (projective case and relative entropy).** Suppose $\{e_a\}$ is a finite orthogonal family of projections in $A$ with $\sum_a e_a=1$ and $\tau(e_a)=1$ for every $a$, let
$$
\rho=\sum_a p_a e_a,\qquad p_a=\tau(e_a\rho),
$$
and let
$$
\sigma_q=\sum_a q(a)e_a.
$$
Then the relative entropy is
$$
S(\sigma_q\|\rho)=\sum_a q(a)\ln\frac{q(a)}{p_a}=D(q\|p).
$$
Thus for a state diagonal in a projective measurement, the Sanov rate is exactly the relative entropy. For a general POVM the rate is the **measured relative entropy** of the candidate diagonal state; it is at most the full relative entropy, by data processing.

*Proof of the diagonal identity.* Apply $\tau(\sigma_q(\log\sigma_q-\log\rho))$ in the common projection basis. The weights are $q(a)$ and $p_a$, giving the displayed sum. Data processing for the measurement channel gives the inequality in the general case.

## The Bernoulli Example

Let $X_i\in\{0,1\}$ with $\mathbb P(X_i=1)=p$, and let $q$ be a candidate empirical frequency. The rate is
$$
D(q\|p)=q\ln\frac{q}{p}+(1-q)\ln\frac{1-q}{1-p}.
$$
In the finite-dimensional model take a projection $e$ with $0<e<1$ and the diagonal states $\rho=p e+(1-p)(1-e)$ and $\sigma_q=q e+(1-q)(1-e)$; the same number is $S(\sigma_q\|\rho)$.

**Checks.**

| $q$ | $p$ | $D(q\|p)$ nats | $D(q\|p)$ bits |
| ---: | ---: | ---: | ---: |
| $1/4$ | $1/2$ | $0.130812$ | $0.188722$ |
| $1/2$ | $1/4$ | $0.143841$ | $0.207519$ |
| $1/4$ | $3/4$ | $0.549306$ | $0.792481$ |
| $3/4$ | $1/4$ | $0.549306$ | $0.792481$ |
| $p$ | $p$ | $0$ | $0$ |

The first two rows differ, showing asymmetry of relative entropy. The typical value $q=p$ has zero rate; the anti-typical value has rate $D(1-p\|p)$, which for $p=1/4$ is $0.549306$ nats.

**Cramér specialization.** For the observable $Z=2X-1\in\{\pm1\}$ with mean $\mu=2p-1$, an empirical mean $m=\bar Z$ corresponds to the empirical frequency $\hat q=(1+m)/2$. The rate is
$$
I(m)=D\!\left(\frac{1+m}{2}\Big\|\frac{1+\mu}{2}\right)
 =D(\hat q\|p),
$$
in nats.

## The Rate Function and the Relative-Entropy Rate

For a product state $\rho^{\otimes n}$ and a candidate diagonal product state $\sigma^{\otimes n}$ with diagonal weights $q$ and $p$,
$$
S(\rho^{\otimes n}\|\sigma^{\otimes n})=nS(\rho\|\sigma)=nD(q\|p).
$$
The **relative-entropy rate** is therefore the Sanov rate:
$$
\lim_{n\to\infty}\frac1nS(\rho^{\otimes n}\|\sigma^{\otimes n})
 =S(\rho\|\sigma)=D(q\|p).
$$
This is the link between the finite-dimensional relative entropy, the tensor-power rate of *Entropy Rates and Tensor Powers on an Informational Sector*, and the exponential decay rate of atypical measurement statistics. For noncommuting states the general quantum Sanov statement is not the classical one on the full state space; the statement above concerns the measured distribution of a fixed POVM.

## Summary

| object | formula |
|---|---|
| Cramér rate | $I(x)=\sup_t(tx-\Lambda(t))$ |
| finite-alphabet Sanov rate | $D(q\|p)=\sum_a q(a)\ln(q(a)/p(a))$ |
| measurement probabilities | $p_a=\tau(E_a\rho)$ |
| diagonal relative entropy | $S(\sigma_q\|\rho)=D(q\|p)$ |
| relative-entropy rate | $\lim_n \frac1n S(\rho^{\otimes n}\|\sigma^{\otimes n})=S(\rho\|\sigma)$ |

## Further Reading

- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The relative entropy and data processing.
- [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html). Tensor powers and product states.
- [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html). The relative-entropy rate.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). Outcome probabilities and POVMs.
- [Large Deviations and the Rate Function](large-deviations-and-the-rate-function.html). The classical Part V treatment of Cramér and Sanov.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The overview of the lifts.
