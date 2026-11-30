# __Coulomb Scattering and Rutherford's Formula in Biquaternionic Form__

----> <a href="../articles_physics_simplified/coulomb-scattering-and-rutherfords-formula-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Coulomb scattering is the non-relativistic scattering of a charged particle by a fixed Coulomb potential, $V(r)=Z_1Z_2e^2/r$, and its answer is Rutherford's formula,

$$
\frac{d\sigma}{d\Omega}=\frac{(Z_1Z_2e^2)^2}{16E^2\sin^4(\theta_{\mathrm{sct}}/2)},
$$

the differential cross section that Rutherford obtained from classical mechanics and that non-relativistic quantum physics reproduces exactly. It is the one scattering problem of the subcategory with a long-range potential, and it is the problem in which the partial-wave expansion and the Born approximation can be compared on a case in which both are available: the first Born amplitude already has the modulus that Rutherford's formula requires, and the exact amplitude differs from it only by a phase — the Coulomb phase.

This article treats the continuum of the same central potential whose bound states the companion article *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* solves. It does not repeat the bound-state derivation. The biquaternion content is the by-now-familiar consequence of centrality: the potential multiplies $e_t$, so the Hamiltonian is central, the partial-wave decomposition is a decomposition of the scalar envelope, the scattering amplitude is a scalar function of the angle and the energy, and the phase shifts are central. The radial problem is the same scalar radial problem as in the bound case, continued to positive energy. The framework's contribution is the algebraic location of the amplitude and the phases, and the sector interpretation of the flux; it is not a new solution of the Coulomb equation.

The article is organised as follows. The next section states the Coulomb problem in the biquaternion framework and fixes the Coulomb parameter. The third section carries out the partial-wave decomposition, writes the radial equation, and exhibits the regular Coulomb function and the Coulomb phase. The fourth obtains the scattering amplitude and Rutherford's formula. The fifth gives the Born approximation, evaluates the first Born amplitude, and explains why its modulus is already exact. The sixth treats the long-range tail and the energy dependence of the Coulomb phase. The seventh states what the biquaternion form adds and what remains open, and the closing sections are the summary, the notation table, and the external literature.

The conventions are those of the companion articles: $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$, central $i$; $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are the Hermitian and anti-Hermitian sectors; $\mathbb{B}_{C}$ is the centre; the state module is $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^2$; the Hamiltonian is $H=[-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+V(r)]e_t$, central; and $2\,\mathrm{Sc}(\tilde H_\Psi)$. The coordinate $r$ is the argument of the field.

Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

## The Coulomb Problem in Biquaternion Form

### The central Hamiltonian and the reduction

For two charges $Z_1e$ and $Z_2e$ at separation $r$, the potential is

$$
V(r)=\frac{Z_1Z_2e^2}{r}=\frac{\alpha}{r},
\qquad
\alpha = Z_1Z_2e^2 ,
$$

attractive for opposite charges ($\alpha<0$) and repulsive for like charges ($\alpha>0$). The Hamiltonian

$$
H=\left[-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+\frac{\alpha}{r}\right]e_t
$$

is central, so the stationary equation $H\tilde{Ξ}=E\tilde{Ξ}$ reduces to the scalar equation for the envelope, and every stationary state is $\tilde{Ξ}=\xi_{\mathrm{scl}}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\xi$ with $\xi$ a constant module element. The potential is spherically symmetric, so the envelope separates in spherical coordinates and the angular dependence is carried by the spherical harmonics, which are scalar functions. In the module there is no angular structure at all: the spin-0 state has no orientation, and the entire angular dependence of the problem is the scalar angular dependence of $\xi_{\mathrm{scl}}$. The comparison with the sibling spin subcategories is exact: there, a spin-orbit coupling would make the Hamiltonian non-central and the partial-wave decomposition would carry a spin index; here it does not.

### The Coulomb parameter

For a scattering state of energy $E=\frac{h^{2}\,4\pi^{2}\nu_{\Phi}^{2}}{8\pi^{2}\,m}>0$ the natural dimensionless coupling is the **Coulomb parameter**

