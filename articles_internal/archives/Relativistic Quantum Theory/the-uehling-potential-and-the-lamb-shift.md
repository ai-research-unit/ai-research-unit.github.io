# __The Uehling Potential and the Lamb Shift__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-uehling-potential-and-the-lamb-shift_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The vacuum polarisation makes the Coulomb potential steeper inside a Compton wavelength, and because that correction acts only on $s$-states it lifts the $2s$–$2p$ degeneracy. That lift is the **Lamb shift**, and the model produces it from the same loop that produces the running.

**Why the static limit is a different article from the scattering one.** Because the vacuum polarisation's $k$-dependence is what matters. At $k^{2}\to0$ the loop is a constant; at $k^{2}\sim m^{2}$ it is a logarithm; and the potential is the Fourier transform of the whole function. 5.1 computed the divergence; this article computes the finite $k$-dependence's consequence.

**Why the Lamb shift is the model's sharpest quantitative test.** Because it is a measured number — $1.4283\times10^{-34}$ for the $2s_{1/2}$–$2p_{1/2}$ splitting — and the model's loops contribute to it. The article's job is to say which part the model's loops produce and which part they do not.

**What the article does not do.** It does not compute the full QED Lamb shift — the corpus's QED articles have the vertex correction — and it does not discuss the proton's finite size. It computes the Uehling potential, its matrix elements, and its share of the shift.

**Standing.** The vacuum polarisation of 5.1, the non-relativistic limit, and the model's two carriers.

## The Uehling Potential

**The definition.** The potential is the Fourier transform of the static limit of the photon propagator's correction:

$$
V(r)=-\frac{q^{2}}{4\pi r}\Bigl[1+\frac{2\alpha}{3\pi}\int_1^{\infty}\mathrm{d}u\,e^{-2mru}\Bigl(1+\frac{1}{2u^{2}}\Bigr)\frac{\sqrt{u^{2}-1}}{u^{2}}\Bigr].
$$

**Why the integral has that form.** Because the vacuum polarisation's spectral representation is an integral over the pair-production threshold, and the static limit sets the photon's energy to zero. The integral's lower limit is the threshold $u=1$, i.e. $k^{2}=4m^{2}$.

**Why the correction is negative at short range.** The bracket is greater than one for small $r$, so the potential is deeper. The screening is *anti*-screening in the Uehling sense: the vacuum polarisation makes the charge larger at short distances, and the potential is correspondingly steeper.

**Why the correction falls exponentially.** The integral's $e^{-2mru}$ gives a range $r\sim1/(2m)$, the Compton wavelength. Inside it the correction matters; outside it is exponentially small. That is the statement that the vacuum polarisation is a short-distance effect.

**The two carriers' contributions.** The fermion's loop gives the integral above with $m=m_{1/2}$; the scalar's gives the same with $m=m_0$ and a coefficient one quarter as large. The total is the sum, and the article's numbers use the fermion's alone because the scalar's mass is unknown.

## The Matrix Element

**The shift.** $\Delta E_{n\ell}=\langle n\ell|V_{\text{Uehling}}|n\ell\rangle$.

**Why only $s$-states.** Because the correction's range is the Compton wavelength, and only $\ell=0$ wavefunctions have a nonzero value at the origin. For $\ell>0$ the wavefunction vanishes there, and the correction's overlap is suppressed by $(m r)^{2\ell}$.

**The $s$-state result.**

$$
\Delta E_{ns}=\frac{4\alpha^{2}}{3\pi}\frac{m^{2}c^{4}}{n^{3}}\Bigl(\ln\frac{1}{m r_0}+\text{const}\Bigr),
$$

with $r_0$ a short-distance cutoff.

**Why the log appears.** Because the correction's short-distance part is a log of the cutoff, and the cutoff is the scale at which the effective potential's description fails. The log is the model's statement that the shift is a *short-distance* effect, and its coefficient is the model's prediction.

**Why the constant is scheme-dependent.** The constant depends on the cutoff's definition and on the short-distance physics. The *coefficient* of the log is scheme-independent, and it is the model's prediction. The article keeps the two apart, as 5.2 did for the mass.

## The Lamb Shift

**The measured number.** $\Delta E(2s_{1/2}-2p_{1/2})=1.4294\times10^{-34}$.

