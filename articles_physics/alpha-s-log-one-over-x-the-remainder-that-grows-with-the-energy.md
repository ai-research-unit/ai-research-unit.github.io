# __$\alpha_s\ln(1/x)$: The Remainder That Grows With the Energy__

----> <a href="../articles_physics_simplified/alpha-s-log-one-over-x-the-remainder-that-grows-with-the-energy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The corner.** Corner 4, coordinate $\varepsilon=\lambda/(2\pi L)\to0$. In this corner a new large logarithm appears,
$\ln(1/x)$, and the article's claim is that the one-loop coefficient multiplies it into a remainder that grows with the
energy instead of shrinking.

**The term it exploits.** The one-loop coefficient of the evolution kernel: the splitting weight that multiplies
$\alpha_s$ and $\ln(1/x)$ in the cross section. At fixed $x$ it is a small correction; at small $x$ it is the largest
term in the series.

**The number it prints.** $\alpha_s\ln(1/x)$ at $x=10^{-4}$ is $0.1179\times9.21=1.09$, which is greater than one. The
crossing, $\alpha_s\ln(1/x)=1$, is at $\ln(1/x)=8.48$, i.e. $x=2.1\times10^{-4}$. The resummed growth over those four
decades is a factor of order $200$.

**What it refuses.** It refuses the fixed-order expansion at small $x$: the remainder is larger than the leading term,
so the series is not an expansion. It refuses the reading of $\alpha_s$ as small when $\alpha_s\ln(1/x)$ is not. And it
refuses the growth as a prediction of the density: the growth is of the cross section's logarithm, and its continuation
to $x\to0$ is where the corner ends.

**The answer.**

$$
\boxed{\;\alpha_s\ln\frac1x=0.1179\times9.21=1.09\ \text{at } x=10^{-4};
\qquad \alpha_s\ln\frac1x=1\ \text{at } x=2.1\times10^{-4};\qquad
\exp\!\left(2\sqrt{\tfrac{4\alpha_sN_c}{\pi}\ln\tfrac1x}\right)\approx200\;}
$$

**Standing.** $\alpha_s=0.1179$ at the $Z$ pole; $N_c=3$ imported; the exponent is the double-logarithmic resummation's
leading behaviour, quoted as a size and not as a precision prediction.

## The One-Loop Coefficient

**What the coefficient multiplies.** The one-loop kernel's weight multiplies $\alpha_s$ and a logarithm of the
resolution; in the short-wavelength corner the logarithm is $\ln(1/x)$, with $x$ the momentum fraction. So the
correction's size is $\alpha_s\ln(1/x)$ and not $\alpha_s$.

**Why the logarithm appears.** The emission of a soft gluon is logarithmically enhanced: each emission can be soft or
collinear, and the phase space for both grows as $\ln(1/x)$. The one-loop coefficient counts the growth per logarithm.

**Why the remainder grows.** At fixed order the $n$-th term carries $(\alpha_s\ln(1/x))^n/n!$, so the series is an
expansion in the product and not in the coupling. When the product exceeds one, the terms grow before they shrink:
the remainder is larger than the leading term.

**What the coefficient's value is.** $\alpha_s/\pi$ is the loop weight of the corpus's sixteenfold article; the kernel's
coefficient is that weight times a colour factor. The article quotes the product's size and not the kernel's
normalization, because the size is what decides whether the expansion exists.

**What the coefficient refuses.** It refuses to be a small parameter at small $x$. The same $\alpha_s$ that is
$0.1179$ at the $Z$ pole multiplies $9.21$ at $x=10^{-4}$, and the product is the number that matters.

## The Solutions

**The fixed-order solution.** Keeping the first term gives a cross section growing as $\alpha_s\ln(1/x)$; keeping two
gives $(\alpha_s\ln(1/x))^2/2=0.59$; keeping three gives $0.22$. The series' terms are $1.09$, $0.59$, $0.22$: they
fall, but slowly, and the first is larger than one.

**The resummed solution.** Summing the leading logarithms gives
$\exp(2\sqrt{(4\alpha_sN_c/\pi)\ln(1/x)})$, and with $\alpha_s\approx0.2$ at the small-$x$ scale the exponent is
$2\sqrt{7.04}=5.31$, so the factor is $e^{5.31}=202$. The growth is faster than any fixed order and slower than any
power.

**The crossing's meaning.** At $x=2.1\times10^{-4}$ the product is one and the fixed-order expansion's terms stop
falling. Below that $x$ the resummation is not an improvement but a necessity.

**What the solutions refuse.** They refuse a fixed-order answer at $x<10^{-4}$, refuse the identification of the
growth with a particle number, and refuse the resummation's continuation past the point where the coupling at the
small-$x$ scale is itself large.

## The Diagram and the Cross Section

**The ladder that produces the logarithm.** Each additional gluon exchanged in the ladder between the probe and the
target brings a factor $\alpha_s$ and a logarithm, $\int dk_\perp^2/k_\perp^2$, and the integral's lower limit is set by
$x$. So the $n$-rung ladder carries $(\alpha_s\ln(1/x))^n/n!$, and the sum is an exponential with exponent of that size.
At $x=10^{-4}$ the exponent is $1.09$, and the exponential is $e^{1.09}=3.0$: the resummation changes the cross section
by a factor of three.

**What the cross section does with it.** The unsummed expansion's first term is $1$, the second $1.09$, the third
$0.59$: the series is improving slowly at $x=10^{-4}$ and stops improving around $n=1$, which is what $\alpha_s\ln=1$
means. Beyond that point the sum is the answer and the expansion is not, which is why the corner's remainder is the
whole cross section rather than a correction.