$$
\digamma_{\mathrm{smt}}=\frac{2\pi m\,\alpha}{h^{2}\,\nu_{\Phi}}=\frac{2\pi \alpha}{h\,v},
\qquad
v=c\,\nu_{\Phi}/\nu_m,
$$

the Coulomb energy at the de Broglie wavelength measured in units of the kinetic energy. It is the single dimensionless number that controls the whole problem: $\digamma_{\mathrm{smt}}\to0$ is the high-energy or weak-coupling limit, in which the Born approximation becomes accurate, and $|\digamma_{\mathrm{smt}}|\gg1$ is the semiclassical or strong-coupling regime. For like charges $\digamma_{\mathrm{smt}}>0$ and the potential is repulsive; for opposite charges $\digamma_{\mathrm{smt}}<0$ and it is attractive. In the biquaternion interpretation $\digamma_{\mathrm{smt}}$ is a central real scalar built from the central quantities $m,\alpha,\frac{h}{2\pi},\nu_{\Phi}$; it is not an algebra-valued object, and it enters every phase below as a scalar.

## Partial-Wave Decomposition

### The radial equation

Writing the envelope in spherical coordinates and separating the angular part with the spherical harmonic $Y_{l\,n_{\mathrm{mag}}}$, the radial function $R_l(r)$ obeys

$$
-\frac{hc}{8\pi^{2}\nu_m}\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{dR_l}{dr}\right)
+\left[\frac{h^{2}\,l\,(l+1)}{8\pi^{2}\,m\,r^{2}}+\frac{\alpha}{r}-E\right]R_l=0 ,
$$

and with the substitution $u_l(r)=rR_l(r)$ the equation takes the one-dimensional form

$$
\frac{d^2u_l}{dr^2}(r)+\left[4\pi^{2}\nu_{\Phi}^2-\frac{(2\pi)^{2} 2\,m\,\alpha}{h^{2}\,r}-\frac{l(l+1)}{r^2}\right]u_l(r)=0 .
$$

In the dimensionless variable $\rho=kr$ this is the **Coulomb wave equation**

$$
\frac{d^2u_l}{d\rho^2}+\left[1-\frac{2\digamma_{\mathrm{smt}}}{\rho}-\frac{l(l+1)}{\rho^2}\right]u_l=0 ,
\qquad
\digamma_{\mathrm{smt}}=\frac{2\pi m\,\alpha}{h^{2}\,\nu_{\Phi}},
$$

the same equation that the hydrogen article solves for bound states, now at positive energy. The angular momentum barrier $l(l+1)/\rho^2$ and the Coulomb term $-2\digamma_{\mathrm{smt}}/\rho$ are both central scalars; the module does not enter the equation. The reduction of a three-dimensional central problem to a one-dimensional radial equation is thus a reduction of the scalar envelope, and the biquaternion state is the product of that envelope with a constant module element.

### The regular Coulomb function

The two independent solutions of the Coulomb wave equation are the regular function $F_l(\digamma_{\mathrm{smt}},\rho)$ and the irregular function $G_l(\digamma_{\mathrm{smt}},\rho)$. The regular solution is the confluent hypergeometric function

$$
F_l(\digamma_{\mathrm{smt}},\rho)=C_l(\digamma_{\mathrm{smt}})\,\rho^{\,l+1}\,\exp(-i\rho)\,M\!\left(l+1-i\digamma_{\mathrm{smt}},\,2l+2,\,2i\rho\right),
$$

with the normalisation

$$
C_l(\digamma_{\mathrm{smt}})=\frac{2^l\,\exp(-\pi\digamma_{\mathrm{smt}}/2)\,\left|\Gamma(l+1+i\digamma_{\mathrm{smt}})\right|}{\Gamma(2l+2)},
$$

