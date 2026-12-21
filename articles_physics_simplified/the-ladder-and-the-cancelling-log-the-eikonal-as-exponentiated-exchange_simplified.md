# __The Ladder and the Cancelling Log: The Eikonal as Exponentiated Exchange__ (simplified)

----> <a href="../articles_physics/the-ladder-and-the-cancelling-log-the-eikonal-as-exponentiated-exchange.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eikonal amplitude is the ladder of ordered exchanges: $n$ rungs give $(i\chi)^{n}/n!$, and the sum is $e^{i\chi}$. Each rung carries the same infrared logarithm, so the $n$-rung log is $n$ times the one-rung's, and the exponentiation converts that growth into the phase. Inside the amplitude the log is reorganised, not removed; in the inclusive rate the same log cancels against the real emission at every order.

$$
\boxed{\;
\mathcal M_{\mathrm{eik}}=\sum_{n=0}^{\infty}\frac{(i\chi)^{n}}{n!}=e^{i\chi},
\qquad
\chi=4\pi Z\alpha_u\ln\frac{b_0}{b},
\qquad
n\chi\ \text{from the }n\text{-rung ladder},\ \frac{1}{n!}\ \text{from the ordering}
\;}
$$

## The Load-Bearing Ideas

### 1. The rungs and their logs

| rung count | amplitude | logarithm |
|---|---|---|
| 1 | $i\chi$ | $\ln(b_0/b)$ |
| 2 | $(i\chi)^{2}/2$ | $2\ln(b_0/b)$ |
| $n$ | $(i\chi)^{n}/n!$ | $n\ln(b_0/b)$ |

The $1/n!$ counts the orderings of the rungs along the ray; in the eikonal limit the ordering is the only distinction between diagrams that differ by exchanging two soft rungs, so the $1/n!$ is a count and not a convention.

### 2. What "cancelling" means

The word covers two statements. In the amplitude, a naive sum of ladders gives $\sum_n n\ln(b_0/b)$, which diverges with $n$; the exponentiation gives $\exp(i\chi)$, whose logarithm is $\chi$ once, so the log's growth with $n$ is compensated by the factorial and the log is moved into the exponent. In the inclusive rate, the same log appears in the real emission with the opposite sign and cancels there order by order. The first is a rearrangement and the second is a cancellation, and reading either as "the log is zero" gets both wrong.

### 3. The amplitude and the observable

$|e^{i\chi}|^{2}=1$ for a pure phase, so the ladder alone gives no cross section. The observable is the transverse Fourier transform of $e^{i\chi}$, which is where the previous article's Rutherford result comes from. The exponentiation is the amplitude's structure; the transform is the measurement.

### 4. The regulator

Each rung's logarithm is cut at $b_0$, the same for every rung, because all the exchanges are soft and the ray is fixed. That common cutoff is what makes the $n$-rung log exactly $n\chi$. The ultraviolet is cut by the eikonal's resolution, not by the mass. No counterterm is needed: the divergence is a constant of phase.

### 5. The applications

Multiple scattering in a foil: the exponentiated phase gives a Gaussian angular profile whose width is the phase's variance. Phase accumulation in a thick target: phases add along the path. Interference of two paths: the visibility is the exponential's modulus. Each application is the ladder's, and all of them fail at large angle, where the exchanges are no longer ordered along one ray.

### 6. The boundary with the next article

The ladder is the virtual part. The next article computes the one-loop real-virtual cancellation and shows that what survives it is the double log $2\pi\alpha_u\ln^{2}(E/\Delta E)$; the single log is cancelled at every order. The bookkeeping is therefore threefold: reorganised in the amplitude, cancelled in the rate, resummed in the Sudakov factor.

## The Ladder

| term | value |
|---|---|
| $n$-th ladder | $(i\chi)^{n}/n!$ |
| sum | $\exp(i\chi)$ |
| virtual log's sign | negative |
| real log's sign | positive |
| sum of the two | finite, the remainder |
| convergence | $2\pi Z\alpha_u\ln\ll1$ |

### 7. Where the cancellation comes from

The real emission's log comes from the emitted photon's phase space and the virtual correction's from a loop's momentum; both are the same soft integral with opposite signs, and a Ward identity makes them cancel at leading logarithm. The remainder is what the double-log article computes.

### 8. Why the exponential rather than a truncation

The ladder's successive exchanges are independent at small wavelength, so their contributions multiply and the sum is an exponential. Truncating it would lose the phase's nonperturbative $\ln$, which is the reason the eikonal is written as an exponential from the start.

## What the Article Does Not Claim

- It does not claim the log vanishes; it is reorganised.
- It does not claim the ladder is the whole amplitude beyond the eikonal limit.
- It does not cancel real emission against virtual exchange; that is the next article.
- It does not claim the $1/n!$ is arbitrary; it is the ordering's count.

## Five-Sentence Summary

1. The eikonal amplitude is the ladder of ordered exchanges, $e^{i\chi}=\sum_n(i\chi)^n/n!$.
2. Each rung carries the same infrared logarithm, so the $n$-rung log is $n$ times the one-rung's.
3. The exponentiation compensates the log's growth with $n$ via the ordering's $1/n!$, moving the log into the exponent.
4. The observable is the transverse Fourier transform of the phase, not the modulus of the exponential.
5. The real-emission cancellation, at every order and with the opposite sign, is the other sense of the same word and the next article's one-loop statement of it.

## One-Sentence Version

The eikonal is the ladder of ordered soft exchanges, exponentiated because each rung adds the same logarithm and the $1/n!$ counts the orderings, so the logarithm is reorganised into the phase rather than cancelled away.

## What This Simplification Omits

- The conventions preamble, the chain's four links, the regulator's detail, the five applications, the fifteen-item checks list, the notation table and the further reading.

Kept: the rung table and the log counting; the meaning of "cancelling"; the amplitude-versus-observable distinction; the common cutoff; the applications' shape; the boundary with Bloch–Nordsieck and the double log.