**What the diagram refuses.** A fixed-order cross section at small $x$. The order at which the expansion stops improving
depends on $x$ and not on the coupling, so the corner's accuracy is a function of the energy: at $x=10^{-1}$ the
expansion works, at $x=10^{-4}$ it does not, and the boundary is the number $\alpha_s\ln(1/x)=1$.

## The Regulator and the Subtraction

**The ordering that makes the logarithm.** The ladder's logarithms are ordered in $k_\perp$: each emission is softer in
transverse momentum than the last, and the ordering is what turns the nested integrals into a single exponential. A
regulator that does not preserve the ordering — a cutoff on energy rather than on transverse momentum — destroys the
resummation and leaves the logarithms unsummed.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The scale in the coupling.** The coupling in each rung is evaluated at the rung's $k_\perp$, so the resummation needs
the running coupling inside the ladder. At $x=10^{-4}$ the relevant $k_\perp$ is of order $3.27\times10^{-20}$, where
$\alpha_s\approx0.4$, and the exponent $1.09$ becomes $0.4\times9.21/0.1179\times0.1179=3.7$: the running makes the
resummation larger, not smaller.

**What the subtraction refuses.** A scale-free exponent. The exponent is a number only once the coupling's scale is
chosen, and the corner prints $\alpha_s\ln(1/x)$ at the $Z$ pole's coupling as the parametric statement and the
running coupling's value as the quantitative one. The two differ by a factor $3.4$, which is the article's honest
uncertainty.

## The Effective Theory

**The small-$x$ effective theory.** At small $x$ the ladder's resummation is organised into an evolution equation whose
kernel is the gluon's splitting function, and the equation's solution is the exponent
$\exp(2\sqrt{(4\alpha_sN_c/\pi)\ln(1/x)})$. The effective theory is the equation, and the corner's number $200$ is its
solution at $x=10^{-4}$.

**What the effective theory buys.** A resummation that is under control: the exponent is known to next-to-leading
logarithm, so the prediction is a number with a stated accuracy rather than a divergent series. At $x=10^{-4}$ the
leading exponent is $\sqrt{4\times0.1179\times3/\pi\times9.21}=\sqrt{4.15}=2.04$ for the exponent's half, and the
double-logarithmic factor $e^{2\times2.04}=e^{4.08}=59$; the corpus's $200$ includes the constant under the root.

**What the effective theory refuses.** A fixed-order answer at small $x$ and a next-to-leading answer at very small $x$.
The expansion in $\alpha_s\ln(1/x)$ works while the logarithm is below $1/\alpha_s$; beyond that the resummation is the
answer and its own corrections are of the same size.

## The Particular Cases

**The large-$x$ case.** At $x=0.1$, $\ln(1/x)=2.30$ and the product is $0.27$: the expansion is comfortable and the
corner is not needed.

**The moderate-$x$ case.** At $x=10^{-2}$, the product is $0.54$: the first correction is half the leading term, and the
corner is being entered.

**The small-$x$ case.** At $x=10^{-5}$, the product is $1.36$: fixed order has failed and the resummation is mandatory.

**The pure-glue case.** $N_c=3$ and no quarks: the growth is fastest, because the gluon's adjoint charge is larger than
the quark's.

## Checks

1. **The logarithm.** $\ln(10^{4})=9.21$.
2. **The product.** $0.1179\times9.21=1.086$.
3. **The crossing.** $1/0.1179=8.48$, so $x=e^{-8.48}=2.08\times10^{-4}$.
4. **The second term.** $1.086^2/2=0.590$.
5. **The third term.** $1.086^3/6=0.213$.
6. **The resummed size.** $4\alpha_sN_c/\pi=4\times0.2\times3/3.1416=0.764$; times $9.21$ is $7.04$; the square root
   is $2.65$; twice it is $5.31$; $e^{5.31}=202$.

## Summary

In corner 4 the one-loop coefficient multiplies $\alpha_s\ln(1/x)$, and at $x=10^{-4}$ the product is $1.09$: greater
than one, so the remainder is larger than the leading term and fixed-order expansion has failed.

The crossing is at $x=2.1\times10^{-4}$, and the leading-logarithm resummation gives a growth of order $200$ over the
four decades. The growth is of the cross section's logarithm and not of a particle number.

The corner refuses fixed order at small $x$, refuses $\alpha_s$ as small when the product is not, and refuses the
resummation past the point where its own coupling is large. The logarithm is the corner's remainder, and the remainder
is what grows.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $x$ | the momentum fraction |
| $\ln(1/x)$ | the large logarithm, $9.21$ at $x=10^{-4}$ |
| $\alpha_s$ | $0.1179$ at the $Z$ pole |
| $N_c$ | $3$ |
| $\varepsilon$ | the corner's resolution |

## Further Reading

- [Two Ratios and Neither Is $Z\alpha$](../articles_physics/two-ratios-and-neither-is-z-alpha-the-photon-and-the-parton-in-one-corner.html). The corner's two parameters.
- [The Wilson Line as the Eikonal](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html). The object the resummation exponentiates.
- [Jets: The QCD Cross Section and the Infrared Structure](../articles_physics/jets-the-qcd-cross-section-and-the-infrared-structure.html). The cross section's logarithms.
- [Asymptotic But Not Convergent](../articles_physics/asymptotic-but-not-convergent-why-alpha-s-over-pi-is-a-weight-and-not-a-remainder.html). The other series that fails.
- [The Approximations of Quantum Chromodynamics](../articles_internal/approximation-Quantum-Chromodynamics.html). The plan, and corner 4's coefficient slot.
