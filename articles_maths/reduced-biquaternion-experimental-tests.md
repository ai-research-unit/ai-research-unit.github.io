# __Reduced Biquaternion Experimental Tests__

## Introduction

This article collects the **operational predictions** of the reduced biquaternion informational theory: the quantities that an experiment can measure on a two-level classical system, and the tests that distinguish the reduced biquaternion model from the other finite-dimensional models.

**The results.**
1. **The measurable objects.** The states are the Bernoulli laws $\rho(p)$; the observables the effects $e=(e_+,e_-)\in[0,1]^{2}$; the outcome probabilities the Born weights $p e_++(1-p)e_-$.
2. **The idempotent measurement.** The projective measurement gives the distribution $(p,1-p)$; a second measurement in the same basis reproduces the same distribution (the non-disturbing property): a testable repetition.
3. **The two-outcome test.** A general POVM gives the distribution $(pe_++(1-p)e_-,\ \dots)$: a family of affine functions of $p$: the test is the linearity in $p$ of the outcome probabilities (the "no-interference" test).
4. **The no-interference test.** In the reduced (commutative) model the outcome probability is affine in the state parameter: $\partial_p^2 P=0$; the matrix case has the quadratic (interference) terms: the test distinguishes the commutative from the non-commutative models.
5. **The channel test.** The channels are the stochastic matrices; the test of a channel is the stochasticity and the mixing: the image of the segment; the reversible channels are the permutations: the test of the reversibility.
6. **The entropy test.** The entropy is the binary Shannon entropy; the test $D(p\|\tfrac12)=1-H(p)$; the additivity $H(\rho_1\otimes\rho_2)=H(\rho_1)+H(\rho_2)$.
7. **The correlation test.** For the copy distribution $\tfrac12(\delta_{00}+\delta_{11})$ the correlators $\langle\sigma_z\otimes\sigma_z\rangle$ equal $\pm1$: perfect classical correlation; a Bell test on such a model always satisfies the classical bound (no violation).
8. **The Bell test.** In the reduced algebra the CHSH value is $\le2$: the model is local and classical; a measured violation ($S>2$) excludes the reduced model.
9. **The discord test.** The discord vanishes: the test $D=0$ for all states; a measured positive discord excludes the reduced model.
10. **The interpretation.** The reduced model is the classical two-level model: affine statistics, non-disturbing idempotent measurement, stochastic channels, classical correlations, zero discord; the experimental tests are the tests of classicality.

**The warning.** The model is a commutative algebra with a distinguished idempotent basis; the tests are stated in terms of the outcome statistics; the conclusion "the model is classical" is an empirical one: a violation of the affine law or of the CHSH bound excludes it.

**The boundaries.** The measurements: *Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone*; the entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the general theory: *Experimental Tests of Finite-Dimensional Informational Theories*.

**Notation.** $p$ the state parameter; $e$ the effect; $S_{\mathrm{CHSH}}$ the Bell value; $D$ the discord.

## The Operational Predictions

**Theorem (affine statistics).** For every POVM and every state: the outcome probability is affine in $p$: $P(y)=p\,e_{y+}+(1-p)e_{y-}$; the second derivative in $p$ vanishes.

*Proof.* The Born weight formula (*Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone*).

**Theorem (the repetition test).** The idempotent measurement is non-disturbing: the state after the measurement equals the state before; the sequence of two idempotent measurements gives identical outcomes with probability $1$.

*Proof.* The state is diagonal in the idempotent basis.

## The Distinguishing Tests

**Theorem (the Bell bound).** For the register and the binary observables $\sigma_z$ on each factor: $\langle\sigma_z\otimes\sigma_z\rangle=2p_{++}+2p_{--}-1$? — in terms of the atomic probabilities: $\sigma_z(\sigma)=(-1)^{\sigma}$: $\langle\sigma_z\otimes\sigma_z\rangle=\sum_\sigma(-1)^{\sigma_1+\sigma_2}p_\sigma\le1$; the CHSH value with any local observables is $\le2$: the reduced model is local.

*Proof.* The classical bound of the CHSH inequality for the local hidden-variable model.

**Theorem (the discord vanishes).** For every state of the two-factor register, $D=0$; a measured $D>0$ excludes the reduced model.

*Proof.* *Reduced Biquaternion Accessible Information and Discord*.

**Theorem (the affine test).** A measured outcome probability with a non-vanishing second derivative in $p$ excludes the reduced model; the matrix case has such terms.

*Proof.* The previous affine theorem.

## Summary

| test | reduced prediction |
|---|---|
| outcome statistics | affine in $p$ |
| repetition | idempotent measurement non-disturbing |
| channels | stochastic matrices; reversible = permutations |
| correlations | CHSH $\le2$; perfect classical correlation |
| discord | $0$ |
| entropy | binary Shannon; additive |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $S_{\mathrm{CHSH}}$ | the Bell value | this article |
| $D$ | the discord | *Reduced Biquaternion Accessible Information and Discord* |

## Further Reading

- [Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone](reduced-biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the statistics.
- [Reduced Biquaternion Accessible Information and Discord](reduced-biquaternion-accessible-information-and-discord.html), for the discord.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html).
