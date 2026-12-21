# __The Coulomb Phase Exact in $2\pi Z\alpha_u$: The Eikonal That Reproduces Rutherford__ (simplified)

----> <a href="../articles_physics/the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Coulomb eikonal phase is $\chi(b)=2\eta\ln(b_0/b)$ with $\eta=2\pi Z\alpha_u/v$, exact in $2\pi Z\alpha_u$ at leading order in $\varepsilon_{\mathrm{ad}}$: the exponentiated amplitude sums every power of $2\pi Z\alpha_u$ and gives the Rutherford cross section. The approximation is in $\varepsilon_{\mathrm{ad}}=1/(pb)$, and the remainder carries a $2\pi Z\alpha_u$ coefficient.

$$
\boxed{\;
\chi(b)=4\pi Z\alpha_u\ln\frac{b_0}{b},
\qquad
e^{2i\chi}=\Bigl(\frac{b_0}{b}\Bigr)^{4i\eta},
\qquad
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\Bigl(\frac{4\pi Z\alpha_u m}{q^{2}}\Bigr)^{2}
\;}
$$

## The Load-Bearing Ideas

### 1. The phase is a line integral

$$
\chi(\mathbf b)=-\frac{1}{v}\int_{-\infty}^{\infty}V(\mathbf b,z)\,\mathrm dz,
\qquad
\int\frac{\mathrm dz}{\sqrt{b^{2}+z^{2}}}=2\ln\frac{2L}{b},
\qquad
\chi=2\eta\ln\frac{b_0}{b},\qquad \eta=\frac{2\pi Z\alpha_u}{v}.
$$

A $1/r$ potential has no scale, so its line integral can only be logarithmic. The logarithm is the Coulomb potential's signature, and the prefactor is $\eta=2\pi Z\alpha_u/v$, which is $2\pi Z\alpha_u$ for the corner's ultra-relativistic carrier. The exactness in $2\pi Z\alpha_u$ is the $1/r$ potential's accident: only a pure power's transform is a power, so a screened or Yukawa potential's exponentiated amplitude is the eikonal's leading term and not an exact amplitude.

### 2. Exact in $2\pi Z\alpha_u$

The phase is linear in the potential; the amplitude is its exponential. Expanding the exponential gives the Born series, and each term is a ladder of exchanges; the exponential sums them all. Nothing is truncated in $2\pi Z\alpha_u$ — the exactness is the exactness of $e^{i\chi}$, and the only truncation is in $\varepsilon_{\mathrm{ad}}$.

### 3. The transform

The amplitude is the two-dimensional Fourier transform of $e^{2i\chi}-1$, and the power law $(b_0/b)^{4i\eta}$ gives the power $q^{-2-4i\eta}$. Its modulus squared is $q^{-4}$, which is Rutherford:

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\Bigl(\frac{4\pi Z\alpha_u m}{q^{2}}\Bigr)^{2},
\qquad
q=2p\sin\frac{\theta}{2},
\qquad
\theta=-(1/p)\frac{\mathrm d\chi}{\mathrm db}=\frac{2\eta}{pb}=\frac{4\pi Z\alpha_u}{mv^{2}b}.
$$

### 4. The phase's residue

The complex power carries a phase $\exp(-4i\eta\ln q)$: invisible in the modulus, observable in the interference with other amplitudes. The Coulomb logarithm is therefore not decoration — it is the measurable part of the exact-in-$2\pi Z\alpha_u$ structure.

### 5. The remainder and the trade

The eikonal's next order is a power of $\varepsilon_{\mathrm{ad}}$ whose coefficient is $2\pi Z\alpha_u$: the long-range potential's corrections accumulate. The two small parameters therefore trade — $2\pi Z\alpha_u\ll1$ at $\varepsilon_{\mathrm{ad}}\sim1$, or $2\pi Z\alpha_u\sim1$ at $\varepsilon_{\mathrm{ad}}\ll1$ — and for a heavy nucleus at moderate energy neither is small. The trade is the corner's honesty clause.

### 6. The logarithm's regulator

The phase's logarithm diverges as the integration range grows, so the phase is defined up to a constant. The constant cancels in the cross section, which is a modulus squared; the variation with $b$ is finite. In a plasma the infrared cutoff is the Debye length, and the corner's phase is the screened phase's limit. No counterterm is needed: a constant of phase is not physical.

## The Phase

| item | content |
|---|---|
| phase | $\chi=2\eta\ln(b_0/b)$ |
| $\eta$ | $2\pi Z\alpha_u/v$ |
| phase difference | $e^{2i\chi}=(b_0/b)^{4i\eta}$ |
| modulus | $1$: no cross section changes |
| deflection | $4\pi Z\alpha_u/(mv^{2}b)$ |

### 7. Exact in one parameter, approximate in another

The phase is exact in $2\pi Z\alpha_u$ and approximate in $\varepsilon_{\mathrm{ad}}=\lambda/(2\pi L)$. A fast electron in a strong field has a large $2\pi Z\alpha_u$ and a small $\varepsilon_{\mathrm{ad}}$, and the eikonal's accuracy is then set by the second parameter alone.

## What the Article Does Not Claim

- It does not claim the eikonal is exact; it is exact in $2\pi Z\alpha_u$ and approximate in $\varepsilon_{\mathrm{ad}}$.
- It does not include the spin (Mott) or the recoil.
- It does not claim the phase's constant is observable.
- It does not claim the eikonal works for a heavy nucleus at moderate energy.

## Five-Sentence Summary

1. The Coulomb eikonal phase is $2\eta\ln(b_0/b)$ with $\eta=2\pi Z\alpha_u/v$, the potential's line integral; it is $4\pi Z\alpha_u\ln(b_0/b)$ at $v\to1$.
2. Its exponential sums the Born series exactly in $2\pi Z\alpha_u$, truncating only in $\varepsilon_{\mathrm{ad}}=1/(pb)$.
3. Its Fourier transform is the power $q^{-2-4i\eta}$, whose modulus squared is Rutherford.
4. The complex power's phase is the observable Coulomb logarithm, invisible in the cross section but visible in interference.
5. The remainder is $\varepsilon_{\mathrm{ad}}^{n}$ with a $2\pi Z\alpha_u$ coefficient, and the two small parameters trade.

## One-Sentence Version

The Coulomb eikonal phase is a logarithm exact in $2\pi Z\alpha_u$ whose exponential transforms to Rutherford, with the Coulomb logarithm surviving as the amplitude's phase and the error carried by $\varepsilon_{\mathrm{ad}}$ times $2\pi Z\alpha_u$.

## What This Simplification Omits

- The conventions preamble, the chain's three links, the regulator and subtraction section, the five applications, the fifteen-item checks list, the notation table and the further reading.

Kept: the phase integral and its logarithm; the exactness in $2\pi Z\alpha_u$; the transform and the cross section; the phase's residue; the trade and the remainder; the logarithm's constant.
