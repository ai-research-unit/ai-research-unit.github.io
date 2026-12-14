# __The Coulomb Phase Exact in $2\pi Z\alpha_u$: The Eikonal That Reproduces Rutherford__

----> <a href="../articles_physics_simplified/the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Solutions* slot of the short-wavelength corner, and its question is what the eikonal
gives for the one potential whose answer is known exactly. For the Coulomb potential the eikonal phase is a
logarithm, and its exponential is a power of the impact parameter. The article asks what is exact, what is
approximate, and where the two meet.

**The claim.** The Coulomb eikonal phase is $\chi(b)=2\eta\ln(b_0/b)$ with $\eta=2\pi Z\alpha_u/v$, exact in $2\pi Z\alpha_u$ at leading order in
$\varepsilon_{\mathrm{ad}}$: the exponentiated amplitude sums every power of $2\pi Z\alpha_u$ and reproduces the Rutherford cross
section. The approximation is the eikonal's, in $\varepsilon_{\mathrm{ad}}$, and its error is a power of $\varepsilon_{\mathrm{ad}}$ with a
$2\pi Z\alpha_u$ coefficient.

**The answer.**

$$
\boxed{\;
\chi(b)=2\eta\ln\frac{b_0}{b},
\qquad
\eta=\frac{2\pi Z\alpha_u}{v},
\qquad
f(\theta)=-ik\int_0^\infty b\,\mathrm db\,J_0(qb)\Bigl[\Bigl(\frac{b_0}{b}\Bigr)^{4i\eta}-1\Bigr],
\qquad
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\Bigl(\frac{4\pi Z\alpha_u m}{q^{2}}\Bigr)^{2}
\;}
$$

**What this article is not.** It is not the exact Coulomb wavefunction's partial-wave sum, which is the
non-relativistic scattering article's; it is not the Mott cross section, which adds the spin; and it is not a claim
that the eikonal is exact. It is the one potential where the phase's structure is visible, and the article reads
the structure.

**Standing.** The charge is $Ze$ for the target and $e$ for the projectile, $2\pi Z\alpha_u=7.3\times10^{-3}$, the momentum
transfer is $q=2p\sin(\theta/2)$, and the phase's reference length is $b_0$. The eikonal's parameter is
$\varepsilon_{\mathrm{ad}}=1/(pb)$, and the Rutherford formula is quoted with $m$ the projectile's mass and $v$ its speed.

## The Solutions

The phase is the potential's line integral along the ray, and for the Coulomb potential the integral is a logarithm.

**The phase's definition.** In the eikonal approximation the wave's phase is the free phase plus
$\chi(\mathbf b)=-\frac{1}{v}\int_{-\infty}^{\infty}V(\mathbf b,z)\,\mathrm dz$, the potential integrated along the
straight ray at impact parameter $b$.

**The Coulomb integral.** For $V=-Z\alpha_u/r$ the integral is
$\int_{-\infty}^{\infty}\mathrm dz/\sqrt{b^{2}+z^{2}}=2\ln(2L/b)$ with $L$ an infrared cutoff, so
$\chi(b)=2\eta\ln(b_0/b)$ with $\eta=2\pi Z\alpha_u/v$ — the $1/v$ is the definition's prefactor — up to an additive
constant. The logarithm is the Coulomb potential's: a $1/r$ potential has no scale, so its integral can only be
logarithmic. For the corner's carrier $v\to1$ and $\eta\to 2\pi Z\alpha_u$, which is the value quoted in the box; the
$1/v$ is kept because it is the same ratio the short-wavelength parameter carries,
$\varepsilon_{\mathrm{ad}}=2\pi Z\alpha_u/(\gamma v)=2\pi Z\alpha_u/\sinh\theta_{\mathrm{rap}}$.

**Why only $1/r$.** The phase's Fourier transform is a power, $(b_0/b)^{4i\eta}\to q^{-2-4i\eta}$, only because
the phase is a single logarithm of $b$. A screened or a Yukawa potential has a phase that is not a pure logarithm,
its transform is not a power, and the exponentiated amplitude is then the eikonal's leading term and not an exact
amplitude. The exactness in $2\pi Z\alpha_u$ therefore belongs to the $1/r$ potential and not to the eikonal: it is the
accident the article's title names.

