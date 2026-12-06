# Imaginary-Exponential Wave Forms in the Physics Corpus: The Exponents That Are Not Real Numbers

## Summary

This file holds the wave forms whose exponent is not a real number. Fourteen articles of `articles_physics` write an imaginary exponential whose exponent is an operator, a differential operator, a projector or an element of the algebra. No real angle replaces those, so the row stays here. Every other row of the inventory is already in the patched form: seventy-six rows, moved whole, with the line quoted verbatim.

The inventory was reviewed article by article in this pass. Six exponents were renamed to a single real angle and moved out with the rest. Nine statements that were false or inconsistent as written were corrected in the articles, six of them dimensional or structural. The list is in Part 1.

## How a row is read

A row has five cells: a number, the article, the exponential as written, one phrase naming what the exponent carries, and what a single subscript would need. The fourth cell names the quantity the exponent holds. The fifth says why no subscript finishes the job.

The rule of the file is one sentence: a row stays only while its exponent is not a real number.

| What the exponent is | Counts as a number | Example |
| --- | --- | --- |
| a named angle | yes | $\exp(i\theta_{\mathrm{pha}})$ |
| a sum or difference of named angles | yes | $\exp(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}})$ |
| a named angle beside a named real rate | yes, one factor each | $\exp(i\theta_{\mathrm{spa}})\exp(-\kappa_{\mathrm{dmp}})$ |
| a fixed turn, or a fixed multiple of an angle | yes | $\exp(i\pi/4)$, $\exp(i(2-k)\theta_{\mathrm{cen}})$ |
| an angle times an operator | no | $\exp(-i\theta_{\mathrm{rat}}\vec u\cdot\boldsymbol\sigma/2)$ |
| an element of the algebra | no | $\exp(i\theta_{\mathrm{bqc}}\vec u_{\tilde\Xi})$ |

The first four rows moved to the sister file. The last two stay. An operator in the exponent is a unitary, not a phase. An element in the exponent is a rotor or a boost, not a number.

## Contents