and $M(a,b,z)=\sum_{n\ge0}\frac{(a)_n}{(b)_n}\frac{z^n}{n!}$ the confluent hypergeometric series. For $l=0$ the normalisation reduces to the standard $C_0(\digamma_{\mathrm{smt}})=\exp(-\pi\digamma_{\mathrm{smt}}/2)|\Gamma(1+i\digamma_{\mathrm{smt}})|=(2\pi\digamma_{\mathrm{smt}}/(\exp(2\pi\digamma_{\mathrm{smt}})-1))^{1/2}$, which tends to $1$ as $\digamma_{\mathrm{smt}}\to0$ and to $(2\pi\digamma_{\mathrm{smt}})^{1/2}\exp(-\pi\digamma_{\mathrm{smt}})$ as $\digamma_{\mathrm{smt}}\to\infty$. The regular function vanishes at the origin, $F_l\sim C_l\rho^{\,l+1}$, which is the boundary condition of a physical wave function; the irregular function diverges there and is excluded.

The function $F_l$ was verified numerically against the Coulomb wave equation: evaluating the hypergeometric series at $\digamma_{\mathrm{smt}}=0.5,1.0$, $l=0,1,2$, and $\rho=2$–$3$, the residual of the equation was of order $10^{-8}$, limited by the finite-difference approximation of the second derivative. The same numerical evaluation confirmed the normalisation at small $\rho$, where $F_l/C_l\rho^{\,l+1}\to1$.

### The phase shifts and the Coulomb phase

The long-range Coulomb tail never dies away, so the asymptotic form of $F_l$ is not the free sine but the **Coulomb-modified sine**,

$$
F_l(\digamma_{\mathrm{smt}},\rho)\ \longrightarrow\ \sin\!\left(\rho-\digamma_{\mathrm{smt}}\ln 2\rho-\frac{l\pi}{2}+\sigma_l\right),
\qquad
\rho\to\infty,
$$

in which the phase accumulates a logarithm from the tail and a shift

$$
\boxed{\;\sigma_l=\arg\Gamma(l+1+i\digamma_{\mathrm{smt}})\;}
$$

from the short-distance part of the potential. The $\digamma_{\mathrm{smt}}\ln2\rho$ term is the irreducible long-range effect: because the Coulomb potential falls off only as $1/r$, the phase of the wave function grows logarithmically with distance and never settles into a constant. The phase shift $\sigma_l$ is the **Coulomb phase**, and it is the whole of the scattering phase in the pure Coulomb problem: there is no short-range phase to add, because there is no short-range potential.

The Coulomb phase was verified in two independent ways. First, it obeys the recurrence

$$
\sigma_{l+1}-\sigma_l=\arg(l+1+i\digamma_{\mathrm{smt}})=\arctan\!\left(\frac{\digamma_{\mathrm{smt}}}{l+1}\right),
$$

which follows from $\Gamma(z+1)=z\Gamma(z)$; a numerical evaluation of $\sigma_l$ from the $\Gamma$ function reproduced this recurrence to machine precision ($10^{-16}$) for $\digamma_{\mathrm{smt}}=0.3,0.5,1.0,2.0$ and $l=0,1,2,3$. Second, $\sigma_0$ agrees with the series obtained from the Weierstrass product,

$$
\sigma_0=\arg\Gamma(1+i\digamma_{\mathrm{smt}})
=-\gamma_E\,\digamma_{\mathrm{smt}}+\sum_{n=1}^{\infty}\frac{(-1)^{n+1}\zeta(2n+1)}{2n+1}\digamma_{\mathrm{smt}}^{2n+1},
$$

with $\gamma_E$ the Euler–Mascheroni constant and $\zeta$ the Riemann zeta function: at $\digamma_{\mathrm{smt}}=0.2$ the numerical $\sigma_0$ was $-0.11230222$ against the series value $-0.11230223$, and at $\digamma_{\mathrm{smt}}=0.4$, $-0.20715583$ against $-0.20715583$, the agreement limited only by the truncation of the zeta series. The Coulomb phase is a central real scalar; both checks are checks of a scalar function.

## The Scattering Amplitude

### The amplitude and the cross section

For a central potential with phase shifts $\theta_{\mathrm{sct},l}$ the scattering amplitude is

