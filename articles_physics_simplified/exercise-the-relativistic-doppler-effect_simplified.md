# __Exercise: The Relativistic Doppler Effect (simplified)__

----> <a href="../articles_physics/exercise-the-relativistic-doppler-effect.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The frequency an observer measures is an invariant contraction of the light's four-wavevector with the observer's four-velocity, $\omega_{\mathrm{obs}}=-\mathrm{Sc}(\tilde P_\Phi\tilde V_\Phi^{\natural})$ (scalar part of the product with the quaternion conjugate), which evaluates to $\omega_{\mathrm{obs}}=\gamma\omega_0(1-\beta\cos\theta)$ — so one formula, with $\gamma$ the Lorentz factor, $\beta=v_b$ the observer's speed in units of $c$, and $\theta$ the angle between the observer's velocity and the ray measured in the *source* frame, contains the longitudinal, transverse, aberration and beaming results.

## The Load-Bearing Ideas

### 1. Light's four-wavevector is null, and the phase is invariant

The four-wavevector is the element of $\mathbb{B}_\Phi$ (imaginary scalar part, real vector part)

$$
\tilde P_\Phi=\frac{i\omega}{c}\,e_t+2\pi\vec\nu_\Phi ,
$$

with $\omega$ the angular frequency and $2\pi\vec\nu_\Phi$ the wavevector; its norm is $\langle\tilde P_\Phi\rangle_{\natural}=(i\omega/c)^{2}+4\pi^{2}\nu_\Phi^{2}=-\omega^{2}+4\pi^{2}\nu_\Phi^{2}$, and for light in a medium of local speed $c=1/\sqrt{\epsilon\mu}$ the dispersion relation $2\pi\nu_\Phi=\omega/c$ gives

$$
\langle\tilde P_\Phi\rangle_{\natural}=0 :
$$

the four-wavevector of light is a *null* element of $\mathbb{B}_\Phi$, a zero divisor of the algebra, exactly as the light cone is the zero-divisor cone — whereas a massive particle's norm is the fixed negative $-m^{2}c^{2}$. The null condition is what makes the Doppler problem one-parameter in each direction: the shift depends only on the ray's direction, through $\theta$, and on $\beta$, not on the magnitude $\nu_\Phi$.

The phase is invariant. With $\tilde R_\Phi=i r'_t e_t+(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$ the four-position,

$$
\Xi=\mathrm{Sc}\bigl(\tilde P_\Phi\tilde R_\Phi^{\natural}\bigr)=2\pi\vec\nu_\Phi\cdot(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)-\omega r'_t/c ,
$$

and for any unit-norm rotor, $\tilde P_{\Phi,2}=\tilde U\tilde P_\Phi\tilde U^{*}$ and $\tilde R_{\Phi,2}=\tilde U\tilde R_\Phi\tilde U^{*}$ give $\tilde P_{\Phi,2}\tilde R_{\Phi,2}^{\natural}=\tilde U(\tilde P_\Phi\tilde R_\Phi^{\natural})\tilde U^{\natural}$ because the inner pair collapses, $\tilde U^{*}(\tilde U^{*})^{\natural}=\tilde U^{\natural}\tilde U=e_t$; the scalar projection is cyclic, so $\Xi_2=\Xi$: the phase is a scalar of the algebra and of the Lorentz group, which is why transforming the frequency is transforming the four-wavevector alone.

### 2. The measured frequency is an invariant, and the general formula

In the observer's rest frame, with $\tilde V_\Phi=ic\,e_t$ and $\tilde V_\Phi^{\natural}=ic\,e_t$,

$$
-\mathrm{Sc}\bigl(\tilde P_\Phi\tilde V_\Phi^{\natural}\bigr)=-\mathrm{Sc}\Bigl(\Bigl(\frac{i\omega}{c}e_t+2\pi\vec\nu_\Phi\Bigr)(ic\,e_t)\Bigr)=\omega ,
$$

