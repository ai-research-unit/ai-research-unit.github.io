# __The Semiclassical Expansion and the Instanton Gas in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-semiclassical-expansion-and-the-instanton-gas-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The instanton becomes a contribution to a physical quantity by the standard steepest-descent machinery — a saddle whose action $S_{\mathrm{cl}}=8\pi^2|\varrho|/g^2$ is fixed by the topology and independent of every modulus, a collective-coordinate measure over the ADHM moduli, a sum over sectors producing the theta vacuum with $\varrho$-periodicity $2\pi$, and a dilute gas that exponentiates into $2VTK\exp(-S_I)\cos\theta_{\mathrm{vac}}$ — while the dynamics (measure, determinants, beta function, numerical prefactors) is imported quantum field theory that the framework cannot validate.

Frame. Displays are read in the $\mathbb{B}$ frame, in its Euclidean form:

$$
\varrho=\frac{1}{8\pi^2}\int\operatorname{Tr}(F\wedge F)\in\mathbb{Z},\qquad S=\frac{1}{2g^2}\int\operatorname{Tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)\ge\frac{8\pi^2}{g^2}|\varrho|,
$$

with equality for self-dual or anti-self-dual fields; the Lorentzian sign pattern appears only where the continuation is discussed, and there $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial{r'_t}^2$ is the series d'Alembertian, with $c=1/\sqrt{\epsilon\mu}$ the speed of light in the medium.

## The Load-Bearing Ideas

### 1. The Euclidean path integral and steepest descent

$$
Z=\int\mathcal{D}\mathcal{A}\,\exp(-S[\mathcal{A}]),
$$

with the measure, the choice of representative and the ghosts taken from the companion path-integral articles. Steepest descent, the saddle-point condition, the one-loop determinant and the treatment of the flat directions are standard machinery; what is added is the framework's saddle — a self-dual configuration whose classical action is fixed by the topology,

$$
S_{\mathrm{cl}}=\frac{8\pi^2}{g^2}|\varrho|,
$$

by the saturated Bogomolny bound, and which is independent of every modulus: the instanton's size and position do not change the action. That is why the moduli integration is not Gaussian-suppressed and why the size integral becomes the central object.

### 2. The one-instanton measure and collective coordinates

The moduli space of the charge-one saddle is the five-dimensional family: four translations $x_{0\imath}$ and one dilatation $\rho$, the three global $\mathrm{SU}(2)$ orientations being in the orbit. Changing variables from the field to the coordinates $c_i$ of the saddle together with orthogonal fluctuations multiplies the measure by a Jacobian,

$$
\mathcal{D}\xi_{\mathrm{pot}}=\prod_i dc_i\sqrt{\det\Bigl(\Bigl\langle\frac{\partial\xi_{\mathrm{pot},0}}{\partial c_i},\frac{\partial\xi_{\mathrm{pot},0}}{\partial c_j}\Bigr\rangle\Bigr)}\,\mathcal{D}\xi_{\mathrm{pot},\perp},
$$

so each zero mode becomes an integral over its coordinate with a measure fixed by the field-space metric, and the determinant is the overlap matrix of the tangent vectors. The classical part of the one-instanton contribution is

$$
Z_{\mathrm{cl},1}\propto\int d^4r_0\int_0^\infty\frac{d\rho}{\rho^5}\,\exp(-8\pi^2/g^2),
$$

with the weight $\rho^{-5}$ the measure factor of the four translations and the scale — the Jacobian of the five collective coordinates, carrying the dimension of the volume element $d^4r_0\,d\rho\,\rho^{-1}\cdot(\text{scale weight})$. The translations integrate to the four-volume $VT$ of the box, so

$$
Z_{\mathrm{cl},1}\propto VT\int_0^\infty\frac{d\rho}{\rho^5}\,\exp(-8\pi^2/g^2).
$$

The one-loop determinant multiplies this by a power of the coupling and, through renormalisation, by the running of $g$ with the scale — the dimensional transmutation of the renormalisation group, in which the dimensionless coupling is replaced by $g(\rho)$ evaluated at the instanton size, with the 't Hooft structure

$$
Z_1\propto VT\int_0^\infty\frac{d\rho}{\rho^5}\Bigl(\frac{8\pi^2}{g^2(\rho)}\Bigr)^{2N}\exp(-8\pi^2/g^2(\rho)),
$$

the power of the coupling coming from the one-loop fluctuation determinant and the running from the beta function. The combination is scale independent at one loop; the framework's contribution is the moduli space whose measure this is, and the determinant, the running and the numerical prefactor are imported.

### 3. The theta vacuum and the sum over sectors

Configurations fall into topological sectors labelled by $\varrho\in\mathbb{Z}$, and

$$
Z=\sum_{\varrho\in\mathbb{Z}}Z_\varrho,\qquad Z_\varrho=\int_{\mathcal{A}\in\text{sector }\varrho}\mathcal{D}\mathcal{A}\,\exp(-S[\mathcal{A}]).
$$

A local action cannot mix sectors, since $\varrho$ is topological, but the vacuum need not be a definite-$\varrho$ state. The theta vacuum is the superposition

$$
|\theta_{\mathrm{vac}}\rangle=\sum_{\varrho\in\mathbb{Z}}\exp(+i\varrho\theta_{\mathrm{vac}})\,|\varrho\rangle,\qquad Z(\theta_{\mathrm{vac}})=\sum_{\varrho\in\mathbb{Z}}\exp(i\varrho\theta_{\mathrm{vac}})\,Z_\varrho,
$$

the sign in the ket being the one for which the charge operator acts as $\varrho_{\mathrm{fop}}|\theta_{\mathrm{vac}}\rangle=-i\partial|\theta_{\mathrm{vac}}\rangle/\partial\theta_{\mathrm{vac}}$, and the sum being the Fourier transform of the charge distribution. The construction is exactly the one that makes the partition function depend on the topological angle and preserves cluster decomposition: a definite-$\varrho$ superposition is not clustered, while the $|\theta_{\mathrm{vac}}\rangle$ one is the unique one that is, up to the standard subtleties. $\theta_{\mathrm{vac}}$ is the vacuum angle: it multiplies the integer topological charge, so it is real.

The theta dependence enters through $\exp(i\varrho\theta_{\mathrm{vac}})Z_\varrho=\exp(i\varrho\theta_{\mathrm{vac}})(\text{positive})\exp(-8\pi^2|\varrho|/g^2)$, so the partition function is a sum of contributions suppressed by $\exp(-8\pi^2|\varrho|/g^2)$. Two properties matter: the periodicity

$$
Z(\theta_{\mathrm{vac}}+2\pi)=\sum_\varrho\exp(i\varrho(\theta_{\mathrm{vac}}+2\pi))Z_\varrho=\sum_\varrho\exp(i\varrho\theta_{\mathrm{vac}})Z_\varrho=Z(\theta_{\mathrm{vac}}),
$$

since $\exp(2\pi i\varrho)=1$ for integer $\varrho$; and the small-angle behaviour, where expanding the one-instanton–anti-instanton sector at leading order gives the vacuum energy density

$$
\mathcal{E}(\theta_{\mathrm{vac}})=\mathcal{E}_0-2K\cos\theta_{\mathrm{vac}}\,\exp(-8\pi^2/g^2)+\cdots,\qquad K>0,
$$

so that the topological susceptibility is

$$
\xi_t=\frac{d^2\mathcal{E}}{d\theta^2}\Big|_{\theta_{\mathrm{vac}}=0}=2K\,\exp(-8\pi^2/g^2)+\cdots.
$$

Both were checked on a model instanton sum $Z(\theta_{\mathrm{vac}})=\sum_{\varrho=-2}^{2}\exp(i\varrho\theta_{\mathrm{vac}})Z_\varrho$ with symmetric weights: the periodicity residual $|Z(\theta_{\mathrm{vac}})-Z(\theta_{\mathrm{vac}}+2\pi)|$ was zero to machine precision, and the numerical second derivative of $2K\cos\theta_{\mathrm{vac}}$ at $\theta_{\mathrm{vac}}=0$ returned $2K$ to six digits. The periodicity is a property of the integer charge and not of the framework; the susceptibility is the physical content of the semiclassical sum.

### 4. The dilute instanton gas

The gas approximation treats the configuration as a dilute medium of well-separated instantons and anti-instantons of typical size $\rho_c$, whose density is small when $\exp(-8\pi^2/g^2)\ll1$. Then each sector is a product of independent single-instanton contributions, interactions are neglected, and the partition function exponentiates into the pressure of a gas of charged objects,

$$
Z(\theta_{\mathrm{vac}})\approx\exp\bigl[VT\,(\text{instanton density})(\exp(i\theta_{\mathrm{vac}})+\exp(-i\theta_{\mathrm{vac}}))\bigr]=\exp\bigl[2VTK\exp(-S_I)\cos\theta_{\mathrm{vac}}\bigr],
$$

reproducing the vacuum energy above and exhibiting the exponentiation cluster decomposition requires. The gas is the semiclassical counterpart of a plasma of electric and magnetic charges in two dimensions: the instantons are the charged objects, the theta angle is a chemical potential conjugate to the charge, and the Debye screening of the topological charge is the exponentiation.

The approximation has a sharp domain of validity, and its failure is the physically important part: the size integral

$$
\int_0^\infty\frac{d\rho}{\rho^5}(\text{one-loop factors})
$$

is infrared divergent in the pure connection theory at large $\rho$, because the one-loop factor grows with $\rho$ faster than the measure suppresses it — in $\mathrm{SU}(2)$ pure Yang–Mills the integrand behaves as $\rho^{b_0-5}$ with $b_0=\tfrac{22}{3}$, so it grows, and the contribution of large instantons is not controlled by the semiclassical expansion. The dilute-gas picture is reliable only for instantons small compared with the QCD scale, where the running coupling is weak, and the large-size region requires either the full non-perturbative treatment or the additional suppression supplied by light fermions.

### 5. The one-loop prefactor and dimensional transmutation

The Gaussian integration over fluctuations contributes a determinant whose $\rho$-dependence is fixed by the renormalisation group: it scales as a power of $\mu\rho$, so

$$
Z_1\propto VT\int_0^\infty\frac{d\rho}{\rho^5}(\mu\rho)^{b_0}\Bigl(\frac{8\pi^2}{g^2(\rho)}\Bigr)^{2N}\exp(-8\pi^2/g^2(\rho)),
$$

with $b_0$ the one-loop coefficient of the beta function and $\mu$ the renormalisation scale. For $\mathrm{SU}(2)$ with $N_f$ light Dirac flavours,

$$
b_0=\frac{11}{3}C_2(\mathrm{SU}(2))-\frac{2}{3}\sum_{\text{Weyl}}T(R)=\frac{22}{3}-\frac{2}{3}\cdot2N_fT(\text{defining})=\frac{22}{3}-\frac{2N_f}{3}=\frac{22-2N_f}{3},
$$

using $C_2(\mathrm{SU}(2))=2$, the Dynkin index $T(\text{defining})=\tfrac12$, and the convention in which the subtraction is the sum over Weyl fermions — each Dirac flavour contributing two Weyl fermions, so the sum is $2N_f\cdot\tfrac12=N_f$ and the matter term is $-\tfrac23N_f$, not $-\tfrac13N_f$. For the pure connection theory $b_0=22/3$ either way; asymptotic freedom is lost at $N_f=11$ Dirac flavours, where this coefficient vanishes.

Dimensional transmutation trades the running coupling for a scale $\Lambda$,

$$
\frac{8\pi^2}{g^2(\rho)}=b_0\ln\frac{1}{\Lambda\rho},
$$

the one-loop solution of the renormalisation-group equation, and substitution gives

$$
Z_1\propto VT\,\Lambda^{b_0}\int_0^\infty d\rho\,\rho^{b_0-5}\Bigl(\ln\frac{1}{\Lambda\rho}\Bigr)^{2N},
$$

manifestly independent of $\mu$ and controlled by the single dimensionful parameter $\Lambda$. The exponent $b_0-5$ is the balance between the measure $\rho^{-5}$ and the one-loop factor $\rho^{b_0}$: for $\mathrm{SU}(2)$ pure Yang–Mills it is $b_0-5=7/3>0$, and the integrand grows with $\rho$ — the infrared divergence has its origin in this exponent and not in the classical measure.

The 't Hooft vertex: with light fermions present, the index theorem supplies $2T(R)k$ fermion zero modes in the background and the fermionic measure must be saturated by them; for the defining representation of $\mathrm{SU}(2)$ and $k=1$ there is one zero mode per flavour, so the one-instanton amplitude carries a factor

$$
\prod_{f=1}^{N_f}m_f
$$

for massive flavours and vanishes when any flavour is massless. The resulting $2N_f$-fermion interaction is the 't Hooft vertex, its structure fixed by the zero-mode count and not by the algebra: the algebra supplies the saddle, the topology and the density, while the count of legs and the vertex come from the index theorem and the fermionic measure.

### 6. The biquaternion reading and the gaps

The saddle is the framework's: the self-dual connection is the BPST instanton built in $\mathrm{SU}(2)=\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_\Phi$, its action fixed by the Bogomolny bound — and it is an object of the non-abelian factor and not of the abelian centre, since a smooth abelian configuration of finite action has $\varrho=0$ on $\mathbb{R}^4$, so the semiclassical expansion of the Maxwell sector has no instanton saddle at all.

The density is the framework's in the abelian case and the matrix trace otherwise: in the abelian sector the theta-term integrand is proportional to $I_2=\vec E\cdot\vec B$; in the non-abelian sector it is $\operatorname{Tr}(F\wedge F)$ with the matrix trace, which the rank-two, single-slot biquaternion norm does not supply — so the sum over sectors is written in components rather than in the biquaternion-norm invariant calculus.

The moduli are the framework's: the collective-coordinate measure integrates over the ADHM moduli space, whose dimension $8k$ and physical dimension $8k-3$ come from the quaternionic quotient, the five collective coordinates of the charge-one saddle being the datum $\rho$ together with the translations of the quaternionic coordinate.

The dynamics is imported: the measure, the Faddeev–Popov procedure, the one-loop determinants, the beta function and the numerical prefactors are quantum field theory — the algebra is a complexified classical structure, containing no $\frac{1}{2\pi}$, no running coupling and no action principle of its own, so the semiclassical expansion is a physical use of the framework's topology that the framework itself cannot validate, and it is validated by the standard quantum field theory of the companion quantisation articles.

## Five-Sentence Summary

1. Steepest descent around the self-dual saddle gives $S_{\mathrm{cl}}=8\pi^2|\varrho|/g^2$, independent of every modulus, which is why the moduli integration is not suppressed and the size integral dominates.
2. The collective-coordinate measure over the five-dimensional charge-one moduli space yields $Z_{\mathrm{cl},1}\propto VT\int d\rho\,\rho^{-5}\exp(-8\pi^2/g^2)$, and with the one-loop determinant the weight $\rho^{-5}(\mu\rho)^{b_0}(8\pi^2/g^2(\rho))^{2N}\exp(-8\pi^2/g^2(\rho))$.
3. Summing over sectors with phases $\exp(i\varrho\theta_{\mathrm{vac}})$ gives a $2\pi$-periodic partition function, a vacuum energy $\mathcal{E}_0-2K\cos\theta_{\mathrm{vac}}\exp(-8\pi^2/g^2)$ and susceptibility $\xi_t=2K\exp(-8\pi^2/g^2)$, verified to machine precision and six digits.
4. The dilute gas exponentiates into $2VTK\exp(-S_I)\cos\theta_{\mathrm{vac}}$, but is infrared divergent at large $\rho$ since $\rho^{b_0-5}$ with $b_0=22/3$ grows, so it holds only for instantons small against the QCD scale.
5. Dimensional transmutation replaces $g$ by $\Lambda$ through $8\pi^2/g^2(\rho)=b_0\ln(1/\Lambda\rho)$, with $b_0=(22-2N_f)/3$, losing asymptotic freedom at $N_f=11$, while the framework supplies the saddle and moduli and imports all the dynamics.

## One-Sentence Version

The framework's instanton supplies the saddle, the density and the moduli, and standard quantum field theory turns them into a theta-dependent, $2\pi$-periodic, dilute-gas vacuum energy — $2K\exp(-8\pi^2/g^2)\cos\theta_{\mathrm{vac}}$ at leading order — whose large-instanton divergence and one-loop prefactor the framework cannot supply.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the entire phase-integral section (Maslov phases, the Bohr–Sommerfeld condition with its $5\times10^{-9}$ and $2\times10^{-9}$ residuals and the $-4.6\%$, $-0.88\%$, $-0.37\%$, $-0.21\%$ errors, and the tunnelling exponent with the $10^{-9}$ agreement and Kemble's formula); and the discussion of which companion quantisation articles own the path integral.