**Why the phase is exact in $2\pi Z\alpha_u$.** The phase is linear in the potential and the amplitude is its exponential.
Expanding the exponential gives the Born series, and each term is a ladder of exchanges; the exponential sums them
all. Nothing in the sum is truncated in $2\pi Z\alpha_u$: the exactness is the exactness of $e^{i\chi}$, and the only
truncation is in $\varepsilon_{\mathrm{ad}}$.

**The amplitude.** The eikonal amplitude is the two-dimensional Fourier transform of $e^{2i\chi}-1$, and the power
law $(b_0/b)^{4i\eta}$ transforms to a power of $q$. The power is $q^{-2-4i\eta}$, whose modulus squared is
$q^{-4}$: the Rutherford cross section, with the Coulomb phase's logarithm in the complex power and no effect on
the modulus.

**The phase's residue.** The complex power means the amplitude carries a logarithmically varying phase,
$\exp(-4i2\pi Z\alpha_u\ln q)$, which is the Coulomb phase's observable residue. It does not change the cross section; it
changes the interference with other amplitudes, and it is measured in the asymmetry of the interference pattern.

**The remainder.** The eikonal's next order is a power of $\varepsilon_{\mathrm{ad}}$ with a coefficient that, for the Coulomb
potential, is $2\pi Z\alpha_u$: the Coulomb parameter multiplies the expansion parameter because the potential is long-ranged
and its corrections accumulate. That product is the corner's remainder, $2\pi Z\alpha_u=7.3\times10^{-3}$ relative at
$\varepsilon_{\mathrm{ad}}\sim1$.

## The Chain

The chain from the density to Rutherford has three links, and the middle one is the phase.

**The density.** Maxwell plus Dirac, with the Coulomb potential as the static limit of the field.

**The eikonal.** The potential's line integral gives the phase, the exponential gives the amplitude, and the
Fourier transform gives the cross section. The chain's middle link is the only approximation.

**The observable.** The cross section's modulus is Rutherford's; its phase is the Coulomb logarithm's. The chain's
end is exact in $2\pi Z\alpha_u$ and approximate in $\varepsilon_{\mathrm{ad}}$.

**The chain's check.** The eikonal's Rutherford result agrees with the exact Coulomb partial-wave sum in the
high-energy limit, and the agreement is the check that the exponentiation is right. The exact sum's corrections are
the $\varepsilon_{\mathrm{ad}}$ expansion's, and the eikonal captures the leading term of each partial wave.

## The Regulator and the Subtraction

The phase's logarithm is infrared-divergent and the cross section is not, and the difference is the article's
technical content.

**The divergent phase.** The integral $\int\mathrm dz/\sqrt{b^{2}+z^{2}}$ diverges logarithmically as the
integration range grows, so the phase is defined only up to an additive constant. The divergence is the Coulomb
potential's long range and not a short-distance effect.

**The cancellation.** The divergent constant multiplies the amplitude's overall phase and cancels in the cross
section, which is the modulus squared. The phase's *variation* with $b$ is finite and is what the Fourier transform
uses; the constant is unobservable and is fixed by convention.

**The screening.** In a plasma or a solid the Coulomb potential is screened at the Debye length, and the logarithm's
infrared cutoff is the screening length instead of an arbitrary constant. The screened phase is finite, and its
limit as the screening length grows is the Coulomb phase. The regulator is therefore physical, and the article
names it because the corner's phase is the screened phase's limit.

**The subtraction.** No counterterm is needed: the divergence is a constant phase, and constants of phase are not
physical. The corner's subtraction is the choice of $b_0$, and the choice is a convention.

## The Applications

The Coulomb phase is applied wherever a charged particle scatters off a nucleus at high energy.

**The Rutherford cross section.** The eikonal's result is the classical Rutherford formula, and its derivation from
the density is the corner's shortest. The application is the calibration of every scattering experiment's absolute
normalisation.

**The Coulomb interference.** In the interference of the Coulomb and the nuclear amplitudes the phase
$\exp(-4i2\pi Z\alpha_u\ln q)$ is the observable, and it shifts the interference pattern. The application is the phase's
own, and it is the reason the phase is written and not discarded.

**The impact-parameter picture.** The phase at fixed $b$ is the scattering amplitude's semiclassical input, and the
deflection angle is $\theta=-(1/p)\,\mathrm d\chi/\mathrm db$: the Coulomb phase gives
$\theta=2\eta/(pb)=4\pi Z\alpha_u/(mv^{2}b)$.
The application is the classical orbit's reconstruction.

