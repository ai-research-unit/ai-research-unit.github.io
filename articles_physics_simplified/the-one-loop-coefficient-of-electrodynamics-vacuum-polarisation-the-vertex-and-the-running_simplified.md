# __The One-Loop Coefficient of Electrodynamics: Vacuum Polarisation, the Vertex, and the Running (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the rationalized amplitude coupling used in loop amplitude displays is $\hat e=2\sqrt{2}\,\pi e$.



----> <a href="../articles_physics/the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A single loop has three objects — vacuum polarisation, vertex and self-energy — but only two independent constants, because the Ward identity ties the vertex to the self-energy; all three are finite after the regulator's subtraction, and their finite parts are the running of the charge, the anomalous magnetic moment and the Uehling potential:

$$
\boxed{\;
\Sigma(k^{2})\Big|_{k^{2}\gg m^{2}}=\frac{2\pi\alpha_u}{3\pi}\left(\ln\frac{k^{2}}{m^{2}}-\frac53\right),
\qquad
F_2(0)=\alpha_u,
\qquad
V_{\mathrm{Uehling}}(r)=-\frac{e^{2}}{r}\Bigl(1+\frac{2\pi\alpha_u}{4\sqrt{\pi}}\,\frac{e^{-2mr}}{(mr)^{3/2}}+\cdots\Bigr)
\;}
$$

## The Load-Bearing Ideas

### 1. Three objects, two independent constants