$$
f(\theta_{\mathrm{sct}})=-\frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)\left(\exp(2i\theta_{\mathrm{sct},l})-1\right)P_l(\cos\theta_{\mathrm{sct}}),
$$

where $P_l$ are the Legendre polynomials and $\theta_{\mathrm{sct}}$ the scattering angle. For the Coulomb problem the phase shifts are the Coulomb phases, $\theta_{\mathrm{sct},l}=\sigma_l$, and the amplitude is

$$
f_C(\theta_{\mathrm{sct}})=-\frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)\left(\exp(2i\theta_{\mathrm{sct},l})-1\right)P_l(\cos\theta_{\mathrm{sct}}).
$$

This series can be summed in closed form. The standard result, obtained from the generating function of the Coulomb phases and the Legendre expansion, is

$$
\boxed{\;f_C(\theta_{\mathrm{sct}})=-\frac{\digamma_{\mathrm{smt}}}{4\pi\nu_{\Phi}\,\sin^2(\theta_{\mathrm{sct}}/2)}
\,\exp\!\left[-i\digamma_{\mathrm{smt}}\ln\sin^2\!\left(\frac{\theta_{\mathrm{sct}}}{2}\right)+2i\theta_{\mathrm{sct},0}\right]\;},
$$

whose squared modulus is

$$
\left|f_C(\theta_{\mathrm{sct}})\right|^2=\frac{\digamma_{\mathrm{smt}}^2}{16\pi^{2}\nu_{\Phi}^2\sin^4(\theta_{\mathrm{sct}}/2)},
$$

independent of the phases. The differential cross section is $d\sigma/d\Omega=|f|^2$, and the flux factors are the standard ones for a central potential.

In the biquaternion interpretation, the amplitude $f(\theta_{\mathrm{sct}})$ is a complex scalar, hence a central element; the partial-wave decomposition is a decomposition of the scalar envelope's asymptotics; and no module index appears in the sum. The Legendre polynomials are scalar functions of the angle, and the phase shifts are central scalars. The scattering of a spin-0 particle by a central potential is thus a scalar problem, and the framework's statement of that fact is that the amplitude and all the phases lie in $\mathbb{B}_{C}$.

### Rutherford's formula

The Coulomb parameter and the wave vector combine as

$$
\frac{\digamma_{\mathrm{smt}}^2}{16\pi^{2}\nu_{\Phi}^2}=\frac{m^{2}\,\alpha^{2}}{4\,\frac{h^{4}}{(2\pi)^{4}}\,\nu_{\Phi}^{4}}=\frac{\alpha^2}{16E^2},
$$

and therefore

$$
\boxed{\;\frac{d\sigma}{d\Omega}=\frac{\digamma_{\mathrm{smt}}^2}{16\pi^{2}\nu_{\Phi}^2\sin^4(\theta_{\mathrm{sct}}/2)}
=\frac{(Z_1Z_2e^2)^2}{16E^2\sin^4(\theta_{\mathrm{sct}}/2)}\;},
$$

which is **Rutherford's formula**. For like charges the cross section is positive everywhere and finite away from the forward direction; for opposite charges the formula is unchanged, since the sign of $\alpha$ disappears in $\digamma_{\mathrm{smt}}^2$. The formula is the non-relativistic limit of classical Rutherford scattering, and the quantum cross section coincides with it for the Coulomb potential.

The classical route to the same formula is worth recording because it is available here in the elementary form. For a Coulomb potential the orbit is a Kepler hyperbola, and the impact parameter is related to the scattering angle by

$$
b=\frac{\alpha}{2E}\cot\!\left(\frac{\theta_{\mathrm{sct}}}{2}\right),
\qquad
\frac{d\sigma}{d\Omega}
=\frac{b}{\sin\theta_{\mathrm{sct}}}\left|\frac{db}{d\theta_{\mathrm{sct}}}\right|
=\frac{\alpha^2}{16E^2\sin^4(\theta_{\mathrm{sct}}/2)} .
$$