**The target's size.** The eikonal's phase for an extended charge is the point phase times the form factor, and
the deviation from Rutherford at large $q$ measures the target's radius. The application is the corner's and the
radius is the input it cannot supply, as the proton-radius article states.

**The limit.** The eikonal is valid for $2\pi Z\alpha_u\ll1$ at $\varepsilon_{\mathrm{ad}}$ of order one, and for $2\pi Z\alpha_u$ of order one
at $\varepsilon_{\mathrm{ad}}\ll1$: the two small parameters can trade. For a heavy nucleus at moderate energy neither is small,
and the eikonal fails. The article states the trade because it is the region where the remainder's $2\pi Z\alpha_u$
coefficient is not small.

## The Diagram and the Cross Section

**The diagram the eikonal exponentiates.** One-photon exchange in the Coulomb field, iterated: the ladder's sum is
the exponential of the single exchange's phase. The exponentiation is exact for the $1/r$ potential because the
successive exchanges do not obstruct one another at small wavelength.

**The cross section's shape.** The squared amplitude gives $\mathrm d\sigma/\mathrm d\Omega$ equal to the Rutherford
formula, with the phase cancelling from the modulus. The cross section is therefore the corner's, and it is exact in
$2\pi Z\alpha_u$ at fixed $\varepsilon_{\mathrm{ad}}$.

**The interference the phase produces.** In a two-path arrangement the phase difference $2\eta\ln(b_0/b)$ shifts the
fringes, and the shift is measurable. The phase is therefore not a gauge artefact: it is the observable's argument,
and the cross section alone would have hidden it.

**What the diagrams cannot show.** No diagram of the corner produces a $\ln^{2}$ or a running coupling, because those
require a loop's virtuality to run over decades. The corner's diagrams are ladders, and a ladder's sum is an
exponential rather than a logarithm.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to a screened potential.** Replacing $1/r$ by a Yukawa potential breaks the exact exponentiation,
because the successive exchanges then depend on the impact parameter's history. The deformation is physical for
atomic scattering and it is the reason the corner's exactness is a property of the pure Coulomb field.

**The deformation to include spin.** Adding the spin's coupling gives the BMT precession along the ray, which the
next article prices. The addition is a phase of the same order and a different structure, and it multiplies the
eikonal by a spin-dependent factor.

**The deformation to include recoil.** Keeping the target's recoil makes the potential momentum-dependent and the
exponentiation approximate. The deformation's first effect is of order $m_e/M$, which for a proton target is
$5.4\times10^{-4}$, and it is larger than the corner's $\varepsilon_{\mathrm{ad}}^{2}$ error for atomic beams.

**The branch not taken.** One could solve the Dirac equation exactly in the Coulomb field and read the phase from the
exact solution. That branch gives the same phase at small wavelength and loses the exponentiated form, which is why
the corner's derivation is the eikonal rather than the exact solution.

**The phase's size.** With $\eta=2\pi Z\alpha_u/v$ and $b_0$ the eikonal's large-distance cutoff, the phase
$\chi=2\eta\ln(b_0/b)$ is of order $2\pi Z\alpha_u$ times a logarithm, and the logarithm is large for small impact
parameters. The phase is therefore not small even when $2\pi Z\alpha_u$ is, which is why it must be exponentiated.

**The exponent's modulus.** $|e^{2i\chi}|=1$ for real $\eta$, so the phase changes no cross section and no
probability. Its content is the interference it produces between paths, and that content is measurable in a
two-slit arrangement and in the deflection of a wave packet.

**The exactness's boundary.** The phase is exact in $2\pi Z\alpha_u$ and approximate in $\varepsilon_{\mathrm{ad}}$, and the two
parameters are independent: a fast electron in a strong field has a large $2\pi Z\alpha_u$ and a small $\varepsilon_{\mathrm{ad}}$, and
the eikonal's accuracy is then set by the second alone.

**The eikonal's two approximations.** The straight-line trajectory assumes the deflection is small, and the
stationary phase assumes the wavelength is small. The first fails at large $2\pi Z\alpha_u$ and small impact parameter, the
second at long wavelength, and the phase's exactness in $2\pi Z\alpha_u$ survives the first failure because the Coulomb
problem's straight-line approximation is integrable exactly.

**The phase's measurement.** An electron biprism or a charged wire produces exactly this phase difference between
two paths, and the fringes' displacement is the measured $\eta$. The measurement is the phase's experimental content,
and it is why the article treats the phase as an observable and not as a calculational artefact.
## Checks