the frequency that frame assigns to the wave. In the source frame the observer has $\tilde V_\Phi=\gamma(ic\,e_t+\vec v_b)$ with $\tilde V_\Phi^{\natural}=\gamma(ic\,e_t-\vec v_b)$, so $\mathrm{Sc}(\tilde P_\Phi\tilde V_\Phi^{\natural})=-\gamma\omega_0+\gamma 2\pi\vec\nu_t'\cdot\vec v_b=-\gamma\omega_0(1-\beta\cos\theta)$ using $2\pi\vec\nu_t'\cdot\vec v_b=(\omega_0/c)v_b\cos\theta=\omega_0\beta\cos\theta$, hence

$$
\omega_{\mathrm{obs}}=-\mathrm{Sc}\bigl(\tilde P_\Phi\tilde V_\Phi^{\natural}\bigr)=\gamma\,\omega_0(1-\beta\cos\theta).
$$

This is obtained without choosing a frame and without composing a boost; the same result from the boost rotor is a check on the boost-direction convention. A receding observer has $\theta=0$ and an approaching one $\theta=\pi$; reversing the rotor convention would flip the sign of the Doppler term, turning every receding observer into an approaching one, so the direction is pinned down before use.

The boost route. The boost rotor is Hermitian and of unit norm, so $\tilde Q_2=\tilde U_{\Psi,\mathrm b}\tilde Q_1\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}\tilde Q_1\tilde U_{\Psi,\mathrm b}$; for a general element $ia\,e_t+\vec A$ with $A_\parallel=\vec u\cdot\vec A$ and $\vec A_\perp=\vec A-A_\parallel\vec u$, the component action is

$$
a_2=\gamma(a-\beta A_\parallel),\qquad A_{2,\parallel}=\gamma(A_\parallel-\beta a),\qquad \vec A_{2,\perp}=\vec A_\perp ,
$$

equivalently $a_2=\gamma(a-\vec v_b\cdot\vec A/c)$ and $\vec A_2=\vec A+\frac{\gamma-1}{v_b^{2}}(\vec v_b\cdot\vec A)\vec v_b-\gamma\frac{a}{c}\vec v_b$ — the standard boost, holding for any four-vector, and in particular the four-wavevector. With $a=\omega_0/c$ and $\vec A=2\pi\vec\nu_t'=(\omega_0/c)\vec u_{\Phi,0}$, $A_\parallel=(\omega_0/c)\cos\theta$ gives $\omega_2/c=\gamma(\omega_0/c-\beta\omega_0\cos\theta/c)$, that is the same $\omega_2=\gamma\omega_0(1-\beta\cos\theta)$, together with $\nu_{\Phi,2\parallel}=\frac{\omega_0}{c}\gamma(\cos\theta-\beta)$ and $\vec\nu_{\Phi,2\perp}=\frac{\omega_0}{c}\vec u_{\Phi,0\perp}$. The norm is preserved, $\langle\tilde P_{\Phi,2}\rangle_{\natural}=\tilde P_\Phi\tilde P_\Phi^{\natural}=0$ (or in components, $\gamma^{2}(\cos\theta-\beta)^{2}+\sin^{2}\theta=\gamma^{2}(1-\beta\cos\theta)^{2}$), so the observer sees light of the same local speed $c$: $2\pi\nu_{\Phi,2}=\omega_2/c$.

### 3. Longitudinal: two reciprocal factors, and the redshift