**The two contributions.** The vacuum polarisation's Uehling term and the vertex correction. The two are the same order in $\alpha$ and have **opposite signs**: the Uehling term is negative for the $2s$ state's energy and the vertex correction is positive, and their sum is the measured $1.4283\times10^{-34}$.

**Why the two have opposite signs.** Because they are different physical effects: the Uehling term is the charge's screening and the vertex correction is the electron's own field's response. The two are the same loop's two halves, and their signs are fixed by their definitions.

**Why the article does not attribute the whole $1.4283\times10^{-34}$ to the model.** Because the vertex correction is the larger part, and it is not the Uehling term's subject. The article's claim is that the model's Uehling term is *one* of the two, with a definite sign and magnitude, and that the sum is the measured number.

**What the model's scalar would add.** A scalar loop of mass $m_0$ would add a Uehling term one quarter as large, with the same sign. If $m_0$ were light, the shift would be measurably different; the model's prediction is the conditional "if there is a light charged scalar, the Lamb shift is larger by a quarter of the fermion's Uehling term".

## Why the Shift Is a Test

**The precision.** The Lamb shift is measured to kilohertz accuracy, and the theory is computed to the same accuracy. The comparison is one of physics' most precise, and any new light charged particle would show up as a discrepancy.

**What the model predicts.** The model predicts the Uehling term's coefficient exactly, and it predicts that the scalar's addition is a quarter of it. If the scalar's mass is above the electron's, the addition is a small correction; if it is below, the model is excluded by the measurement. The exclusion is the model's test, and it is a *sharp* test because the coefficient is fixed.

**Why the test is not a confirmation.** Because the model's scalar mass is a free parameter (1.2). The measurement constrains $m_0$ from below; it does not confirm a value. The article's statement is the constraint and not a success.

**What the corpus's *Lamb Shift* article does.** It computes the full QED shift and compares with experiment. This article isolates the Uehling part and states the model's addition, and the two articles' scopes are different.

## The Static Limit and the Running

**The relation.** The Uehling potential is the Fourier transform of the vacuum polarisation at spacelike momenta, and the running coupling is the same function at different scales. The two are the same loop in two kinematic regimes.

**Why the potential's sign and the running's sign agree.** The potential is steeper at short range, which is the statement that the charge is larger at short distances, which is the statement that $b>0$. The three statements are one, and the article's consistency check is that its sign matches 6.2's.

**Why the running is not the potential.** The running is a statement about a *coupling* at a scale; the potential is a statement about a *force* at a distance. The two are related by the Fourier transform and are not identical, and a reader who conflates them will mis-state the screening.

**What the static limit omits.** The magnetic corrections and the retardation. The potential is the $k^{0}=0$ limit, and the full amplitude has the magnetic parts that 4.3's Compton scattering uses. The static limit is a projection and not the whole amplitude.

## The Integral, Written Out

**The spectral form.** The vacuum polarisation's imaginary part is the pair-production rate, and its real part is the dispersion integral over that rate. The Uehling integral is the dispersion integral evaluated at spacelike momentum, and its variable $u$ measures the pair's invariant mass in units of twice the constituent's.

**The integrand's three factors.** $\sqrt{u^{2}-1}$ is the two-body phase space; $1+1/(2u^{2})$ is the vertex's spin structure, the fermion's numerator's trace; and $e^{-2mru}$ is the propagator's spatial falloff. The product is the correction's spectral density, and the article's integral is its Fourier transform.

**The spin factor's origin.** For the scalar the factor is $1$, and for the fermion it is $1+1/(2u^{2})$. The difference is the Dirac trace's momentum dependence, and the factor's large-$u$ limit is one: far above threshold the two carriers' spectral densities agree.

**The transform's evaluation.** The integral's small-$r$ expansion gives the log, and its large-$r$ expansion gives the exponential. The two expansions are the short- and long-distance faces of the same integral, and the article's two regimes are them.

**The coefficient's units.** The bracket's coefficient $2\alpha/3\pi$ is dimensionless, and the whole correction is a fraction of the Coulomb potential. The fraction's smallness is the fine-structure constant's, and its logarithm's largeness at short distances is what makes the correction measurable.

**The check against the running.** The potential's derivative at short distance is the charge's value at that scale, and the derivative's sign is 6.2's $b$. The check is that the two signs agree, and the agreement is the article's consistency condition.

## The Lamb Shift's Bookkeeping

