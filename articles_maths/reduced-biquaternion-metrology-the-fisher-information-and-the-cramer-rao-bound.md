# __Reduced Biquaternion Metrology: the Fisher Information and the Cramér–Rao Bound__

## Introduction

**Metrology** is the estimation of a parameter $\theta$ from measurements of the state $\rho(\theta)$ of the reduced biquaternion algebra. The parameter is a point $p(\theta)$ of the segment; the measurements are the POVMs; the precision is bounded by the Fisher information and the **Cramér–Rao bound**. This article develops the estimation on the reduced segment.

**The results.**
1. **The model.** The state family $\rho(\theta)=\rho(p(\theta))$; the outcome of a POVM $(e_y)$ with probabilities $p_y(\theta)=p(\theta)e_{y+}+(1-p(\theta))e_{y-}$.
2. **The Fisher information.** $F(\theta)=\sum_y\tfrac{1}{p_y}(\partial_\theta p_y)^{2}$; for the idempotent measurement ($e_{y}=$ the idempotents): $F(\theta)=\tfrac{p'(\theta)^{2}}{p(1-p)}$; for a general POVM: $F\le$ the idempotent value.
3. **The statistical distance.** The classical Fisher information is the metric of the segment: $g_{pp}=\tfrac{1}{p(1-p)}$; $F(\theta)=g_{pp}p'(\theta)^{2}$; the metric is the Fisher–Rao metric of the Bernoulli family.
4. **The Cramér–Rao bound.** For any unbiased estimator $\hat\theta$ from $N$ i.i.d. measurements: $\operatorname{Var}(\hat\theta)\ge\tfrac{1}{NF(\theta)}$; the bound is attained asymptotically by the maximum-likelihood estimator.
5. **The idempotent measurement is optimal.** Among the POVMs, the idempotent measurement maximizes the Fisher information: $F_{\text{idem}}\ge F$ for every POVM; the reduction is the monotonicity of the Fisher information under the stochastic map $p\mapsto(p_y)$.
6. **The estimation of the parameter $p$.** For the family $p(\theta)=\theta$: $F(\theta)=\tfrac{1}{\theta(1-\theta)}$; the variance bound $\tfrac{\theta(1-\theta)}{N}$; the Bernstein–von Mises efficiency of the sample frequency.
7. **The two-point discrimination.** The Helstrom-like bound: the optimal error probability of distinguishing $\rho(p)$ and $\rho(q)$: the trace distance $\tfrac12|\tau(\rho(p)-\rho(q))|=|p-q|$; the error exponent $D(p\|q)$ (Chernoff–Stein).
8. **The quantum (non-commutative) comparison.** In the matrix case the Fisher information is the Bures/SLD Fisher information and the bound is the quantum Cramér–Rao; here the classical Fisher information is the bound and is attained by the idempotent measurement.
9. **The multiparameter case.** For several parameters, the Fisher information matrix is the Hessian of the relative entropy; the Cramér–Rao bound is the inverse matrix; in the reduced segment the parameter is one-dimensional.
10. **The interpretation.** The idempotent measurement is the optimal measurement for the estimation of any parameter of the segment; the precision is $\tfrac{1}{\sqrt{NF}}$; the Fisher information is the curvature of the relative entropy.

**The warning.** The Fisher information depends on the parameterization: the invariant quantity is the Fisher–Rao metric $g_{pp}=\tfrac{1}{p(1-p)}$; the Cramér–Rao bound is attained only asymptotically.

**The boundaries.** The measurements: *Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone*; the large deviations: *Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution*; the general theory: *Quantum Metrology: the Fisher Information and the Cramér–Rao Bound*.

**Notation.** $\theta$ the parameter; $p(\theta)$; $F(\theta)$ the Fisher information; $\hat\theta$ the estimator; $N$ the number of measurements.

## The Fisher Information

**Definition.** $F(\theta)=\sum_y\tfrac{(\partial_\theta p_y(\theta))^{2}}{p_y(\theta)}$ for the POVM $(e_y)$.

**Theorem (the idempotent value).** For the idempotent measurement: $F(\theta)=\tfrac{p'(\theta)^{2}}{p(\theta)(1-p(\theta))}$; for a general POVM: $F(\theta)\le$ this value.

*Proof.* The idempotent outcome $p_1=p(\theta)$; the derivative; the monotonicity of the Fisher information under the stochastic map $p\mapsto(p_y)$ (the data processing for the Fisher information).

**Theorem (the metric).** The Fisher–Rao metric of the segment is $g_{pp}=\tfrac{1}{p(1-p)}$; the Fisher information is $F=g_{pp}p'^{2}$; the distance is the Fisher–Rao distance $2\arcsin\sqrt q$? — the Hellinger/Fisher–Rao distance between $p,q$: $\arccos\sqrt{pq}+\sqrt{(1-p)(1-q)}$.

*Proof.* The second derivative of the relative entropy; the standard Fisher–Rao geometry of the Bernoulli family.

## The Cramér–Rao Bound

**Theorem (the bound).** For $N$ i.i.d. measurements and an unbiased estimator: $\operatorname{Var}(\hat\theta)\ge\tfrac{1}{NF(\theta)}$; the maximum-likelihood estimator attains the bound asymptotically.

*Proof.* The Cauchy–Schwarz inequality applied to the score function; the asymptotic normality of the maximum-likelihood estimator.

**Theorem (the efficiency).** The sample frequency $\hat p=\tfrac1N\#\{1\}$ has variance $\tfrac{p(1-p)}{N}=\tfrac{1}{NF}$: it is efficient for the parameter $p$.

*Proof.* The binomial variance; the Fisher information $\tfrac{1}{p(1-p)}$.

## The Two-Point Discrimination

**Theorem (the trace distance).** $\tfrac12\|\rho(p)-\rho(q)\|$ in the reduced algebra is $|p-q|$; the optimal error probability of the symmetric discrimination is $\tfrac12(1-|p-q|)$? — the Helstrom bound in the classical case: $P_{\mathrm{err}}=\tfrac12(1-\|p-q\|_1)$ with $\|p-q\|_1=2|p-q|$: $P_{\mathrm{err}}=\tfrac12-|p-q|$? — with the total variation distance $|p-q|$: $P_{\mathrm{err}}=\tfrac12(1-|p-q|)$.

*Proof.* The Neyman–Pearson test of two distributions: the error is the minimum of the two tail masses.

**Theorem (the Chernoff exponent).** The optimal asymptotic exponent of the discrimination error is the Chernoff information $-\ln\inf_{s}\sum_jp_j^{1-s}q_j^{s}$; the Stein exponent is $D(p\|q)$.

*Proof.* The Chernoff–Stein lemma (*Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution*).

## Summary

| object | reduced |
|---|---|
| Fisher information | $F=\frac{p'^2}{p(1-p)}$; max at the idempotent measurement |
| metric | $g_{pp}=\frac{1}{p(1-p)}$ |
| Cramér–Rao | $\operatorname{Var}\hat\theta\ge\frac{1}{NF}$ |
| efficiency | the sample frequency |
| discrimination | $P_{\mathrm{err}}=\frac12(1-|p-q|)$; exponent Chernoff |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $F(\theta)$ | Fisher information | this article |
| $\hat\theta$ | estimator | this article |
| $N$ | number of measurements | this article |

## Further Reading

- [Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone](reduced-biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the POVMs.
- [Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution](reduced-biquaternion-large-deviations-sanov-and-the-empirical-distribution.html), for the exponents.
- [Large Deviations and the Rate Function](large-deviations-and-the-rate-function.html).