For a receding observer ($\theta=0$), $\omega_2=\gamma\omega_0(1-\beta)=\omega_0\sqrt{(1-\beta)/(1+\beta)}$; for an approaching one ($\theta=\pi$), $\omega_2=\gamma\omega_0(1+\beta)=\omega_0\sqrt{(1+\beta)/(1-\beta)}$. The product is $\gamma^{2}\omega_0^{2}(1-\beta^{2})=\omega_0^{2}$: the two factors are reciprocals, as symmetry requires — and in the parameter they are one exponential each, $\gamma(1-\beta)=\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}})=e^{-\theta_{\mathrm{rap}}}$ and $\gamma(1+\beta)=e^{+\theta_{\mathrm{rap}}}$, so $1+z=e^{\pm\theta_{\mathrm{rap}}}$ and $\theta_{\mathrm{rap}}=\ln(1+z)$ — since reversing the velocity is the same physical situation with emission and reception interchanged. Since $\lambda=2\pi\,c/\omega$, the receding wavelength is $\lambda_2=\lambda_0\sqrt{(1+\beta)/(1-\beta)}$ and the redshift $z=(\lambda_2-\lambda_0)/\lambda_0$ obeys

$$
1+z=\sqrt{\frac{1+\beta}{1-\beta}},\qquad \beta=\frac{(1+z)^{2}-1}{(1+z)^{2}+1}.
$$

There is no transverse term here: the longitudinal result is exact at every $\beta$ and involves only the line-of-sight component of the relative velocity. In the parameter the two factors are a single exponential each, $\gamma(1\mp\beta)=e^{\mp\theta_{\mathrm{rap}}}$ with $\beta=\tanh\theta_{\mathrm{rap}}$ and $\gamma=\cosh\theta_{\mathrm{rap}}$, so $1+z=e^{\theta_{\mathrm{rap}}}$ and $\theta_{\mathrm{rap}}=\ln(1+z)$: successive longitudinal shifts add their rapidities and multiply their frequencies.

### 4. Transverse: two inequivalent effects, differing by $\gamma^{2}$

Case A — the observer's velocity is perpendicular to the ray *in the source frame*, $\theta=\pi/2$: $\omega_{2,A}=\gamma\omega_0$, a *blueshift*. The reason is aberration: a ray transverse in the source frame arrives tilted toward the observer's motion, so along the line of sight the observer moves toward the source; explicitly $k_{2,\parallel}=-(\omega_0/c)\gamma\beta=-(\omega_0/c)\sinh\theta_{\mathrm{rap}}$, so $\cos\theta_2=-\beta$. Case B — the source's velocity is perpendicular to the line of sight *in the observer frame*, $\theta_2=\pi/2$: the aberration formula gives $\cos\theta_2=(\cos\theta-\beta)/(1-\beta\cos\theta)$, so $\cos\theta_2=0$ means $\cos\theta=\beta$, and then

$$
\omega_{2,B}=\gamma\omega_0(1-\beta^{2})=\frac{\omega_0}{\gamma}=\omega_0\operatorname{sech}\theta_{\mathrm{rap}},
$$

a *redshift*: a source moving transversely as seen by the observer has its radiation time-dilated, and the transverse frequency is reduced by exactly the time-dilation factor.

$$
\omega_{2,A}=\gamma\omega_0,\qquad \omega_{2,B}=\frac{\omega_0}{\gamma},\qquad \frac{\omega_{2,A}}{\omega_{2,B}}=\gamma^{2},
$$

and there is no contradiction because "transverse" names two different conditions in two different frames; the cases coincide only as $\beta\to0$, where $\omega_{2,A}=\omega_0(1+\frac12\beta^{2}+O(\beta^{4}))$ and $\omega_{2,B}=\omega_0(1-\frac12\beta^{2}+O(\beta^{4}))$. The phrase "the transverse Doppler effect" without a stated frame is therefore ambiguous, and the exercise reports both cases rather than choosing one; the Ives–Stilwell experiment realises case B.

### 5. Aberration and the forward cone

The aberration formulas are the ratios $k_{2,\parallel}/k_2$ and $k_{2,\perp}/k_2$:

$$
\cos\theta_2=\frac{\cos\theta-\beta}{1-\beta\cos\theta},\qquad \sin\theta_2=\frac{\sin\theta}{\gamma(1-\beta\cos\theta)} .
$$