| Section | Articles |
| --- | --- |
| [The Polar Word of a State or Field](#the-polar-word-of-a-state-or-field) | 1 |
| [Coherent, Squeezed and Grassmann States](#coherent-squeezed-and-grassmann-states) | 4 |
| [Rotors, Spin and Half-Angles](#rotors-spin-and-half-angles) | 4 |
| [Representative-Dressed Fields and Holonomies](#representative-dressed-fields-and-holonomies) | 1 |
| [Thermal, Modular and Matsubara Exponentials](#thermal-modular-and-matsubara-exponentials) | 2 |
| [Evolution Operators](#evolution-operators) | 2 |
| [The Articles That Put $\Xi$ in the Exponent](#the-articles-that-put-xi-in-the-exponent) | 1 |
| **Total** | **15** |

Seven of the thirteen categories hold no row. Their articles wrote an exponent that is a number, and they are in the sister file.

## Part 1 — What the Review Found

Each remaining row was read against its article. Six exponents were still a fraction of a field or of an angle, and each was named and moved. The table gives the new symbol and the article.

| Article | Was | Now |
| --- | --- | --- |
| The Polar Decomposition of a Jones Matrix | $\exp(\pm i\theta_{\mathrm{rat}}/2)$ | $\exp(\pm i\theta_{\mathrm{rte}})$, $\theta_{\mathrm{rte}}:=\theta_{\mathrm{rat}}/2$ |
| The Effective Potential and the Coleman–Weinberg Mechanism | $\exp(i\theta_{\mathrm{fld}}/(\sqrt2 v_0))$ | $\exp(i\theta_{\mathrm{gld}})$, $\theta_{\mathrm{gld}}:=\theta_{\mathrm{fld}}/(\sqrt2 v_0)$ |
| The Higgs Mechanism as an Erasure of Information | $\exp(-i\theta_{\mathrm{fld}}/v)$ | $\exp(-i\theta_{\mathrm{gld}})$ |
| The Higgs Mechanism in Biquaternionic Form | $\exp(i\theta_{\mathrm{fld}}/v)$ | $\exp(i\theta_{\mathrm{gld}})$ |
| The Nonlinear Sigma Model | $\exp(i\vartheta_{\mathrm{fld}}/f)$ | $\exp(i\theta_{\mathrm{gld}})$, $\theta_{\mathrm{gld}}:=\vartheta_{\mathrm{fld}}/f$ |
| Exercise: Spin Precession in a Magnetic Field | $\exp(\pm i\theta_{\mathrm{pwt}}/2)$ | $\exp(\pm i\theta_{\mathrm{spp}})$, $\theta_{\mathrm{spp}}:=\theta_{\mathrm{pwt}}/2$ |

Nine statements were corrected. Each was false or dimensionally inconsistent as written, and each is now true and dimensionless.

| Article | The error | The correction |
| --- | --- | --- |
| The Generating Functional | the source term entered as $\langle J,\Xi\rangle$, with no $i$ and no $\frac{h}{2\pi}$, so it was a real growth factor | $i\theta_{\mathrm{src}}$ with $\theta_{\mathrm{src}}:=\langle J,\frac{2\pi \Xi\rangle}{h}$ |
| The Generating Functional, Schwinger–Dyson | the same term in the boxed formula and in the table | the same correction |
| The Klein–Gordon Path Integral | $\theta_{\mathrm{src}}=\int J^*\xi_{\mathrm{cl}}$, dimensionful | $\theta_{\mathrm{src}}=\int J^*\frac{2\pi \xi_{\mathrm{cl}}}{h}$ |
| The Klein–Gordon Path Integral | $\exp(i\theta_{\mathrm{act}})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$, false unless the weight vanishes | $\exp(\frac{2\pi iS}{h})=\exp(i\theta_{\mathrm{act}})\exp(-\kappa_{\mathrm{act}})$ |
| The Schwinger–Keldysh Formalism | the source angle was a bare integral, dimensionful | the integral over $\frac{h}{2\pi}$ |
| Exercise: Spin Precession | a scalar $\exp(-i\theta_{\mathrm{evo}})$ equated to a matrix, and two matrix displays with one backslash for the row break | $\exp(-i\theta_{\mathrm{evo}}\sigma_3/2)$, three displays repaired, $\theta_{\mathrm{evo}}:=-\theta_{\mathrm{pwt}}$ |
| The Higgs Mechanism in Biquaternionic Form | the electroweak angle written $\sin^2\vartheta_{\mathrm{fld}}$, the letter of the Goldstone field | $\sin^2\theta_{\mathrm{wbn}}$ |
| The Higgs Mechanism as an Erasure of Information | the same field written $\theta$ in the displays and $\vartheta$ in the prose | $\vartheta_{\mathrm{fld}}$ throughout |
| Pancharatnam's Phase | the row quoted $\exp(i\vec u\theta_{\mathrm{stk}}/2)$ from the Further Reading, not the article | the article writes $\exp(\theta_{\mathrm{stk}}\vec u/2)$, a quaternion exponential with no $i$, so the row is out of scope |

The last is worth a sentence. The quaternion imaginary $\vec u$ squares to $-1$, so $\exp(\theta\vec u/2)$ is already a rotation and needs no $i$. The quote in the reference is a Hestenes paravector, where the $i$ is the spacetime pseudoscalar. The inventory had taken the reference's spelling for the article's.

## Part 2 — The Categories

### The Polar Word of a State or Field

In this section the wave form is the four-factor word. A scale multiplies a central exponential, a boost and a rotor. Here the central factor is an angle times a unit pure quaternion, so the exponential rotates a biquaternion and does not phase a number.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Fundamental and Derived Elements in the Biquaternion Framework](archives/Relativistic%20Quantum%20Theory/fundamental-and-derived-elements-in-the-biquaternion-framework.md) | $\exp(i\theta_{\mathrm{bqc}}\vec u_{\tilde\Xi})$ | an element in the exponent: the exponential of a field | none: the exponent is an element |

1 article in this table.

### Coherent, Squeezed and Grassmann States

A displacement, a squeeze or a Weyl element is an exponential of a generator. The angle is real and dimensionless; the generator is an operator or a projector, and the exponential is a unitary or a partial isometry. Such a factor never reduces to a phase, and the article needs the operator to state what the exponential does.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Bogoliubov Transformations in Biquaternionic Form](../articles_physics/bogoliubov-transformations-in-biquaternionic-form.md) | $\exp(i\vartheta_{\mathrm{par}})$, $\exp(-i\vartheta_{\mathrm{par}}\tilde\Pi_{\mathrm{id},-})$ | the pairing angle and its action on the negative projector | none: a projector in the exponent |
| 2 | [Spin Squeezing and the Tavis–Cummings Model in Biquaternionic Form](../articles_physics/spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form.md) | $\exp(-i\theta_{\mathrm{sqz}}\tilde{S}_{\Psi,\mathrm{tot},3}^{2}/\frac{h^{2}}{4\pi^{2}})$, $\exp(i\theta_{\mathrm{azm}})$ | the squeezing operator, quadratic in the spin | none: an operator in the exponent |
| 3 | [Squeezing Beyond the Biquaternion Algebra](../articles_physics/squeezing-beyond-the-biquaternion-algebra.md) | $\exp(\,i\theta_{\mathrm{rat}}\sigma_1/2)$, $\exp(\,i\theta_{\mathrm{sqz}})$ | the squeezing generator outside the algebra | none: an operator in the exponent |
| 4 | [The Biquaternion Framework and the Canonical Commutation Relation: An Independent Axiom](../articles_physics/the-biquaternion-framework-and-the-canonical-commutation-relation-independence-not-a-defect.md) | $\exp(i\theta_{\mathrm{wyl},Q} Q)$, $\exp(-i\theta_{\mathrm{wyl}})$ | the Weyl displacement and its commutation phase | none: a displacement operator |

4 articles in this table.

### Rotors, Spin and Half-Angles

The exponent here is an angle times a spin generator or a unit element. A half-angle appears only as a coefficient of the generator, and the generator is what carries the spin.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Angular Momentum and Spin in Biquaternionic Form](archives/Relativistic%20Quantum%20Theory/angular-momentum-and-spin-in-biquaternionic-form.md) | $\exp(-\frac{2\pi i\,\theta_{\mathrm{rat}}\,\vec u_k\,\tilde{S}_{\Psi,\mathrm{tot},k}}{h})$ | the rotation generated by the total spin | none: an operator in the exponent |
| 2 | [Kramers Degeneracy and Antiunitary Symmetry in Biquaternionic Form](archives/Relativistic%20Quantum%20Theory/kramers-degeneracy-and-antiunitary-symmetry-in-biquaternionic-form.md) | $\exp(i\theta_{\mathrm{rat}}\,\vec u\cdot\boldsymbol\sigma/2)$ | the half-angle of the spin rotation | none: an operator in the exponent |
| 3 | [Special Element Conventions](../articles_physics/special-element-conventions.md) | $\exp(-\frac{2\pi i\,\theta_{\mathrm{cen}}\,\vec u\,\vec S}{h})$, $\exp(i\theta_{\mathrm{cen}})$ | the spin rotation and the plain phase, as conventions | none: an operator in the exponent |
| 4 | [The Zero-Divisor Cone and the Massless Spectrum](../articles_physics/the-zero-divisor-cone-and-the-massless-spectrum.md) | $\exp\left(i\theta_{\mathrm{zdn}}\vec u_{\mathrm b}\right)$ | a boost whose angle is an element: the complex rapidity | none: the exponent is an element |

4 articles in this table.

### Representative-Dressed Fields and Holonomies

One row. The representative factor is a phase, the star product is a differential operator, and the two exponentials are not the same kind of object.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Maxwell's Theory on Non-Commutative Spaces and Quaternions](../articles_physics/maxwells-theory-on-non-commutative-spaces-and-quaternions.md) | $\exp(-i\theta_{\mathrm{dua}})$, $\exp(\tfrac{i}{2}\kappa_{{\imath}{\jmath}}\partial/\partial x_{\imath}\,\partial/\partial x_{2{\jmath}})$ | the star-product phase, a differential operator in the exponent | none: a differential operator |

1 article in this table.

### Thermal, Modular and Matsubara Exponentials

The modular flow is generated by an operator, and the flow parameter multiplies it. The generator is a logarithm, so the exponential is a one-parameter family of unitaries.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [The Modular Hamiltonian in Biquaternionic Form](../articles_physics/the-modular-hamiltonian-in-biquaternionic-form.md) | $\exp(+i\theta_{\mathrm{mod}}\tilde H_{\Psi,\mathrm{modular}})$ | the modular flow as a one-parameter exponential | none: an operator in the exponent |
| 2 | [The Unruh Effect in Biquaternionic Form](../articles_physics/the-unruh-effect-in-biquaternionic-form.md) | $\exp(-i\theta_{\mathrm{unr}}\tilde H_{\mathrm{modular,boost}})$, $i\theta_{\mathrm{pwt}}$ | the modular boost by two pi i, and the mode's phase | none: an operator in the exponent |

2 articles in this table.

### Evolution Operators

Two rows. One exponent is the rest-energy phase taken about a unit element, which is a rotor; the other multiplies a Hamiltonian.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Exercise: The Non-Relativistic Limit and the Pauli Equation](archives/Relativistic%20Quantum%20Theory/exercise-the-non-relativistic-limit-and-the-pauli-equation.md) | $\exp(-i\theta_{\mathrm{rst}})$, $\exp(-i\beta\theta_{\mathrm{rst}})$ | the rest-energy phase, and the same phase about a unit element | none: the exponent is an element |
| 2 | [Quantum Physics: Foundations and Structure](archives/Relativistic%20Quantum%20Theory/quantum-physics-foundations-and-structure.md) | $\exp(-i\theta_{\mathrm{prp}}H)$ | the propagator of a time-independent Hamiltonian | none: an operator in the exponent |

2 articles in this table.

### The Articles That Put $\Xi$ in the Exponent

The index repeats an article from a category above when the exponential carries the element $\Xi$ itself. The row is kept here for the index, not as a second site.

| # | Article | The exponential as written | What the exponent carries | What a single $\theta$ needs |
| --- | --- | --- | --- | --- |
| 1 | [Fundamental and Derived Elements in the Biquaternion Framework](archives/Relativistic%20Quantum%20Theory/fundamental-and-derived-elements-in-the-biquaternion-framework.md) | $\exp(i\theta_{\mathrm{bqc}}\vec u_{\tilde\Xi})$ | the polar form of an element, with the angle as a modulus | none: the exponent is an element |

1 article in this table.

## Part 3 — The Angles

The corpus is written so that every exponent of a wave form is a real number built from named angles. This part is the register of those angles: one row per symbol, so that no subscript names two quantities and no article invents a symbol another article already uses.

### The rule

An exponent is written $\exp(i\theta_{\mathrm{xxx}})$, where $\theta_{\mathrm{xxx}}$ is a real number defined once in the article, at its first occurrence, with the reason it is real. The subscript has three letters and names the quantity, not the article. Where the exponent holds an operator or an element, the angle multiplies the generator and the form is $\exp(i\theta_{\mathrm{xxx}}G)$; the angle stays real and the generator carries the algebra.

An exponent may be a sum of such angles, a difference, or a fixed multiple. What it may not be is an unexamined dimensionful expression, which is why this pass corrected three source terms and one evolution operator.

### The register, seventy-five symbols

| Symbol | Definition | Real because |
| --- | --- | --- |
| $\theta_{\mathrm{pha}}$ | the phase of the polar form, the argument of the central scalar | an argument, hence real by definition, modulo a full turn |
| $\theta_{\mathrm{cen}}$ | the central phase, $\lambda=\exp(i\theta_{\mathrm{cen}})$ | $\lambda$ has modulus one and the angle is its argument |
| $\theta_{\mathrm{pwp}}$ | $2\pi\left(\vec\nu_\Phi\cdot\vec r-\nu_t^{\prime}r'_t\right)$ or its negative, $\frac{2\pi p\cdot x}{h}$, $2\pi\left(\nu_t^{\prime}x_0-\vec\nu_\Phi\cdot\vec r\right)$, $2\pi\nu_t^{\prime}(r-r'_t)$, $\mathrm{Sc}(\tilde P_{\Phi}\tilde R_\Phi^{\natural})\frac{2\pi}{h}$ | $\omega$, $\vec\nu_\Phi$, $p$ and $x$ are real |
| $\theta_{\mathrm{act}}$ | $\frac{2\pi \mathrm{Re}\,S}{h}$, with $\kappa_{\mathrm{act}}=-\frac{2\pi \mathrm{Im}\,S}{h}$ beside it | the real part is taken before dividing |
| $\theta_{\mathrm{evo}}$ | the flow parameter, $\theta_{\mathrm{evo}}\,\frac{2\pi \tilde H_\Psi}{h}$ | the generator is Hermitian |
| $\theta_{\mathrm{cph}}$ | $Ϙ\,\frac{2\pi \Gamma}{h}$, the representative function | the charge and the representative function are real |
| $\theta_{\mathrm{pwt}}$ | $\omega r'_t/c$ | a monochromatic frequency is real |
| $\theta_{\mathrm{dua}}$ | the duality angle, $\vec N\mapsto\exp(-i\theta_{\mathrm{dua}})\vec N$ | $\vec E+i\,c\vec B$ is complex and the angle is its argument |
| $\theta_{\mathrm{axr}}$ | the axial phase, $G_N=\sigma\exp(i\theta_{\mathrm{cen}})+\bar\sigma\exp(i\theta_{\mathrm{axr}})$ | the two chiral halves are unit complex numbers |
| $\theta_{\mathrm{vac}}$ | the vacuum angle, coefficient of the topological charge | the charge is an integer |
| $\theta_{\mathrm{phs}}$ | $\frac{2\pi S_{\tilde\Xi}}{h}$, the phase of a spinor field | the action of the field over $\frac{h}{2\pi}$ |
| $\theta_{\mathrm{azm}}$ | the azimuth on the polarization sphere or about an axis | an azimuth is an angle of a sphere or a circle |
| $\theta_{\mathrm{rpd}}$ | the rapidity, $\tanh\theta_{\mathrm{rpd}}=v/c$ | a rapidity is real below $c$ |
| $\theta_{\mathrm{rat}}$ | the rotation angle of a rotor | a rotation has one real angle |
| $\theta_{\mathrm{spa}}$ | $2\pi\vec\nu_\Phi\cdot\vec r$, the spatial part of the plane-wave phase, and the scalar product $(\vec a,\vec r)$ when it stands in the exponent | a real wave vector dotted with a real position |
| $\theta_{\mathrm{mat}}$ | $\omega_n\tau$, the Matsubara angle | $\omega_n=2\pi n/\mathcal B$ is real |
| $\theta_{\mathrm{rst}}$ | the rest-energy phase, $2\pi\nu_m r'_t$ | the mass wave number and the length are real |
| $\theta_{\mathrm{fld}}$ | the angular mode of a complex scalar field | the mode is a real field by construction |
| $\vartheta_{\mathrm{par}}$ | the re-phasing angle of a pairing, $e^{\pm i\vartheta_{\mathrm{par}}}$ | a unit complex number multiplies the state, and its argument is an angle |
| $\theta_{\mathrm{any}}$ | the exchange angle of a braid | a one-dimensional representation is a unit complex number |
| $\theta_{\mathrm{cpk}}$ | the CP phase of a mixing matrix | an entry of a unitary matrix has a phase, and the phase is real |
| $\theta_{\mathrm{wyl}}$ | the displacement parameters $\theta_{\mathrm{wyl},Q}$, $\theta_{\mathrm{wyl},P}$, and the symplectic angle $\frac{h}{2\pi}\,\theta_{\mathrm{wyl},Q}\theta_{\mathrm{wyl},P}$ | $Q$ and $P$ are Hermitian, and $\frac{h}{2\pi}$ and the two parameters are real |
| $\theta_{\mathrm{sqz}}$ | the squeeze angle, $\zeta=r\exp(i\theta_{\mathrm{sqz}})$ | $\zeta$ is complex and the angle is its argument |
| $\theta_{\mathrm{ym}}$ | $S_{\mathrm{YM}}[\mathcal A]\frac{2\pi}{h}$ | the Yang--Mills action of real potentials is real |
| $\theta_{\mathrm{sct}}$ | the scattering angle, or the phase shift $\theta_{\mathrm{sct},l}$ | a deflection is an angle between two real vectors |
| $\theta_{\mathrm{foc}}$ | the Foucault colatitude, $\pi/2-\lambda$ | a colatitude is an angle |
| $\theta_{\mathrm{mjr}}$ | the Majorana phases $\theta_{\mathrm{mjr},21}$, $\theta_{\mathrm{mjr},31}$ | phases of a unitary mixing matrix |
| $\theta_{\mathrm{axc}}$ | the angle between the field point and the axis | an angle of a spherical coordinate system |
| $\theta_{\mathrm{stk}}$ | the Stokes angle | an angle of a rotation on the sphere |
| $\theta_{\mathrm{bos}}$ | $\beta\,\xi_{\mathrm{scl}}$, the bosonization phase of a chiral half | the sine--Gordon coupling and the boson field are real |
| $\theta_{\mathrm{fou}}$ | $2\pi\omega r'_t/c$ or $2\pi\langle r_x,\vec\nu_\Phi\rangle$, the Fourier angle in time or in space | a real frequency and a real interval, or a real pairing |
| $\theta_{\mathrm{msl}}$ | $\frac{\pi}{4}\operatorname{sgn}(d^2S/dx^2)$, the Maslov phase | a sign is $\pm1$ and $\pi/4$ is a real number |
| $\theta_{\mathrm{shp}}$ | $\pi\nu_m(y-x)^{2}/\varepsilon_{\mathrm{stp}}$, the short-time phase | a real wave number, a squared real displacement and a real step |
| $\theta_{\mathrm{prp}}$ | $(r'_t-r'_{t,0})\frac{2\pi}{h\,c}$, the coefficient of the Hamiltonian | the interval and $\frac{h}{2\pi} c$ are real, and the product with $H$ is dimensionless |
| $\theta_{\mathrm{gld}}$ | $\vartheta_{\mathrm{fld}}/v$ or $\vartheta_{\mathrm{fld}}/f$, the Goldstone angle | a real Goldstone field over a real scale, and the two share a dimension |
| $\theta_{\mathrm{axn}}$ | $a/f_a$, the Peccei--Quinn angle | a real axion field and a real decay constant |
| $\theta_{\mathrm{rot}}$ | $2\pi s$, the rotation phase of a braid | a real statistics parameter |
| $\theta_{\mathrm{bqc}}$ | the modulus of a quaternion angle, $\tilde Q_1=Q\exp(i\theta_{\mathrm{bqc}}\vec u_{\tilde\Xi})$ | a quaternion modulus is a real number |
| $\theta_{\mathrm{cpx}}$ | the real part of a complex angle, $\Theta=\theta_{\mathrm{cpx}}+i\kappa_{\mathrm{dmp}}$ | the real part of a complex number is real |
| $\kappa_{\mathrm{dmp}}$ | the real decay beside a phase, $\exp(i\theta_{\mathrm{xxx}})\exp(-\kappa_{\mathrm{dmp}})$ | it is the real part of the exponent, defined per article from real quantities |
| $\theta_{\mathrm{rpt}}$ | $\rho\tau$, the kernel angle of the fundamental solution | the kernel parameter and the time are real |
| $\theta_{\mathrm{omr}}$ | $\omega R$, the omega-radius angle of a distribution | a frequency and a length are real |
| $\theta_{\mathrm{lnd}}$ | $2\pi\nu(r_y+r_z)$, the Landau angle | the wave number and the two coordinates are real |
| $\theta_{\mathrm{shf}}$ | $\operatorname{Re}\alpha\,\lvert x\rvert$, the shift angle of $D+\alpha$ | the real part of the shift |
| $\theta_{\mathrm{inv}}$ | $Ξ=\epsilon r'_t-2\pi\vec\nu_\Phi\cdot\vec r$, the invariant phase | a frequency times a time minus a wave vector times a position |
| $\theta_{\mathrm{fre}}$ | $2\pi\left(\vec\nu_\Phi\cdot\vec r-h\nu_\Phi^{2}r'_t/(2m)\right)$, the free phase | the wave vector, the position, the mass and the length are real |
| $\theta_{\mathrm{gal}}$ | $m\vec v_b\cdot\vec r-\tfrac12m\lvert\vec v_b\rvert^2h_t$, the boost phase | mass, velocity, position and time |
| $\theta_{\mathrm{frt}}$ | $\operatorname{Re}\zeta\,t$, the Fourier time angle | the real part of the frequency |
| $\theta_{\mathrm{frx}}$ | $\zeta x$, the Fourier space angle | the transform variable on its real contour |
| $\theta_{\mathrm{cou}}$ | $\frac{2\pi 1}{h}\big(\frac{m\lvert\vec r_{\mathrm{src}}-\vec r\rvert^2}{2\varepsilon_{\mathrm{stp}}}-\varepsilon_{\mathrm{stp}} V\big)$, the short-time angle | mass, displacement, step and potential |
| $\theta_{\mathrm{lgr}}$ | $\int d^4r\,B(\langle\tilde\nabla_\Phi,\tilde A_\Phi\rangle_\natural-\omega)$, the multiplier angle | the multiplier and the constraint are real |
| $\theta_{\mathrm{src}}$ | $\langle\tilde J_{\Phi},\frac{2\pi \tilde{Ξ}\rangle}{h}$ or $\frac{2\pi 1}{h}\int J^*\xi_{\mathrm{cl}}$, the source angle | a real pairing or a real current over $\frac{h}{2\pi}$ |
| $\theta_{\mathrm{anm}}$ | $2\int d^4r\,\alpha a$, the anomaly angle | the axial angle and the index density |
| $\theta_{\mathrm{mod}}$ | $r'_t$, the modular flow parameter | the coordinate time is real and the modular generator is a logarithm, hence dimensionless |
| $\theta_{\mathrm{unr}}$ | $2\pi s$, the excitation parameter of a boost | a real statistics parameter |
| $\theta_{\mathrm{flx}}$ | $Ξ$, the enclosed flux | a flux through a real surface |
| $\theta_{\mathrm{wln}}$ | $\int(eA_{\jmath}+mK_{\jmath})dx_{\jmath}$, the line integral | real potentials along a real path |
| $\theta_{\mathrm{rgh}}$ | $2\pi\nu_\Phi\lvert x-y\rvert$, the range angle | the wave number and the distance are real |
| $\theta_{\mathrm{sft}}$ | $\frac{2\pi \vec s\cdot\vec\nabla_\Phi S_{\tilde\Xi}}{h}$, the Wigner shift | a real displacement times a real gradient |
| $\theta_{\mathrm{zdn}}$ | $\tilde\Xi/2$, half the cone parameter | the cone parameter is real and positive |
| $\theta_{\mathrm{ber}}$ | $\gamma_n(r'_t)$, the Berry phase | a geometric phase is real |
| $\theta_{\mathrm{dyn}}$ | $\frac{2\pi}{h}\int E_n\,dr'_t$, the dynamical phase | an energy integral over $\frac{h}{2\pi}$ |
| $\theta_{\mathrm{rel}}$ | $\theta_{\mathrm{pha},1}-\theta_{\mathrm{pha},2}$, the relative phase | a difference of two real phases |
| $\theta_{\mathrm{sep}}$ | $p\cdot(x-y)\frac{2\pi}{h}$, the separation angle of a two-point function | the momentum and the separation are real |
| $\theta_{\mathrm{twt}}$ | $\tau\varpi$, the time angle of the twistor family | the cone parameter and $\varpi$ are real where $\varpi$ is real |
| $\theta_{\mathrm{twv}}$ | $-(\vec r,\vec K)$, the spatial angle of the twistor family | a scalar product of two real vectors |
| $\kappa_{\mathrm{twv}}$ | $\sqrt{\lvert H\rvert^2-\lvert\vec\zeta-E\rvert^2}$, the standing rate | the radicand is positive in the standing case |
| $\kappa_{\mathrm{twg}}$ | $\lvert H\rvert$, the rate of the $H$-twistor | a modulus is real |
| $\theta_{\mathrm{axw}}$ | $2\pi\nu(r_z\cos\theta_{\mathrm{axc}}-r'_t)$, the X-wave phase | the wave number, the coordinates and the time are real |
| $\theta_{\mathrm{cld}}$ | $-\eta\ln\sin^2(\theta_{\mathrm{sct}}/2)$, the Coulomb distortion | $\eta$ is real and the sine is positive |
| $\theta_{\mathrm{trf}}$ | $-2\pi(\vec\nu_{\Phi,2}-\vec\nu_\Phi)\cdot\vec r$, the momentum-transfer phase | two real wave vectors and a real position |
| $\theta_{\mathrm{dgp}}$ | $\frac{2\pi 1}{h\,c}E\,T$, the dynamical phase in the length convention | the energy, the duration and $\frac{h}{2\pi} c$ are real |
| $\theta_{\mathrm{rte}}$ | $\theta_{\mathrm{rat}}/2$, the exponent angle of a rotor | half of a real angle; the divisor is the fixed number two |
| $\theta_{\mathrm{spp}}$ | $\theta_{\mathrm{pwt}}/2$, the spinor half-angle | half of a real angle; the divisor is the fixed number two |
| $\theta_{\mathrm{wbn}}$ | the electroweak mixing angle, written $\sin^2\theta_{\mathrm{wbn}}$ | an angle of a unitary mixing, and its sine squared is real |

Files and sites per symbol are not tabulated here. They move with every rewrite, and the figures in Part 4 carry the current totals.

### Letters that stay in the exponent

Two sites write a single letter in an imaginary exponent and keep it, because the letter is not an angle.

| # | Exponent | Why the letter stays |
| --- | --- | --- |
| 1 | $\exp(-i\rho)$, twice | $\rho=k r$ is the dimensionless radius, a length over a length |
| 2 | $e^{-i\xi}$ | $\xi$ is the complex element the article exponentiates, not an angle |

### The bare $\theta$ after the pass

The letter survives outside the exponents in five shapes, none of them an angle of a wave form.

| Shape | Example | Why it is not an exponent |
| --- | --- | --- |
| a subscript label | $S_\theta$, $m_\theta^2$, $A_\theta$, $b_\theta$ | the letter names a term, a component or a mass |
| the barred parameter | $\bar\theta$ | the physical combination $\theta_{\mathrm{vac}}+\arg\det M_q$ |
| a polar angle | $Y_{lm}(\theta,\theta_{\mathrm{azm}})$ | the angular coordinate of a sphere |
| an angle between two vectors | $\cos^2\theta=(1-V^2)/(1+V^2\cot^2\alpha)$ | a relation between real vectors |
| the name of a rotor | $\tilde R_\theta$ | the name of an element; its angle is $\theta_{\mathrm{rat}}$ |

### The reserved letters

`pwp` plane wave, `act` action, `pha` phase, `phs` spinor phase, `bqc` biquaternion angle, `cpx` complex angle, `dmp` damping, `rpt` kernel, `omr` omega radius, `rte` rotor exponent, `spp` spinor half-angle, `wbn` weak mixing.

A new symbol takes a three-letter abbreviation of the quantity and is added to the table before it is used in an article.

### What the register does not cover

The fourteen articles of this file keep a generator in the exponent: $\tilde H_\Psi$, $\tilde H_{\mathrm{modular}}$, $\tilde S_{\Psi}$, $H$, $\sigma_i$, $\tilde\Pi_{\mathrm{id},-}$, $Q$ and the Moyal operator. A generator is not an angle, and no subscript replaces it. The register lists the angle beside the generator.

## Part 4 — The Corpus in Numbers

### The entries

| What the entry writes | Files |
| --- | --- |
| at least one imaginary exponential | 282 |
| a real exponential and no imaginary one | 75 |
| no exponential in either spelling | 154 |
| **Total** | **511** |

A form counts as imaginary when $i$ stands as the imaginary unit inside the exponent. The 282 entries with an imaginary exponential are the population that this file and its sister divide between them.

### The register, counted

| Register | Rows | Source files |
| --- | --- | --- |
| the six categories that still hold a row | 14 | 13 |
| the $\Xi$ index | 1 | 1 |
| **this file** | **15** | **14** |
| the sister file, the rows moved out of this file | 76 | 73 |
| the sister file, the site audit of the two passes | 85 | 85 |
| the sister file, the line-level rows, 1,228 lines | 1,257 | 247 |

The sister file is generated by machine from the corpus, so it can be rebuilt at any time. A new article that writes only named angles lands there without passing through this file.

### Why the remaining rows stay

| What the exponent holds | Rows |
| --- | --- |
| an operator or a generator | 11 |
| an element of the algebra | 4 |
| **this file** | **15** |

No row here can be patched, because a real number cannot replace an operator or an element. A rotor $\exp(\theta\vec u)$ with $\vec u^2=-1$ is the closest case: it is a rotation and it carries no $i$ at all, so it is not an imaginary exponential in the first place.

### What remains open

| Item | What is undecided |
| --- | --- |
| the unit convention of the modular flow | Four articles set $\theta_{\mathrm{evo}}:=r'_t$ beside a generator that is a logarithm, so the generator is dimensionless and the parameter carries a length. The pair is consistent only under a choice of length unit that the articles do not state. |
| the celestial weight | The Celestial Sphere writes $\zeta\mapsto\exp(i\theta_{\mathrm{cen}})\zeta$ for the spinor and $\exp(ih\theta_{\mathrm{cen}})$ for the field. If $\zeta$ is a spinor, its little-group weight is a half-integer and the first display carries weight one. |
| the truncated article | *The Schrödinger Action Principle in Biquaternionic Form* begins mid-table. The opening rows are absent from the file. |
| the notebook page | The `.ideas` page beside the chiral-algebra article carries two exponentials. It is not an article, so every count here excludes it. |

## Symbols Used Throughout

- $\theta_{\mathrm{cen}}$ is the central angle of a biquaternion, the phase that multiplies the identity.
- $\theta_{\mathrm{rat}}$ is the rotation angle of a rotor; $\theta_{\mathrm{rte}}=\theta_{\mathrm{rat}}/2$ is the exponent angle of the rotor.
- $\theta_{\mathrm{pwt}}$ is a real frequency times an interval over $c$; $\theta_{\mathrm{spp}}=\theta_{\mathrm{pwt}}/2$ is the spinor half-angle.
- $\theta_{\mathrm{gld}}$ is a Goldstone field over the scale that breaks the symmetry: $\vartheta_{\mathrm{fld}}/v$ or $\vartheta_{\mathrm{fld}}/f$.
- $\theta_{\mathrm{src}}$ is a source pairing over $\frac{h}{2\pi}$.
- $\theta_{\mathrm{rst}}$ is the rest-energy phase, $2\pi\nu_mr'_t$; $\beta$ in its second form is the unit element $i\vec e_x$ of a right multiplication, not a speed.