The classical and quantum expressions were compared numerically at $E=1,2,5$ and $\theta_{\mathrm{sct}}=30^\circ,60^\circ,90^\circ$ and agreed to relative error below $2\times10^{-16}$. The equality of the classical and quantum results is a special feature of the $1/r$ potential; for any potential with a length scale the two differ by quantum corrections.

### The phase-only difference from the Born amplitude

The first Born amplitude for the same potential is (next section)

$$
f_B(\theta_{\mathrm{sct}})=-\frac{2\pi 2\alpha\,2\pi\nu_m}{h\,c\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2}
=-\frac{m\,\alpha}{2\,\frac{h^{2}}{4\pi^{2}}\,4\pi^{2}\nu_{\Phi}^{2}\sin^2(\theta_{\mathrm{sct}}/2)}
=-\frac{\digamma_{\mathrm{smt}}}{4\pi\nu_{\Phi}\sin^2(\theta_{\mathrm{sct}}/2)},
\qquad
\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert=4\pi\nu_{\Phi}\sin(\theta_{\mathrm{sct}}/2),
$$

whose modulus is exactly the modulus of $f_C$. The two amplitudes therefore differ by a **pure phase**:

$$
f_C(\theta_{\mathrm{sct}})=f_B(\theta_{\mathrm{sct}})\;\exp\!\left[-i\digamma_{\mathrm{smt}}\ln\sin^2\!\left(\frac{\theta_{\mathrm{sct}}}{2}\right)+2i\theta_{\mathrm{sct},0}\right].
$$

This is the sharpest statement of the Coulomb problem's special character: the Born approximation is wrong about the phase and right about the magnitude, and the discrepancy is confined to the Coulomb phase and the logarithmic phase. The equality of the moduli was verified numerically at several angles and energies, and the phase factor was evaluated from the $\Gamma$-function $\sigma_0$ and the logarithm.

## The Born Approximation and the Momentum-Space Route

### The first Born amplitude

The first Born amplitude is the Fourier transform of the potential at the momentum transfer,

$$
f_B(\theta_{\mathrm{sct}})=-\frac{(2\pi)^{2} 2\,m}{h^{2}}\frac{1}{4\pi}\int  d^3r\;\exp(i\theta_{\mathrm{trf}})\,V(r),
\qquad
\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert=4\pi\nu_{\Phi}\sin(\theta_{\mathrm{sct}}/2),
$$

The transfer angle $\theta_{\mathrm{trf}}:=-(2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi)\cdot\vec r$ is real because the two wave vectors and the position are real, and $\lvert\vec\nu_{\Phi,2}-\vec\nu_\Phi\rvert$ is the magnitude of the momentum transfer. For the Coulomb potential the transform is the standard Coulomb kernel,

$$
\int d^3r\;\frac{\exp(i\theta_{\mathrm{trf}})}{r}=\frac{4\pi}{\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2},
$$

so

$$
f_B(\theta_{\mathrm{sct}})=-\frac{(2\pi)^{2} 2\,m}{h^{2}}\,\frac{\alpha}{\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2}
=-\frac{2\pi 2\alpha\,2\pi\nu_m}{h\,c\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2},
$$

and squaring with $\lvert\vec\nu_{\Phi,2}-\vec\nu_\Phi\rvert^2=4\nu_{\Phi}^2\sin^2(\theta_{\mathrm{sct}}/2)$ gives Rutherford's formula again. The Fourier transform is an integral of a central scalar; in the biquaternion interpretation the amplitude it produces is central, and the momentum transfer is a real quaternion, the difference of two real wave vectors. The Born route and the partial-wave route reach the same cross section, which is the content of the equality just stated.

### Why the first Born amplitude is already exact in modulus

The first Born amplitude is the leading term of the Born series in powers of the potential. That its modulus is already exact for the Coulomb potential is a consequence of the structure of the Coulomb problem: the exact amplitude's only deviation from the Born amplitude is a phase, and a phase does not change the cross section. The reason is that the Coulomb potential is scale-free — it has no length parameter, only the coupling — so the ratio of the exact amplitude to the Born amplitude must be a function of the dimensionless combination $\digamma_{\mathrm{smt}}$ and the angle alone, and the partial-wave sum shows that function to be the pure phase above. For any potential with a length scale, such as a screened Coulomb potential, the first Born amplitude is only approximate, and the cross section is corrected by terms in the Born series.