At $\theta=\pi/2$, $\cos\theta_2=-\beta$; the source's direction of motion in the observer frame is $-\vec u$, so the received ray lies at angle $\pi-\theta_2$ from it with $\cos(\pi-\theta_2)=\beta$, i.e. $\pi-\theta_2=\arccos\beta$. Since the emission is isotropic in the source frame, the hemisphere $\theta\ge\pi/2$ — half the emitted light, the half containing the forward direction $-\vec u$ — arrives within a cone of half-angle $\arccos\beta$ about that direction: relativistic beaming, the headlight effect. For $\beta\to1$, $\arccos\beta\approx\sqrt{2(1-\beta)}\approx1/\gamma$.

The half-angles are $60.00^{\circ}$ at $\beta=0.5$, $25.84^{\circ}$ at $0.9$ and $8.11^{\circ}$ at $0.99$, against $1/\gamma=49.62^{\circ}$, $24.97^{\circ}$, $8.08^{\circ}$: the approximation is poor at $\beta=0.5$ but already a few per cent at $0.9$ and a fraction of a per cent at $0.99$, as it must be since the two agree to leading order in $1/\gamma$.

### 6. The numbers, and the non-relativistic expansion

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

With the H$\alpha$ line at rest wavelength $\lambda_0=1.61991\times10^{28}$ (so $c_0/\lambda_0=6.17319\times10^{-29}$) and $\beta=0.10$ (hence $\gamma=1.0050378$), $\lambda_2=\lambda_0\,\jmath_t/\jmath_2$:

| configuration | $\jmath_2/\jmath_t$ | $\lambda_2$ | shift |
|---|---|---|---|
| receding, $\theta=0$ | $0.9045340337$ | $1.79087\times10^{28}$ | $+1.70967\times10^{27}$ |
| approaching, $\theta=\pi$ | $1.1055415968$ | $1.46526\times10^{28}$ | $-1.54646\times10^{27}$ |
| transverse A, $\theta=\pi/2$ (source frame) | $1.0050378153$ | $1.61179\times10^{28}$ | $-8.11988\times10^{25}$ |
| transverse B, $\theta_2=\pi/2$ (observer frame) | $0.9949874371$ | $1.62807\times10^{28}$ | $+8.16079\times10^{25}$ |

The two transverse ratios differ by $\gamma^{2}=1.0101$, so their shifts have opposite signs and unequal magnitudes; the longitudinal entries are the two reciprocal shifts. At $\beta=0.5$ the receding wavelength is $2.80576\times10^{28}$ and the approaching one $9.35253\times10^{27}$.

Ives–Stilwell geometry (a source on a circle seen from its centre): the emission is perpendicular to the line of sight in the observer frame at every instant, so case B applies and $\jmath_2/\jmath_0=1/\gamma=\sqrt{1-\beta^{2}}$; at $\beta=0.05$, $1-1/\gamma=1.250782\times10^{-3}$ against the leading $\beta^{2}/2=1.250000\times10^{-3}$, the exact shift being $0.063\%$ larger, the correction being the $\beta^{4}/8$ term. This is the "second-order Doppler shift", measured as a displacement of spectral lines.

Expanding,

$$
\omega_2=\omega_0\gamma(1-\beta\cos\theta)=\omega_0\Bigl(1+\tfrac12\beta^{2}+\tfrac38\beta^{4}+\cdots\Bigr)(1-\beta\cos\theta),
$$

so

$$
\omega_2=\omega_0\bigl(1-\beta\cos\theta+\tfrac12\beta^{2}-\tfrac12\beta^{3}\cos\theta+O(\beta^{4})\bigr):
$$

the first-order term $-\beta\cos\theta$ is the classical shift, the leading transverse effect is $O(\beta^{2})$ and absent classically, and its sign depends on which transverse case is meant ($+\frac12\beta^{2}$ for A, $-\frac12\beta^{2}$ for B). At $\beta=0.10$ the case-A shift is $\gamma-1=0.0050378$ against $\frac12\beta^{2}=0.0050000$, an error of $0.76\%$ in the leading approximation; for relativistic sources the expansion is useless and the exact factors must be used.

