# __Harmonic Elementary Particles and the Periodic System of Atoms (simplified)__

----> <a href="../articles_physics/harmonic-elementary-particles-and-the-periodic-system-of-atoms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The monochromatic sector of the programme's free charge–current field reduces cleanly and exactly to the Helmholtz equation — every monochromatic charge–current is $(\omega-\vec\nabla_\Phi)$ applied to a Helmholtz potential — but reading those potentials as elementary particles and ordering atoms on a just-intonation scale is an interpretation that imports both the frequencies and the masses, and its one quantitative prediction fails.

**Symbols:** $\tilde J_{\Phi,\mathrm{eg}}=i\rho+\vec J$ the charge–current biquaternion; $D_-=\partial/\partial\tau-i\nabla$ the mutual complex gradient with $\tau=r_t^{\prime}$; $\omega>0$ the monochromatic frequency; $\theta_{\mathrm{mat}}=\omega_n\tau$ the Matsubara angle with $\omega_n=2\pi n/\mathcal{B}$ real; $\tilde\Xi$, $\tilde\Xi_{nm}$ the Helmholtz potential and its spherical harmonics, $j_n$ the spherical Bessel function, $P_{nm}$ the Legendre function, $\theta_{\mathrm{azm}}$ the azimuthal angle; $\theta_{\mathrm{spa}}=(\vec\zeta,\vec r)$ the spatial angle; $\omega_0$ the frequency assigned to hydrogen; $\varrho_{\imath}$ the just-scale ratios; $\omega_{n\imath}$ the tone frequencies; $\vec u_x$ the radial unit vector, $r_{,\imath}$ the coordinate components.

## The Load-Bearing Ideas

### 1. Monochromatic solutions are Helmholtz potentials, and there is no eigenvalue problem

The programme's free-field law is $D_-\tilde J_{\Phi,\mathrm{eg}}=0$, whose scalar part is the conservation law $\partial\rho/\partial\tau+\operatorname{div}\vec J=0$ and whose vector part is the first-order inertia equation for the current. For a monochromatic field, $\tilde J=\tilde J(\vec r,\omega)\exp(-i\theta_{\mathrm{mat}})$, the substitution $\partial/\partial\tau\to-i\omega$ turns the law into $(\omega+\vec\nabla_\Phi)\tilde J=0$ — a first-order equation in which the frequency appears as a mass-like term. The factorisation $(\omega+\vec\nabla_\Phi)\circ(\omega-\vec\nabla_\Phi)=\omega^2+\Delta_\Phi$ is the Helmholtz operator, so every solution of $\Delta_\Phi\tilde\Xi+\omega^2\tilde\Xi=0$ generates a solution through $\tilde J=(\omega-\vec\nabla_\Phi)\circ\tilde\Xi$, and conversely every biamplitude is of that form. This is the cleanest part of the programme: the classification of monochromatic solutions is the classification of Helmholtz potentials, and the general solution is a superposition of plane waves over the sphere of radius $\omega$, $\tilde\Xi=\int_{|\vec\zeta|=\omega}\xi(\vec\zeta,\omega)\exp(-i\theta_{\mathrm{spa}})dS(\vec\zeta)$, so the frequency is the length of the wave vector. Crucially, $\Delta_\Phi\tilde\Xi+\omega^2\tilde\Xi=0$ admits every $\omega$: it is an eigenvalue equation only when a boundary condition is supplied, and the programme supplies none, so no discrete spectrum follows.

### 2. The spherical building blocks, and the one number they supply

The regular solutions in spherical coordinates are $\tilde\Xi_{nm}(\vec r,\omega)=j_n(\omega r)P_{nm}(\cos\theta)\exp(im\theta_{\mathrm{azm}})$ for $n=0,1,2,\dots$, and among them only $\tilde\Xi_{00}$ is spherically symmetric. Their behaviour at the origin is $j_n(z)\sim z^n/(2n+1)!!$ as $z\to0$, verified against the ascending series for $n=0,1,2,3$ — and this asymptotic is the whole basis of the later particle classification. Taking the potential as a scalar gives a pulsar; taking it as a vector gives a spinor; both are obtained by applying $\omega-\vec\nabla_\Phi$, and the two classes are separated only by whether the scalar part survives at $r=0$.

| object | central charge density | energy density | Poynting biquaternion |
| --- | --- | --- | --- |
| spherical pulsar (scalar $\tilde\Xi_{00}$) | $\omega$ | $\frac12\omega^2(j_0^2+j_1^2)$, no nodal spheres | vanishes |
| spherical spinor, and every pulsar with $n\ge1$ | $0$ | same as the pulsar's | vanishes |

The vanishing Poynting biquaternion is a general property of standing monochromatic solutions with real amplitude components, not a special feature of these two; the pulsar's charge density has nodal spheres at $r_{\imath}=\pi2\pi\nu_\Phi/\omega$, its energy density has none. Convolution with any structural biquaternion $K$ preserves solutions, because differentiation passes through a convolution, and taking $K$ to be a lattice of shifted deltas gives crystals.

### 3. Heavy and light, and the borrowed names

The classification is: a harmonic solution whose mass-charge density is non-zero at its centre is heavy; one whose density vanishes there is light — so everything asserted about a particle follows from one number at one point, hence from $n$ and from whether the potential is scalar. The words "boson" and "lepton" are borrowed, not derived: the programme has no spin, no statistics, no exclusion principle and no spin–statistics relation, so there is nothing for the words to attach to. The heavy/light reading rests on the centre density, which is $\omega$, and the identification of frequency with mass is the programme's own, dimensionally unsupported without a coupling constant. The third class mentioned — spinors and asymmetric pulsars together — has no internal distinction in the algebra, since any potential with $n\ge1$ or any vector potential gives a vanishing central density.

