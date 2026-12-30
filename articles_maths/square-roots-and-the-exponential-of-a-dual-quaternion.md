# __Square Roots and the Exponential of a Dual Quaternion__

## Introduction

The power series of a dual quaternion truncate at the dual part because $\varepsilon^2=0$: every analytic function satisfies $f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,df_{q_0}(q_1)$. This article applies the rule to the exponential, the logarithm and the square roots, and to the unit dual quaternions.

## The Exponential

**Definition.** For $q=q_0+\varepsilon q_1$,
$$
\exp q=\sum_{n=0}^{\infty}\frac{q^n}{n!}.
$$

**Theorem.** For every $q=q_0+\varepsilon q_1$,
$$
\exp(q)=\exp(q_0)+\varepsilon\,\operatorname{d}\exp_{q_0}(q_1),
$$
where
$$
\operatorname{d}\exp_{q_0}(q_1)=\int_0^1 e^{(1-s)q_0}q_1e^{sq_0}\,ds
$$
is the derivative of the quaternion exponential in the direction $q_1$.

*Proof.* Expand $(q_0+\varepsilon q_1)^n=q_0^n+\varepsilon\sum_{k=0}^{n-1}q_0^kq_1q_0^{n-1-k}$; divide by $n!$ and sum; the sum is the derivative of the exponential, and the integral formula is the standard Duhamel formula for the derivative.

**Corollary.** $\exp(\varepsilon q_1)=1+\varepsilon q_1$.

**Proposition (the quaternion exponential).** For a quaternion $q_0=a+v$ with $v\neq0$,
$$
\exp(q_0)=e^a\left(\cos|v|+\frac{v}{|v|}\sin|v|\right),
$$
and $\exp(q_0)$ is never zero.

*Proof.* The quaternion exponential series separates into scalar and vector parts; the scalar part is $\sum(-1)^k|v|^{2k}/(2k)!=\cos|v|$ and the vector part is $\sum(-1)^k|v|^{2k}v/(2k+1)!=\sin|v|\,v/|v|$; the modulus is $e^a$, nonzero.

## The Logarithm

**Definition.** For an invertible element $q$ in the domain of the quaternion logarithm,
$$
\log(q_0+\varepsilon q_1)=\log(q_0)+\varepsilon\,(\operatorname{d}\exp_{\log q_0})^{-1}(q_0^{-1}q_1),
$$
where the inverse derivative is taken at $\log q_0$; equivalently $\log q$ is the unique dual quaternion near $\log q_0$ with $\exp(\log q)=q$.

*Proof.* Apply the analytic-function rule $f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,df_{q_0}(q_1)$ to $f=\log$: the dual part is $(\operatorname d\exp_{\log q_0})^{-1}$ applied to the displacement, and the displacement $q_1$ relative to $q_0$ is $q_0^{-1}q_1$ under left multiplication.

**Corollary.** For $q$ a unit dual quaternion sufficiently close to $1$, $\exp$ and $\log$ are mutually inverse, and $\exp$ maps the Lie algebra $\mathbb{H}\oplus\varepsilon\mathbb{H}$ onto a neighbourhood of the identity in $\mathrm{UDQ}$.

## Square Roots

**Theorem.** A dual quaternion $q=q_0+\varepsilon q_1$ has a square root $r=r_0+\varepsilon r_1$ with $r^2=q$ if and only if $q_0$ has a quaternion square root $r_0$ and the linear equation
$$
r_0r_1+r_1r_0=q_1
$$
has a solution $r_1\in\mathbb{H}$. When $r_0$ is a nonzero real scalar $c1$, the solution is unique, $r_1=q_1/(2c)$.

*Proof.* Expand $(r_0+\varepsilon r_1)^2=r_0^2+\varepsilon(r_0r_1+r_1r_0)=q_0+\varepsilon q_1$; compare parts. The linear map $r_1\mapsto r_0r_1+r_1r_0$ is the sum of the left and right multiplication by $r_0$; when $r_0=c1$ it is multiplication by $2c$ and is invertible, giving the displayed solution. In general the equation is solvable exactly when $q_1$ lies in the image of that map.

**Corollary (unit half-angle).** Every unit dual quaternion $q$ in a neighbourhood of $1$ has a square root in the unit dual quaternions, given by
$$
q^{1/2}=\exp\!\left(\tfrac12\log q\right).
$$

*Proof.* $\exp(\tfrac12\log q)^2=\exp(\log q)=q$ because the powers of $\log q$ commute, and the exponential of a unit Lie-algebra element is a unit.

## Summary

The analytic rule $f(q_0+\varepsilon q_1)=f(q_0)+\varepsilon\,df_{q_0}(q_1)$ gives $\exp(q)=\exp(q_0)+\varepsilon\,\operatorname{d}\exp_{q_0}(q_1)$ with the Duhamel integral, and the same rule gives the logarithm. A square root $r_0+\varepsilon r_1$ solves $r_0^2=q_0$ and $r_0r_1+r_1r_0=q_1$; near the identity the unit dual quaternion has the half-angle square root $q^{1/2}=\exp(\tfrac12\log q)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\exp q$ | Exponential |
| $\operatorname{d}\exp_{q_0}(q_1)=\int_0^1 e^{(1-s)q_0}q_1e^{sq_0}ds$ | Derivative of the exponential |
| $\log q$ | Logarithm |
| $q^{1/2}$ | Square root |

## Further Reading

- John Conway and Derek Smith, *On Quaternions and Octonions* (A K Peters, 2003).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