Kept: the claim with the action, the periodicity and the exponential; the frame displays with $\varrho\in\mathbb{Z}$ and the Bogomolny bound; the d'Alembertian and $c=1/\sqrt{\epsilon\mu}$; the partition function display; the standard-machinery qualification; $S_{\mathrm{cl}}=8\pi^2|\varrho|/g^2$ and modulus independence; the five collective coordinates with the $\mathrm{SU}(2)$ orbit; the Jacobian display; both $Z_{\mathrm{cl},1}$ displays with $\rho^{-5}$ and $VT$; the 't Hooft prefactor display with $2N$; the sector sum, theta-vacuum display, sign convention and cluster-decomposition argument; the realness of $\theta_{\mathrm{vac}}$; the periodicity display; the energy density with $K>0$; the susceptibility display; both numerical checks; the gas display with $2VTK\exp(-S_I)$; the plasma analogy; the divergence with $\rho^{b_0-5}$ and $b_0=22/3$; the validity restriction; the $(\mu\rho)^{b_0}$ display; the beta-function computation with $C_2=2$, $T=\tfrac12$, the Weyl convention and $N_f=11$; the transmutation display and the $\rho^{b_0-5}$ integral; $b_0-5=7/3>0$; the 't Hooft vertex with $2T(R)k$, $\prod m_f$ and the massless vanishing; and all four reading bullets with $8k$, $8k-3$ and the imported-dynamics qualification.