### 4. The hydrogen atom is one standing wave

The programme's hydrogen is the spherically symmetric pulsar at a frequency $\omega_0$ taken to be "the minimum frequency of the hydrogen spectrum", with the closed form $\tilde H_{\Psi,0}=\omega_0(j_0(\omega_0 r)+j_1(\omega_0 r)\vec u_x)\exp(-i\theta_{\mathrm{pwt}})$. Everything above applies unchanged: centre density $\omega_0$, density falling as $r^{-1}$, energy density as $r^{-2}$, no nodal spheres in the energy density. It is not the corpus's hydrogen, which solves the Coulomb two-body problem, and it is not a spectrum: $\omega_0$ is read off the atom it is supposed to explain, and because the Helmholtz equation carries no boundary condition, the model fixes no frequencies at all.

### 5. The periodic system as a musical scale, and why the prediction fails

The last step orders atoms by frequency, identifies frequency with mass, and places them on the just-intonation major scale, whose octave tones have the rational ratios $1,\frac98,\frac54,\frac43,\frac32,\frac53,\frac{15}{8},2$, so that the $k$-th tone of the $n$-th octave is $\omega_{n\imath}=2^n\varrho_{\imath}\omega$ with $\varrho_{\imath}$ in that set; hydrogen is the tone *do* of the first octave. The argument for a pure rather than equal-tempered scale is that the semitone $2^{1/12}$ is irrational, so equal temperament cannot express the rational coincidences a pure scale expresses — correct as far as it goes, but the reasoning is about commensurability, i.e. superposition, not about atoms, and nothing in the model couples an atom to another atom's tone. The one quantitative prediction, that atomic masses stand in the ratios $2^n\varrho_{\imath}$, fails: read in mass order, helium should be $\frac98$ of hydrogen, whereas the measured ratio is about $3.97$; read with a free octave for each element, it is vacuous, since all but lithium and nitrogen among the eight lightest atomic weights lie within about one per cent of some $2^n\varrho_{\imath}$. And there is no periodic system: the tone-to-element map is never fixed and the row lengths of the table are not reproduced.

### 6. Established versus not established

Established and recomputed: the monochromatic factorisation and the equivalence with Helmholtz potentials; the closed forms of the spherical pulsar and spinor with identical energy densities and vanishing Poynting biquaternion; the general vanishing of that biquaternion for real-amplitude standing solutions; the centre densities $\omega$ and $0$ from the Bessel asymptotics; the nodal spheres of the pulsar's charge density; the rationality and octave-doubling of the just scale; and the preservation of solutions under convolution with any structural biquaternion. Not established and not derivable: no boundary condition, hence no spectrum — the discreteness of the "periodic system" is imported from the musical scale; no coupling constant, hence no masses — frequency-to-mass fixes no units, exactly as the companion article's charge-to-mass identification fixed no value of $G$; no spin, statistics or exclusion, so the borrowed names name nothing beyond a value at the origin; no atoms, since the "hydrogen" has no proton, no electron, no Coulomb field, no Rydberg series and no comparison with the measured spectrum; and no periodic system, since the map is unfixed and the mass-ratio prediction fails or is vacuous.

## What the Article Does Not Claim

- It does not select a spectrum.
- It does not predict masses.
- It does not supply spin, statistics or an exclusion principle.
- It does not describe atoms.
- It does not fix the periodic system.

## Five-Sentence Summary

1. The free charge–current law factors in the monochromatic sector into $(\omega-\vec\nabla_\Phi)$ and $(\omega+\vec\nabla_\Phi)$, so every monochromatic solution is a Helmholtz potential and every Helmholtz solution generates one.
2. The spherical building blocks are Bessel–Legendre–azimuthal products whose behaviour at the origin, $j_n\sim z^n/(2n+1)!!$, decides whether the centre density survives.
3. The pulsar has central density $\omega$ and the spinor has zero, with identical energy densities and vanishing Poynting biquaternion, so the heavy/light classification rests on one number at one point.
4. The hydrogen atom is a single standing wave at a frequency read off the spectrum it is meant to explain, so no spectrum follows from the equation.
5. The just-intonation ordering predicts mass ratios $2^n\varrho_{\imath}$, which fail in mass order (helium would be $\frac98$, measured about $3.97$) and are vacuous when the octave is free.

## One-Sentence Version

The programme's monochromatic sector is exactly the Helmholtz equation, and while its spherical solutions are computed correctly, the step to particles, a hydrogen atom and a musical periodic table imports the frequencies, the masses and the discreteness that the equation does not supply.

## What This Simplification Omits

- The detailed pulsar and spinor closed forms and component algebra, the convolution-and-lattice crystal construction, the paper's equations (5.1)–(5.2) for the hydrogen charge densities, the equal-temperament comparison in full, and the notation table.

Kept: the claim; the symbol list; the free law with both parts, the monochromatic substitution and factorisation, the equivalence with Helmholtz potentials, the sphere superposition, and the no-eigenproblem point; the spherical building blocks with the asymptotic and the pulsar/spinor table; the heavy/light criterion with the borrowed-name and no-coupling objections; the hydrogen object with both negative comparisons; the just scale with its ratios, the commensurability limit and both failures of the mass prediction; and the full established/not-established division.