**The three contributions.** The Uehling term, the vertex correction, and the electron's anomalous magnetic moment's term. The three are the same order in $\alpha$, and their sum is the measured shift.

**The signs.** The Uehling term lowers the $s$-state's energy; the vertex correction raises it; the magnetic term's sign depends on the state's $j$. The measured shift is the sum, and the sum's positivity is the vertex correction's dominance.

**The magnitudes.** In units of the shift, the Uehling term is about $-3.6485\times10^{-36}$, the vertex correction about $+1.3743\times10^{-34}$, and the magnetic term the remainder. The numbers are QED's, and the article quotes them to show that the Uehling term is a small part with a definite sign.

**The model's addition.** A scalar of mass $m_0$ adds a Uehling term one quarter as large. If $m_0$ is light, the addition is measurable; if heavy, it is not. The model's prediction is the conditional, and the condition is 1.2's unknown parameter.

**The proton's size.** The measured shift includes a contribution from the proton's charge radius, and the contribution is the reason the shift is used to *measure* the radius. The model's Uehling term does not depend on the radius, and the article's isolation of it is the reason the term is a clean prediction.

**The renormalisation's role.** The Uehling term is finite after the charge's renormalisation, and the finiteness is the statement that the potential's correction is a physical effect. No counterterm of 6.1's list is the Uehling term's; the term is the finite part of the vacuum polarisation's effect on the static potential.

## The Reader's Objections

**"Why does screening make the potential steeper rather than shallower?"** Because the polarisation's effect at short distances is *anti*-screening: the virtual pairs' charges are oriented by the test charge and add to it rather than shield it. The naive "screening" picture is the long-distance limit's, and the article's correction is the short-distance one.

**"Why only $s$-states?"** Because the correction's range is the Compton wavelength and the $\ell>0$ wavefunctions vanish at the origin. The overlap integral is suppressed by $(mr)^{2\ell}$, and for the $2p$ state the suppression is enough to make the correction negligible.

**"Is the log's coefficient scheme-independent?"** Yes. The log multiplies the correction's short-distance part, and its coefficient is fixed by the anomalous dimension. The constant is scheme-dependent, and the article separates the two as 5.2 did for the mass.

**"Does the scalar's loop change the sign?"** No. The scalar's contribution has the same sign and a quarter of the magnitude, so the total is still negative. The addition makes the potential steeper, and the sign's persistence is the statement that both carriers screen the same way.

**"Why is the Lamb shift a test of the model rather than of QED?"** Because the model's prediction includes the scalar's quarter. The QED part is a test of QED; the *difference* between the model's prediction and QED's is the scalar's contribution, and that difference is the model's testable content.

## Against the Display

**The display's Lamb shift.** The Standard Model's computation includes the same three contributions plus the weak bosons' and the hadronic vacuum polarisation's. The model's is the QED part plus the scalar, and the missing pieces are the display's scope.

**What the model's prediction shares with the display's.** The Uehling term's coefficient, the log's structure and the $s$-state selection are all QED's, and the model inherits them. The inheritance is the reason the model's prediction is credible: it is not a new formula but a known one with one added term.

**What the model cannot say.** It cannot predict the shift's absolute value without the scalar's mass, and it cannot include the hadronic part. The article's claim is the Uehling term's coefficient and the scalar's quarter, and the claim's modesty is its precision.

## Summary

The Uehling potential is the vacuum polarisation's Fourier transform: steeper inside a Compton wavelength, exponentially small outside. Only $s$-states feel it, and the $2s$–$2p$ lift is the Lamb shift. The Uehling term is one of the shift's two contributions, the vertex correction is the other, and they have opposite signs. The model's scalar adds a quarter of the fermion's term, and the measurement constrains its mass from below.

## Summary of Notation

| symbol | meaning |
|---|---|
| $V(r)$ | the Uehling potential |
| $\alpha=q^{2}/4\pi$ | the fine-structure constant |
| $\Delta E_{n\ell}$ | the energy shift |
| $r_0$ | the short-distance cutoff |
| $1.4283\times10^{-34}$ | the measured $2s_{1/2}$–$2p_{1/2}$ splitting |

## Further Reading

- *Vacuum Polarisation for One Abelian Charge*, the loop this article Fourier-transforms.
- *The Running of the Charge and the Two Thresholds*, the same loop at other scales.
- *The Euler–Heisenberg Action*, the same loop at strong fields.
- *Lamb Shift*, the corpus's full QED treatment.