## What the Exercise Does Not Claim

- Nothing new is introduced: every result comes from the four-vectors of $\mathbb{B}_\Phi$ and the boost rotor of the parent articles.
- "Transverse" is not one effect: cases A and B differ by $\gamma^{2}$, and the phrase without a stated frame is ambiguous.
- The longitudinal result has no transverse term and is exact at every $\beta$.
- The relativistic expansion is not valid for beaming sources: it requires $\beta\ll1$.
- The eigenvector-transport factor of the mathematics literature is not the Berry phase: the analogy is recorded and bounded elsewhere, and none of the results here depends on it.

## Five-Sentence Summary

1. Light's four-wavevector is the null element of $\mathbb{B}_\Phi$, and the phase $\mathrm{Sc}(\tilde P_\Phi\tilde R_\Phi^{\natural})$ is invariant under rotor conjugation, so transforming the frequency means transforming the four-wavevector alone.
2. The frequency an observer measures is the invariant $-\mathrm{Sc}(\tilde P_\Phi\tilde V_\Phi^{\natural})$, which yields $\omega_{\mathrm{obs}}=\gamma\omega_0(1-\beta\cos\theta)$ — the same result the boost rotor gives component by component, with the norm preserved so the local speed stays $c$.
3. Longitudinally the factors are reciprocals, $\gamma(1\mp\beta)=\sqrt{(1\mp\beta)/(1\pm\beta)}$, giving the exact redshift $1+z=\sqrt{(1+\beta)/(1-\beta)}$.
4. Transversely there are two inequivalent cases, $\gamma\omega_0$ when the ray is transverse in the source frame and $\omega_0/\gamma$ when it is transverse in the observer frame, differing by $\gamma^{2}$ — the first caused by aberration, the second by time dilation.
5. Aberration maps the source-frame hemisphere into a forward cone of half-angle $\arccos\beta$, and the numbers — the H$\alpha$ row table, the Ives–Stilwell $1.250782\times10^{-3}$ against $1.250000\times10^{-3}$, and the expansion $1-\beta\cos\theta+\frac12\beta^{2}-\frac12\beta^{3}\cos\theta$ — carry the evidence.

## One-Sentence Version

The relativistic Doppler effect is the single invariant contraction of the null four-wavevector with the observer's four-velocity, $\gamma\omega_0(1-\beta\cos\theta)$, whose longitudinal, transverse, aberrated and beamed readings all follow from the one expression.

## What This Simplification Omits

- The introduction's account of assumed conventions, the detailed conjugation algebra in the phase proof, the remark on the eigenvector-transport factor and the Berry-phase analogy, the further problems left to the reader, the Summary of Notation and Further Reading.

Kept: the four-wavevector with its components and norm, the null/zero-divisor reading and the contrast with $-m^{2}c^{2}$, the one-parameter remark; the phase definition and its rotor invariance with the collapsing inner pair and cyclicity; the observer-frame evaluation, the source-frame evaluation, the boxed general formula, the frame-free derivation and the reversed-rotor warning; the component boost action in both forms with $a_2$, $A_{2,\parallel}$, $\vec A_{2,\perp}$ and the vector form, its application to the wavevector, the norm check with $\gamma^{2}(\cos\theta-\beta)^{2}+\sin^{2}\theta$ and the local speed $c$; both longitudinal factors, their reciprocity and the $z$ and $\beta$ formulas; both transverse cases with their aberration reason and time-dilation reason, the $\gamma^{2}$ ratio, the coincidence limit and the two $O(\beta^{2})$ signs; the aberration formulas, the forward cone with $\arccos\beta$, the $1/\gamma$ approximation and the three half-angles with their $1/\gamma$ values; the full H$\alpha$ table, the $\gamma^{2}=1.0101$ remark, the $\beta=0.5$ wavelengths, the Ives–Stilwell numbers with the $\beta^{4}/8$ correction, and the expansion with its $0.76\%$ comparison; and all five disclaimers.