| diagram | the object | what it corrects |
|---|---|---|
| the fermion bubble on the photon line | $\Sigma_{\imath\jmath}(k)$ | the photon propagator, hence the charge |
| the triangle | $\Gamma_{\imath}(p,p')$ | the vertex, hence the magnetic moment |
| the fermion self-energy | $\Sigma(p)$ | the fermion propagator, its mass and its field |

Three and not four: the scalar, if kept, adds a bubble and a seagull, but they are the same two objects with different coefficients — the Dirac trace carries four components against the scalar's one, so every scalar coefficient is the fermion's divided by four, exactly and not approximately. Each object has one divergent part pairing with a counterterm: $\Sigma_{\imath\jmath}$ with $Z_3$, $\Gamma_{\imath}$ with $Z_1$, and $\Sigma$ with $Z_2$ and $\delta m$. The Ward identity makes the vertex's divergence equal the self-energy's, so the vertex and the self-energy share one counterterm and the independent constants are two, $Z_3$ for the photon and $Z_2$ for the fermion, with $Z_1=Z_2$. That is why the loop is called a two-constant calculation.

### 2. The vacuum polarisation

The one-loop photon self-energy is the fermion bubble,

$$
\Sigma_{\imath\jmath}(k)=-8\pi^{2}e^{2}\int \mathrm d^{4}p\,\;
\mathrm{tr}\bigl[\mathbf{g}_{\imath} S(p)\mathbf{g}_{\jmath} S(p-k)\bigr],
$$

and the trace leaves a transverse tensor times a scalar. With $S(p)=i(\mathbf{g}_{\imath} p_{\imath}+m)/(p^{2}-m^{2})$ the trace is $4[2p_{\imath} p_{\jmath}-p_{\imath} k_{\jmath}-p_{\jmath} k_{\imath}+g_{\imath\jmath}(m^{2}-p^{2}+p\cdot k)]$, and the $p_{\imath} p_{\jmath}$ term carries the divergence while the rest reorganises, after the shift, into the transverse projector times a scalar; the projector is the only rank-two tensor available that vanishes at $k=0$, so no separate cancellation is needed. Combining the denominators with a parameter $x$, shifting $p\mapsto p+xk$ and dropping the odd term leaves one dimension:

$$
\Sigma(k^{2})=\frac{4\pi\alpha_u}{\pi}\int_0^{1}\mathrm dx\,x(1-x)
\ln\frac{m^{2}}{m^{2}-k^{2}x(1-x)}.
$$

At $k^{2}\gg m^{2}$ the logarithm splits into $\ln(k^{2}/m^{2})+\ln[x(1-x)]$ up to the timelike $i\pi$, and the two integrals are where the constant comes from:

$$
\int_0^1 x(1-x)\,\mathrm dx=\frac16,
\qquad
\int_0^1 x(1-x)\ln[x(1-x)]\,\mathrm dx=-\frac{5}{18}.
$$

The first gives $\frac{2\pi\alpha_u}{3\pi}\ln(k^{2}/m^{2})$ and the second $-\frac{10\pi\alpha_u}{9\pi}$, which is $-\frac53$ times the first coefficient: the $\frac53$ is a weighted logarithm, not a fitted number. The spectral density is positive, so the imaginary part is positive above threshold and the real part grows with $k^{2}$ — screening, the positive $\beta$ sign read as a finite part. Above the pair threshold

$$
\operatorname{Im}\Sigma(k^{2})=\frac{2\pi\alpha_u}{3}\Bigl(1+\frac{2m^{2}}{k^{2}}\Bigr)
\sqrt{1-\frac{4m^{2}}{k^{2}}},\qquad k^{2}>4m^{2},
$$

vanishing at $k^{2}=4m^{2}$ like the square root of the excess energy and tending to $\frac{2\pi\alpha_u}{3}$ at large $k^{2}$ — the same coefficient in the real logarithm and the asymptotic imaginary constant. Below $2m$ the correction is a small real negative constant; above it the imaginary part is the pair production, the cross section's by the optical theorem. The Fourier transform of the corrected propagator gives the Uehling potential, falling exponentially beyond the Compton wavelength: the coefficient is $2\pi\alpha_u/(4\sqrt{\pi})=1.03\times10^{-3}$, and at $r=1/m$, where $e^{-2}=0.135$, the potential differs from Coulomb by $1.4\times10^{-4}$ — the first quantum correction to a classical force.

### 3. The vertex

The vertex correction is

$$
\Gamma_{\imath}(p,p')=\mathbf{g}_{\imath} F_1(q^{2})+\frac{iS_{\imath\jmath}q_{\jmath}}{2m}F_2(q^{2}),
\qquad q=p'-p,
$$

with $F_1(0)=1+\frac{2\pi\alpha_u}{3\pi}(\ln\frac{m}{\mu_{\mathrm{IR}}}+\cdots)$ and $F_2(0)=\alpha_u$. $F_1$ multiplies the structure the tree vertex already has, so it is the charge's correction and its value at $q^{2}=0$ is the wavefunction renormalisation, tied to $Z_2$; $F_2$ multiplies $S_{\imath\jmath}q_{\jmath}$, a structure the tree vertex does not have, so its value at $q^{2}=0$ is a new number — which is why the moment is the cleaner test. It is $a=(g-2)/2=\alpha_u=1.1614\times10^{-3}$, with the two-loop term $-0.328\,478\,965(2\alpha_u)^{2}$ smaller by $2\alpha_u\approx2.3\times10^{-3}$ and the three-loop term smaller again. The infrared logarithm in $F_1$ cancels against bremsstrahlung's when the two are added, by Bloch–Nordsieck, and only the sum has a limit as $\mu_{\mathrm{IR}}\to0$.

### 4. Three structures, three strata

The division of labour has a reason in the algebra, and it is not a convention. A vertex is built from the product of two directions, and that product splits **exactly**, with no third term, into a symmetric part (the metric — the **convection** term, which the charge multiplies) and an antisymmetric part (the **bivector** — which the moment multiplies). The Gordon identity is that split written on an on-shell pair.

The bivectors then split by type, and the star sorts them: a rotation-type bivector is a left multiplication by $i\vec e_m$, which the star fixes, so it is Hermitian and lives in the **informational** sector $\mathbb{B}_{\Psi}$; a boost-type bivector is two-sided, $i\vec e_{\imath}(\cdot)\vec e_z$, and the star reverses the order and conjugates each factor — with $\vec e_z^{*}=-\vec e_z$ the classes are opposite, so it is anti-Hermitian and lives in the **material** sector $\mathbb{B}_{\Phi}$. The convection term is central, in neither.

**The rule: a structure's sector is the sector of the observable it multiplies.** The magnetic structure's direction $i\vec e_m$ is the same direction that carries the spin, $\tilde S_{\Psi,m}=\frac{1}{4\pi}i\vec e_m$ — so the anomalous moment is an informational-sector correction to an informational-sector observable.

**And that is why one correction is absorbed and the other is a prediction.** $F_1$'s correction multiplies the **central** convection structure, and a central correction cannot be told apart from a rescaling of the field, so $Z_2$ absorbs it. $F_2$'s multiplies an **informational** structure, which is not where the kinetic term lives, so nothing absorbs it and it stands as a number. *The charge's correction is absorbable because it is central; the moment's is a prediction because it is not.* The usual "a structure the tree vertex has versus one it does not" is the same statement, and the sectors are what make the two cases visibly different rather than distinguished by inspection.

The sector reading names **which object** the anomaly multiplies. It does not compute the loop and does not fix $2\pi\alpha_u$: the coefficient is the theory's and $2\pi\alpha_u$ is empirical.

### 5. The self-energy

The self-energy corrects the propagator,

$$
S'(p)=\frac{i}{\mathbf{g}_{\imath} p_{\imath}-m-\Sigma(p)},
$$

and its divergent part is absorbed by $Z_2$ and $\delta m$. The finite part is the mass's scale dependence: writing $\mathrm dm/\mathrm d\ln\mu=-\gamma_m m$, the one-loop value is $\gamma_m=3\alpha_u=3.48\times10^{-3}$, small enough that the electron's mass is nearly scale-independent between atomic and $Z$ scales, but not zero. Its proportionality to $m$ is the statement that the correction vanishes in the chiral limit: no mass is generated for a massless fermion in the abelian sector at one loop, and this is the one place where the category's masslessness is protected by a symmetry rather than a tuning.

### 6. The cancellation and the running

The three objects are not three predictions: $Z_1=Z_2$ makes the vertex and self-energy divergences cancel in every on-shell amplitude, the only surviving renormalisation is the photon's, and the count is two constants. The finite scale dependence is the running,

$$
2\pi\alpha_u(\mu)=\frac{\alpha_0}{1-\frac{2\alpha_0}{3\pi}\ln(\mu/\mu_0)} ,
$$

the $\beta$ function integrated at one loop, with $\frac{2\alpha_0}{3\pi}$ the polarisation's $\frac{2\pi\alpha_u}{3\pi}$ read at the scale rather than the momentum. For the electron alone and $\mu_0=m_e$, $\ln(91.19/0.000511)=12.09$, so the inverse charge shifts by $\frac{2}{3\pi}\times12.09=2.57$ and $\alpha_u^{-1}(m_Z)=861.023-2.57=134.47$; adding the muon and the heavier species moves it towards the measured $803.934$. The denominator's linear form is the one-loop solution, and a two-loop term adds a $\ln\ln$ piece that bends the line by a fraction of the one-loop shift.

## What the Article Does Not Claim

- It does not compute two loops, which are a longer calculation of the same kind.
- It does not compute the hadronic vacuum polarisation, which needs QCD bound states and is an input.
- It does not compute the electroweak contributions to the magnetic moment, which belong to the parent category.
- It does not make the three objects three predictions: the identity reduces them to two constants.

## Five-Sentence Summary

1. The loop has three objects — bubble, triangle, self-energy — but the Ward identity makes the vertex's divergence the self-energy's, leaving two constants $Z_3$ and $Z_2$.
2. The bubble gives $\Sigma(k^{2})=\frac{2\pi\alpha_u}{3\pi}(\ln(k^{2}/m^{2})-\frac53)$ at large $k^{2}$, the $\frac53$ coming from $\int_0^1x(1-x)\ln[x(1-x)]=-\frac{5}{18}$.
3. The positive spectral density means screening and a charge that grows with scale, with an imaginary part above $2m$ and the Uehling potential below it.
4. The triangle gives $F_2(0)=\alpha_u=1.1614\times10^{-3}$ and an infrared logarithm that cancels against bremsstrahlung.
5. The self-energy gives $\gamma_m=3\alpha_u$ proportional to $m$, and the running $\alpha_0/(1-\frac{2\alpha_0}{3\pi}\ln(\mu/\mu_0))$ moves the electron-only value $861.023\to134.47$.

## One-Sentence Version

Three one-loop objects, two constants and three measured finite parts: the polarisation's $2\pi\alpha_u/(3\pi)$ logarithm, the vertex's $\alpha_u$ moment and the self-energy's mass running, with the Ward identity making the charge's renormalisation the photon's alone.

## What This Simplification Omits

- The conventions preamble (metric with four $+1$, weight $\varepsilon=(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$); the angle $2\pi S$, dimensional regularisation), the divergence-bookkeeping table's scalar quarter discussion in full, the checks list, the summary, the notation table and the further reading.

Kept: the three-object table and the two-constant count; the bubble's trace, parameter integral, the $\frac16$ and $-\frac{5}{18}$ weights, the $\frac53$, the sign and spectral-density displays, the threshold and the Uehling numbers; the vertex split, $F_1$'s infrared logarithm and $F_2(0)$ with its two-loop comparison; the self-energy's $\gamma_m$ and chiral-limit statement; the $Z_1=Z_2$ cancellation, the running formula and the electron-only $861.023\to134.47$ arithmetic.