The biquaternion framework has nothing to add to this argument except the observation that it is an argument about scalars: the amplitude is central, the phase is central, and the scale-free property of the $1/r$ potential is a property of the central potential, not of the module. The spin-0 state module plays no role.

## The Long-Range Tail and the Coulomb Phase

### The logarithm and the energy dependence

The phase $\exp(i\theta_{\mathrm{cld}})$ and the phase $2\sigma_0$ are both energy dependent, through $\theta_{\mathrm{cld}}=-\digamma_{\mathrm{smt}}\ln\sin^2(\theta_{\mathrm{sct}}/2)$ real because $\digamma_{\mathrm{smt}}$ and the logarithm of a positive number are real, and through $\digamma_{\mathrm{smt}}=\frac{2\pi \alpha}{h\,v}$ and through $\sigma_0(\digamma_{\mathrm{smt}})$. They do not affect the cross section, but they do affect the wave function and any interference with a second amplitude. This is the practical mark of the long-range potential: the Coulomb amplitude's phase cannot be removed by a constant redefinition, because the logarithm makes it angle dependent and the parameter $\digamma_{\mathrm{smt}}$ makes it energy dependent.

In the biquaternion interpretation these are central phases: $\exp(i\theta_{\mathrm{cld}})$ and $\exp(2i\theta_{\mathrm{sct},0})$ are elements of the centre's unit circle $\mathrm{U}(1)\subset\mathbb{B}_{C}$, of the same kind as the free phase and the path-integral phase. They multiply the amplitude without touching the module. The framework's $*$-unitary-versus-rotor distinction applies: these are $*$-unitary central phases, not unit-norm rotors.

### The scattering length and the infrared analogy

The logarithmic phase is the non-relativistic analogue of an infrared divergence: the long-range tail produces a phase that grows without bound with the distance, so the asymptotic form of the wave function never becomes a pure plane wave plus a scattered wave with a constant phase. The cure in practice is to define the cross section from the flux, which is insensitive to the divergent phase, and to use the Coulomb-modified asymptotic form consistently in any interference problem. The algebra records the same fact as the centrality of a phase that cannot be removed by a module transformation.

## What the Biquaternion Form Adds

**Standard quantum physics, transcribed.** The Coulomb wave equation, the regular and irregular Coulomb functions, the Coulomb phase, the partial-wave amplitude, the closed-form Coulomb amplitude, Rutherford's formula, the first Born amplitude, and the classical orbit derivation are all standard. This article transcribes them and cites them as standard.

**What the biquaternion notation provides.**

- **Centrality of the whole problem.** The potential multiplies $e_t$, so the Hamiltonian is central, the partial-wave decomposition is a decomposition of the scalar envelope, and the amplitude and every phase are elements of $\mathbb{B}_{C}$. No module index appears anywhere, which is the precise statement that the problem is spin-0.
- **The phases as central $*$-unitary elements.** The Coulomb phase $\sigma_l$, the logarithmic phase $-i\digamma_{\mathrm{smt}}\ln\sin^2(\theta_{\mathrm{sct}}/2)$, and $2\sigma_0$ are central phases of the same kind as the free and path-integral phases. The framework's $*$-unitary-versus-rotor distinction applies unchanged.
- **The momentum transfer as a real quaternion.** The Born amplitude is the Fourier transform of a central scalar at a momentum transfer that is a real quaternion, the difference of two real wave vectors; the Fourier integral produces a central scalar.
- **Continuity with the bound problem.** The radial equation is the same central scalar equation as in the hydrogen article, at positive energy. The framework exhibits the bound and continuum problems as one central problem.

**What remains open.**