1. The phase. $\chi(b)=2\eta\ln(b_0/b)$, $\eta=2\pi Z\alpha_u/v$; $\chi=4\pi Z\alpha_u\ln(b_0/b)$ at $v\to1$.
2. The integral. $\int\mathrm dz/\sqrt{b^{2}+z^{2}}=2\ln(2L/b)$.
3. The exponential. $e^{2i\chi}=(b_0/b)^{4i2\pi Z\alpha_u}$.
4. The amplitude. The Fourier transform of the power law.
5. The power. $q^{-2-4i2\pi Z\alpha_u}$.
6. The modulus squared. $q^{-4}$, Rutherford.
7. The cross section. $(\mathrm d\sigma/\mathrm d\Omega)=(4\pi Z\alpha_u m/q^{2})^{2}$.
8. The deflection. $\theta=-(1/p)\mathrm d\chi/\mathrm db=2\eta/(pb)=4\pi Z\alpha_u/(mv^{2}b)$.
9. The exactness. In $2\pi Z\alpha_u$; the exponential sums the Born series.
10. The approximation. In $\varepsilon_{\mathrm{ad}}=1/(pb)$.
11. The remainder. A power of $\varepsilon_{\mathrm{ad}}$ with a $2\pi Z\alpha_u=7.3\times10^{-3}$ coefficient.
12. The phase's residue. $\exp(-4i2\pi Z\alpha_u\ln q)$, invisible in the modulus.
13. The interference. The phase's observable.
14. The form factor. The extended charge's deviation from Rutherford.
15. The trade. $2\pi Z\alpha_u\ll1$ at $\varepsilon_{\mathrm{ad}}\sim1$ against $2\pi Z\alpha_u\sim1$ at $\varepsilon_{\mathrm{ad}}\ll1$.

## Summary

The Coulomb eikonal phase is a logarithm, its exponential is a power of the impact parameter, and its Fourier
transform is Rutherford. The phase is exact in $2\pi Z\alpha_u$ and approximate in $\varepsilon_{\mathrm{ad}}$, and the remainder is a
power of $\varepsilon_{\mathrm{ad}}$ with a $2\pi Z\alpha_u$ coefficient.

| quantity | expression |
|---|---|
| phase | $4\pi Z\alpha_u\ln(b_0/b)$ |
| exponential | $(b_0/b)^{4i2\pi Z\alpha_u}$ |
| amplitude's power | $q^{-2-4i2\pi Z\alpha_u}$ |
| cross section | $(4\pi Z\alpha_u m/q^{2})^{2}$ |
| exact in | $2\pi Z\alpha_u$ |
| approximate in | $\varepsilon_{\mathrm{ad}}=1/(pb)$ |
| remainder | $\varepsilon_{\mathrm{ad}}^{n}\times 2\pi Z\alpha_u$ |

The article's point is that the corner's two small parameters can trade, and that the Coulomb potential is the one
case where the trade is visible in closed form.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\chi(b)$ | the eikonal phase |
| $\eta$ | $2\pi Z\alpha_u/v$, the Coulomb parameter; $\eta\to 2\pi Z\alpha_u$ at $v\to1$ |
| $b$ | the impact parameter |
| $b_0$ | the phase's reference length |
| $q$ | the momentum transfer, $2p\sin(\theta/2)$ |
| $\varepsilon_{\mathrm{ad}}$ | the eikonal parameter, $1/(pb)$ |
| Rutherford | $(4\pi Z\alpha_u m/q^{2})^{2}$ |

## Further Reading

- [Two Ratios That Are Not One](two-ratios-that-are-not-one-the-wavelength-ratio-of-the-photon-and-the-compton-wavelength-of-the-electron.html). What the eikonal parameter is.
- [The Ladder and the Cancelling Log](the-ladder-and-the-cancelling-log-the-eikonal-as-exponentiated-exchange.html). The exponential's diagrammatic content.
- [The Spin Along the Ray](the-spin-along-the-ray-bmt-and-the-coincidence-of-the-two-ratios-on-a-massive-carrier.html). The spin's addition to the phase.
- [The Proton Radius](the-proton-radius-a-length-the-corner-cannot-supply-and-the-precision-it-caps.html). The form factor's input.
- [Bloch–Nordsieck at One Loop](bloch-nordsieck-at-one-loop-the-double-log-the-corner-produces.html). The infrared structure the phase's logarithm shares.