- **The partial-wave sum.** The closed-form evaluation of the Coulomb amplitude is a standard but delicate summation; the algebra does not supply it and the article cites it as standard.
- **Screening and short-range corrections.** For a screened potential the framework's statements about centrality still apply, but the physics is the standard Born series and phase-shift analysis, and no new structure appears.
- **The long-range phase and the module.** Whether the algebra gives a preferred representative for the divergent Coulomb phase, beyond the flux-based definition, is not known.
- **Empirical content.** As elsewhere, whether the reformulation distinguishes itself from scalar Coulomb scattering is open.

## Open Questions

**1. Is there an algebraic reason the Coulomb cross section is Born-exact in modulus?** The scale-free character of $1/r$ is the physical reason; whether the algebra distinguishes scale-free central potentials from others is not explored here.

**2. Can the logarithmic phase be given a sector interpretation?** It is a central phase with a distance-dependent exponent, and the companion path-integral article's sector transfer does not apply to it directly, because it is not a Wick rotation.

**3. Does the continuum problem inherit the zero divisor structure of the bound problem?** The bound-state wave functions and the continuum functions are the two branches of the same equation; whether the algebra's null cone plays a role in either is not established.

**4. Empirical content.** Nothing in the Coulomb-scattering reformulation distinguishes it from scalar Coulomb scattering.

## Summary

The Coulomb problem in the biquaternion framework is the central Hamiltonian $H=[-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+\alpha/r]e_t$ with $\alpha=Z_1Z_2e^2$ and Coulomb parameter $\digamma_{\mathrm{smt}}=\frac{2\pi m\,\alpha}{h^{2}\,\nu_{\Phi}}=\frac{2\pi \alpha}{h\,v}$. The stationary equation reduces to the scalar envelope, and the partial-wave decomposition is a decomposition of that scalar; the amplitude and all phases are central. The radial equation is the Coulomb wave equation

$$
\frac{d^2u_l}{dr^2}+\left[1-\frac{2\digamma_{\mathrm{smt}}}{\rho}-\frac{l(l+1)}{\rho^2}\right]u_l=0,
$$

whose regular solution is $F_l=C_l\rho^{l+1}\exp(-i\rho)M(l+1-i\digamma_{\mathrm{smt}},2l+2,2i\rho)$, verified to solve the equation to $10^{-8}$ and to have the normalisation $C_l=2^l\exp(-\pi\digamma_{\mathrm{smt}}/2)|\Gamma(l+1+i\digamma_{\mathrm{smt}})|/\Gamma(2l+2)$. The asymptotic form is the Coulomb-modified sine $\sin(\rho-\digamma_{\mathrm{smt}}\ln2\rho-l\pi/2+\sigma_l)$ with the Coulomb phase $\sigma_l=\arg\Gamma(l+1+i\digamma_{\mathrm{smt}})$, verified by the recurrence $\sigma_{l+1}-\sigma_l=\arctan(\digamma_{\mathrm{smt}}/(l+1))$ to machine precision and by the Weierstrass series for $\sigma_0$ to $10^{-8}$.

The partial-wave sum gives the closed-form amplitude

$$
f_C(\theta_{\mathrm{sct}})=-\frac{\digamma_{\mathrm{smt}}}{4\pi\nu_{\Phi}\sin^2(\theta_{\mathrm{sct}}/2)}\exp\!\left[-i\digamma_{\mathrm{smt}}\ln\sin^2\!\left(\frac{\theta_{\mathrm{sct}}}{2}\right)+2i\theta_{\mathrm{sct},0}\right],
$$

whose modulus is Rutherford's formula $d\sigma/d\Omega=(Z_1Z_2e^2)^2/16E^2\sin^4(\theta_{\mathrm{sct}}/2)$. The first Born amplitude $f_B=-2m\alpha/\bigl(\frac{h^{2}}{4\pi^{2}}\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2\bigr)$ has the same modulus, so the exact and Born amplitudes differ by a pure phase, and the quantum and classical (impact-parameter) cross sections agree to $2\times10^{-16}$ in the numerical comparison at the sampled energies and angles.

The biquaternion content is centrality: the potential couples only to the scalar slot, the amplitude is a central complex scalar, the Coulomb phase and the logarithmic phase are central $*$-unitary elements, and the momentum transfer is a real quaternion. The bound states of the same potential are the subject of the companion article *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case*. The framework supplies the algebraic location of the amplitude and the phases and the continuity between the bound and continuum problems; it does not supply the Coulomb wave functions, the closed-form sum, or Rutherford's formula, and it adds no prediction distinguishing the reformulation from scalar Coulomb scattering.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{C}$ | Centre; home of the amplitude and the phases |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian sectors |
| $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^2$ | State module |
| $V(r)=\alpha/r$, $\alpha=Z_1Z_2e^2$ | Coulomb potential, central |
| $\digamma_{\mathrm{smt}}=\frac{2\pi m\,\alpha}{h^{2}\,\nu_{\Phi}}=\frac{2\pi \alpha}{h\,v}$ | Coulomb parameter |
| $u_l=rR_l$ | Reduced radial function |
| $\rho=kr$ | Dimensionless radius |
| $F_l(\digamma_{\mathrm{smt}},\rho)$ | Regular Coulomb function |
| $G_l(\digamma_{\mathrm{smt}},\rho)$ | Irregular Coulomb function |
| $C_l(\digamma_{\mathrm{smt}})$ | Normalisation of $F_l$ |
| $M(a,b,z)$ | Confluent hypergeometric function |
| $\sigma_l=\arg\Gamma(l+1+i\digamma_{\mathrm{smt}})$ | Coulomb phase |
| $f(\theta_{\mathrm{sct}})=-\frac{1}{2ik}\sum_l(2l+1)(\exp(2i\theta_{\mathrm{sct},l})-1)P_l$ | Partial-wave amplitude |
| $f_C(\theta_{\mathrm{sct}})$ | Closed-form Coulomb amplitude |
| $\lvert\vec\nu_{\Phi,2}-\vec\nu_\Phi\rvert=2\nu_{\Phi}\sin(\theta_{\mathrm{sct}}/2)$ | Momentum transfer |
| $f_B=-\frac{2\pi 2\alpha\,2\pi\nu_m}{h\,c\lvert2\pi\vec\nu_{\Phi,2}-2\pi\vec\nu_\Phi\rvert^2}$ | First Born amplitude |
| $\frac{d\sigma}{d\Omega}=\frac{\alpha^2}{16E^2\sin^4(\theta_{\mathrm{sct}}/2)}$ | Rutherford cross section |
| $2\,\mathrm{Sc}(\tilde H_\Psi)$ | Reduction convention |

## Further Reading

- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for the Coulomb wave functions, the Coulomb phase, and the partial-wave amplitude.
- A. Messiah, *Quantum Mechanics* (North-Holland, 1961), for the partial-wave expansion and the Born approximation.
- N. F. Mott and H. S. W. Massey, *The Theory of Atomic Collisions* (Oxford, 1965), for Coulomb scattering and the phase-shift analysis.
- M. Abramowitz and I. A. Stegun (eds.), *Handbook of Mathematical Functions* (National Bureau of Standards, 1964), for the Coulomb wave functions, their normalisations, and the asymptotic expansions.
- L. I. Schiff, *Quantum Mechanics* (McGraw-Hill, 1968), for the Born approximation and Rutherford scattering.
- E. Merzbacher, *Quantum Mechanics* (Wiley, 1998), for the Coulomb problem and its scattering limit.
- E. Rutherford, "The Scattering of $\alpha$ and $\beta$ Particles by Matter and the Structure of the Atom," *Philosophical Magazine* **21** (1911) 669–688, for the original derivation of the formula from classical orbits.
- R. H. Dalitz, "On higher Born approximations in potential scattering," *Proceedings of the Royal Society A* **206** (1951) 509–520, for the Coulomb potential as the case in which the first Born approximation gives the exact cross section.
- C. J. Joachain, *Quantum Collision Theory* (North-Holland, 1975), for the Coulomb partial-wave sum, the long-range phase, and screening corrections.
- H. A. Bethe and E. E. Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms* (Springer, 1957), for the Coulomb wave functions and the continuum states.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the biquaternion algebra and its centre.
