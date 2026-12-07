# __Internal Summary of the Biquaternion Universe Relativistic Quantum Fluid Physics__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**RETIRED, 2026-11-27.** The category is dissolved. The nine articles of its fluid layer — Euler and continuity, vorticity, viscosity, the equation of state, the reverse Madelung map, the fluid–wave correspondence, Clebsch, the one-dimensional reverse map and the Gross–Pitaevskii case — are now `#### The fluid's equations and their solutions` in *Biquaternion Universe Non Relativistic Non Quantum Approximation*, with their general statements extracted into the four articles of *From the Field Equation to the Fluid*, in *Biquaternion Universe Action*. The eight on the algebra of the reading — the framework, the current algebra, the non-uniqueness, the sign $\varepsilon_{\mathrm{nrm}}$, the locking, the domain, the two scales and the massless corner — are now `#### The fluid reading of the element` in *The Biquaternion Universe and Its Objects*, in *Biquaternion Universe Relativity*. The spin-specific fluids were never in this category and remain in the spin bands of *Biquaternion Universe Relativistic Quantum Theory*. This file is kept as the record of the dissolved category and is no longer a summary of any menu section.

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Relativistic Quantum Fluid Physics*, forty-five articles. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It reads each relativistic quantum field as a fluid. The reading is a map from the field to a set of fluid variables: a density, a phase, a unit four-velocity, and, for spin, two more vector fields. Substituting the reading into the field equation produces the fluid equations. The non-classical term is one: the quantum potential.

**What the map is, and what it is not.**

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},\qquad
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b},
$$

$$
\boxed{\;\text{the complete polar decomposition exists}\iff N(\tilde\Xi)\neq0\iff\tilde\Xi\ \text{is }N\text{-regular}\;}
$$

**The non-trivial claim of the category, stated first.** The reading is a *map* and not an identity. It is many-to-one, it is defined only off the zero-divisor cone, it fails in the massless limit, and the choice of which fluid variable to call "the density" is not unique. Five articles of the last subsection are about exactly these failures, and an agent must know them before quoting any fluid result.

**The one-sentence version.** Reading a field as a fluid is a many-to-one map defined only off the zero-divisor cone, and its one non-classical term is the quantum potential.

**The five menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | the space as a fluid |
| The fluid layer | Euler, vorticity, viscosity, equation of state, the reverse Madelung map, Clebsch potentials, the one-dimensional map, Gross–Pitaevskii |
| Spin 0 | the scalar fluid, its Lagrangian, its stress tensor, the nodal set, the charged fluid |
| Spin 1/2 | the Takabayasi correspondence, the spin-half fluid, its stress tensor, the charged case |
| Spin 1 and above | the spin-one fluid and its three currents |
| The algebra of the reading | the current algebra, non-uniqueness, the sign $\varepsilon_{\mathrm{nrm}}$, locking, the domain, the two scales, the massless failure |

## 1. The Fluid Layer

**The Euler system.**

$$
\partial_{t'}\rho_{\mathrm{mass}}+\vec\nabla_\Phi\!\cdot\!(\rho_{\mathrm{mass}}\vec v)=0,
$$

$$
\partial_{t'}\vec v+(\vec v\!\cdot\!\nabla)\vec v=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}+\vec f_{\mathrm{ext}},
\qquad
\partial_{t'}s_{\mathrm{spc}}+\vec v\!\cdot\!\nabla s_{\mathrm{spc}}=0 .
$$

and the relativistic form is one product against the four-velocity:

$$
\bigl\langle\tilde V_\Phi,\tilde\nabla_\Phi f\bigr\rangle_{\natural}=\partial_{r'_t}f+\vec v\!\cdot\!\nabla f,
\qquad
\bigl\langle\tilde\nabla_\Phi,\tilde J_\Phi\bigr\rangle_{\natural}=\partial_{r'_t}\rho_{\mathrm{num}}+\vec\nabla_\Phi\!\cdot\!(\rho_{\mathrm{num}}\vec v).
$$

**The non-trivial claim.** The continuity equation is the scalar part of the derivative dotted with the current, and the Euler equation is the vector part of the same object. One product gives both.

**Vorticity and the irrotational condition.**

$$
\omega_{{\imath}{\jmath}}=\partial_{\imath} v_{\Phi,{\jmath}}-\partial_{\jmath} v_{\Phi,{\imath}},\qquad
v_{\Phi,{\imath}}=\frac{1}{m}\partial_{\imath} S_{\tilde\Xi}.
$$

The irrotational condition is $\omega_{{\imath}{\jmath}}=0$, and it holds exactly when the velocity is a gradient. The non-trivial statement is that the *phase* is the potential, so irrotationality is the single-valuedness of the phase.

**Clebsch potentials and the rank of the vorticity.** A general vorticity has rank four, and it needs two Clebsch pairs; in three dimensions it needs one pair. The corpus states the rank criterion and reads it as the statement that a rotational flow needs two scalar potentials, not one.

**Viscosity.** The dissipative term is written with the Rayleigh dissipation function; the stress tensor is symmetric, and the bulk and shear viscosities are the two coefficients of the symmetric traceless decomposition. The non-trivial claim is that the dissipation function is a *norm*, so the second law is the statement that the norm of the strain rate is non-negative.

**The equation of state.** A barotropic fluid has $p=p(\rho)$; the speed of sound is $c_s^{2}=dp/d\rho$. The corpus uses the barotropic condition to close the system and records that the algebraic reading gives no equation of state: it must be supplied.

**The reverse Madelung map.** The forward map takes a field to fluid variables. The reverse map takes fluid variables to a nonlinear wave equation:

$$
\text{fluid}\ \longrightarrow\ \text{nonlinear Schr\"odinger-type equation}.
$$

The non-trivial claim is that the reverse map is *not* the inverse: the fluid data determine the modulus and the phase gradient of the field, but not its phase, and the resulting equation is nonlinear in the density.

**The fluid–wave correspondence.** Each fluid constant corresponds to a field constant:

| Fluid | Field |
|---|---|
| mass density | $\varrho^{2}$ |
| velocity | $\nabla S/m$ |
| pressure | quantum potential |
| vorticity | $\omega_{{\imath}{\jmath}}$ |
| circulation quantum | $h/m$ |

**The one-dimensional reverse map.** In one dimension the reverse map is a Hopf equation with a dispersive correction; the characteristics cross in finite time, and the KdV term regularises the crossing into solitons. The non-trivial claim is that the KdV equation is the one-dimensional reverse Madelung map with the quantum potential kept to first order in $\frac{1}{4\pi^{2}}$.

**Gross–Pitaevskii.** A superfluid or a BEC obeys

$$
i \frac{1}{2\pi}\,\partial_{t'}\Xi_{\mathrm{wfn}}=-\frac{1}{8\pi^{2}m}\Delta_\Phi\Xi_{\mathrm{wfn}}+V\Xi_{\mathrm{wfn}}+g|\Xi_{\mathrm{wfn}}|^{2}\Xi_{\mathrm{wfn}},
$$

which is the reverse map with a local interaction. The healing length and the vortex core are the two scales that the map produces.

**The members without a block.** Two articles the layer uses without blocking: viscosity and the Rayleigh dissipation function, and the equation of state with the barotropic condition: `viscosity-and-the-rayleigh-dissipation-function`, `the-equation-of-state-and-the-barotropic-condition`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-euler-and-continuity-equations-in-biquaternionic-form.md`, `articles_physics/the-vorticity-form-and-the-irrotational-condition.md`, `articles_physics/the-reverse-madelung-map-fluid-to-nonlinear-wave.md`, `articles_physics/the-fluid-wave-correspondence-which-constant-each-field-carries.md`, `articles_physics/the-clebsch-potentials-and-the-rank-of-the-vorticity.md`, `articles_physics/the-one-dimensional-reverse-map-characteristics-kdv-hopf.md`, `articles_physics/superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.md`.

## 2. Spin Zero

**The reading.** The scalar case is the simplest and it fixes the pattern:

$$
\boxed{\;\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\varepsilon_{\mathrm{wrd}}\,e_t\;}\qquad
\rho_{\mathrm{num}}=\varrho^{2},\quad S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}},\quad \varepsilon_{\mathrm{wrd}}=\pm1 .
$$

**The two fluid equations.**

$$
\Bigl(\frac{\partial S_{\tilde\Xi}}{\partial r'_t}\Bigr)^{2}-|\nabla S_{\tilde\Xi}|^{2}=m^{2}-\frac{1}{4\pi^{2}}\frac{\Box_\Phi\varrho}{\varrho},
$$

$$
E^{2}-|\vec p|^{2}=m^{2}+2mQ_{\mathrm{qnt}},\qquad
Q_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Box_\Phi\varrho}{\varrho}.
$$

**The non-trivial claim.** The quantum potential is the *only* term that distinguishes the fluid from a classical relativistic fluid. It is a function of the density alone, and it is $O(\frac{1}{4\pi^{2}})$. Every other fluid quantity is classical.

**The equation of motion.**

$$
\boxed{\;\frac{d\vec p}{dt}=-\frac{1}{\gamma}\vec\nabla_\Phi Q_{\mathrm{qnt}}\;}
\qquad
\frac{d}{dt}=\partial_t+\vec v\!\cdot\!\nabla,\qquad \vec p=m\gamma\vec v .
$$

**The non-trivial claim.** The force is the gradient of the quantum potential, divided by $\gamma$. The fluid is therefore *not* pressureless: the quantum potential acts as the pressure, and in the non-relativistic limit it reproduces the Bohm force.

**The quantum stress tensor.** The stress tensor of the scalar field decomposes into a kinetic part, a pressure part and a quantum part; the quantum part is the Schr\"odinger stress tensor of the density $\varrho$.

**The nodal set and quantized circulation.**

$$
\kappa=\oint\tilde V_\Phi\!\cdot\!d\vec l=\frac{1}{m}\oint\nabla S_{\tilde\Xi}\!\cdot\!d\vec l=\frac{1}{2\pi m}\oint\nabla\theta_{\mathrm{phs}}\!\cdot\!d\vec l=\frac{n}{m},
$$

$$
\kappa_1=\frac{h}{m}=\frac{1}{\nu_m},\qquad |\vec v|=\frac{h|n|}{2\pi m\,r},\qquad |\vec J_\Phi|=\rho_{\mathrm{num}}|\vec v|=\frac{A^{2}h|n|}{2\pi m}\,r\to0 .
$$

**The non-trivial claim.** The circulation is quantized because the phase is an angle, and the phase is single-valued only up to $2\pi n$. The current vanishes on the node, so the vortex core carries no current: the quantisation is a topological statement about the nodal set, and the nodal set is where the polar form fails.

**The charged scalar fluid.** Minimal coupling replaces the momentum by the mechanical momentum, and the vorticity becomes the field strength:

$$
\omega_{{\imath}{\jmath}}=\frac{ϙ}{m}F_{{\imath}{\jmath}},\qquad
\tilde V_\Phi=\frac{1}{m}\bigl(\tilde\nabla_\Phi S_{\tilde\Xi}+ϙ\tilde A_\Phi\bigr),
$$

$$
\oint\tilde P^{\mathrm{mech}}\!\cdot\!d\vec l=h\,n+ϙ\digamma_{\mathrm{flx},B},\qquad
\tilde P^{\mathrm{mech}}\tilde P^{\mathrm{mech}}=-m^{2}-2mQ_{\mathrm{qnt}} .
$$

**The non-trivial claim.** In a charged superfluid the vorticity *is* the magnetic field, and the circulation is the sum of the flux quantisation and the Aharonov–Bohm phase. This is the algebraic content of the London equation: the field is not an independent object when the fluid is charged and irrotational.

**The members without a block.** The spin-zero fluid in its ten forms: five for the field that is not Schrödinger and five for the Schrödinger fluid, each with its Lagrangian, its Fourier transform and its charged pair: `the-lagrangian-and-the-spin-zero-fluid`, `the-fourier-transform-and-the-spin-zero-fluid`, `the-charged-spin-zero-fluid`, `the-lagrangian-and-the-charged-spin-zero-fluid`, `the-fourier-transform-and-the-charged-spin-zero-fluid`, `the-lagrangian-and-the-schrodinger-fluid`, `the-fourier-transform-and-the-schrodinger-fluid`, `the-charged-schrodinger-fluid`, `the-lagrangian-and-the-charged-schrodinger-fluid`, `the-fourier-transform-and-the-charged-schrodinger-fluid`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-spin-zero-fluid.md`, `articles_internal/archives/Relativistic Quantum Theory/the-quantum-stress-tensor-of-the-biquaternion-scalar-field.md`, `articles_internal/archives/Relativistic Quantum Theory/the-nodal-set-and-quantized-circulation.md`, `articles_internal/archives/Relativistic Quantum Theory/the-charged-spin-zero-fluid.md`, `articles_internal/archives/Relativistic Quantum Theory/the-schrodinger-fluid.md`.

## 3. Spin One Half

**The Takabayasi variables.** Five objects replace the four of the scalar case, and three constraints tie them:

$$
\{\rho,\ \theta,\ v_{\imath},\ w_{\imath},\ k_{\imath}\},\qquad
\rho>0,\quad \sum_{\imath}\varepsilon_{\imath} v_{\imath} v_{\imath}=-1,\quad \sum_{\imath}\varepsilon_{\imath} w_{\imath} w_{\imath}=1,\quad \sum_{\imath}\varepsilon_{\imath} v_{\imath} w_{\imath}=0 .
$$

**The derivative of the field, in the variables.**

$$
\frac{\partial\tilde\Xi}{\partial R_{\imath}}=\tilde\Xi\Bigl[\frac{1}{2}\frac{\partial\ln\rho_{\mathrm{num}}}{\partial R_{\imath}}+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}+\cdots\Bigr].
$$

**The non-trivial claim.** The spin is carried by the *right* factor $\tilde u_{\mathrm r}$, and it enters the derivative as a separate term. This is why the spin-half fluid has more variables than the scalar fluid and why the spin cannot be absorbed into the velocity.

**The density and the mass.**

$$
\rho^{2}=\Omega^{2}+\Omega_{\mathrm{ps}}^{2}=\sum_{\imath}\varepsilon_{\imath} j_{\imath} j_{\imath},\qquad m\Omega=m\rho\cos\theta .
$$

**The energy–momentum and the pressure.**

$$
\sum_{\imath}\varepsilon_{\imath} T_{{\imath}{\imath}}=m\Omega=m\rho\cos\theta,\qquad
p=\tfrac13\bigl(\varepsilon_{\mathrm{den}}-m\rho\cos\theta\bigr),
$$

$$
T_{{\imath}{\jmath}}=m\Omega\,u_{\imath} u_{\jmath},\qquad u_{\imath}=\frac{P_{\imath}}{m}.
$$

**The non-trivial claim.** The perfect-fluid form is recovered, with the pressure given by the conformal anomaly. The spin contributes to the trace and not to the flow, so the fluid is a perfect fluid with an equation of state fixed by the spin angle.

**The current, with its spin term.**

$$
J_{\Phi,{\imath}}=\frac{\rho}{m}P_{\Phi,{\imath}}+\frac{1}{2\pi\nu_m}\partial_{\jmath}\bigl(\bar{\tilde\Xi}\Sigma_{{\imath}{\jmath}}\tilde\Xi\bigr),
$$

which is the Gordon decomposition of the spin-$\tfrac12$ category, rewritten as a fluid current: a convection part plus a magnetisation part.

**The charged spin-half fluid, and the sharp claim.** The charge couples to the Lorentz force; the spin does not.

$$
\frac{d\vec\pi}{dt}=ϙ(\vec E+\vec v\times\vec B),\qquad \text{the spin obeys the BMT-type transport instead.}
$$

**The non-trivial claim.** A charged spin-$\tfrac12$ fluid feels the field through its charge current and through the spin transport equation *separately*, and the two are not the same force. The corpus states this as the difference between the spin-$\tfrac12$ fluid and the spin-0 fluid, where the vorticity is the field strength.

**The members without a block.** The spin-half fluid in its four forms — the Lagrangian, the Fourier transform with one mode per bracket of four, the charged Lagrangian and the charged Fourier transform: `the-lagrangian-and-the-spin-half-fluid`, `the-fourier-transform-and-the-spin-half-fluid-one-mode-occupies-one-bracket-of-four`, `the-lagrangian-and-the-charged-spin-half-fluid`, `the-fourier-transform-and-the-charged-spin-half-fluid`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-spin-half-fluid-and-the-takabayasi-correspondence.md`, `articles_internal/archives/Relativistic Quantum Theory/the-spin-half-fluid-of-the-biquaternion-dirac-field.md`, `articles_internal/archives/Relativistic Quantum Theory/the-spin-half-energy-momentum-tensor.md`, `articles_internal/archives/Relativistic Quantum Theory/the-charged-spin-half-fluid-charge-couples-to-the-lorentz-force-spin-does-not.md`.

## 4. Spin One and Above

**The spin-one fluid.** The field is a bivector-valued element; the fluid has a density, a velocity, a frame (the right factor) and a spin density. The frame carries no momentum — this is the Fourier transform result — and the charged case has three currents and one compressibility.

**The non-trivial claim.** The constraint that reduces four components to three is the *amplitude* condition, not a representative choice: the Proca subsidiary condition appears in the fluid as a relation between the density and the longitudinal component.

**The members without a block.** The spin-one fluid in its five forms — the Lagrangian, the Fourier transform, the charged field, the charged Lagrangian and the charged Fourier transform: `the-lagrangian-and-the-spin-one-fluid`, `the-fourier-transform-and-the-spin-one-fluid`, `the-charged-spin-one-fluid`, `the-lagrangian-and-the-charged-spin-one-fluid`, `the-fourier-transform-and-the-charged-spin-one-fluid`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-spin-one-fluid.md`, `articles_internal/archives/Charged-Proca/the-charged-spin-one-fluid.md`.

## 5. The Algebra of the Reading

**The current algebra.** The word has four factors and the algebra has three independent bilinears, and the whole observable content of the fluid is that mismatch. The three are the current, the spin and the norm:

$$
J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi,\qquad s=\rho_{\mathrm{num}}\frac{1}{4\pi}\,i\vec u_s,\qquad N=\varrho^{2}e^{2i\theta}.
$$

**The non-trivial claim.** The phase and the spin never meet in one bilinear. A current cannot carry spin information and a spin cannot carry phase information, not by arrangement but because the two factors are of types no single quadratic product reaches at once. The fourth bilinear re-reads the scale and the boost, so it duplicates the first.

**The non-uniqueness of the reading.**

$$
(-\varrho)e^{i(\theta_{\mathrm{pha}}+\pi)}=\varrho\,e^{i\theta_{\mathrm{pha}}}.
$$

**The non-trivial claim.** The map is two-to-one at least, and the sign ambiguity is not removable. The corpus counts the further ambiguities: the sign of $\varepsilon_{\mathrm{nrm}}$, and the sign of the rotation angle, give a finite group of readings of the same field. Any fluid statement must therefore be checked for invariance under this group.

**The sign $\varepsilon_{\mathrm{nrm}}$ and the rigidity constraint on $\Sigma_{10}$.**

$$
\varepsilon_{\mathrm{nrm}}:=\frac{\Xi_t}{\varrho\,e^{i\theta_{\mathrm{pha}}}},\qquad
\varepsilon_{\mathrm{nrm}}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}\cos\frac{\theta_{\mathrm{axr}}}{2}-i\kappa\sinh\frac{\theta_{\mathrm{rpd}}}{2}\sin\frac{\theta_{\mathrm{axr}}}{2},
$$

$$
\Sigma_{10}=\{\tilde\Xi:N\neq0,\ \varepsilon_{\mathrm{nrm}}=\pm1\},\qquad
\cosh\frac{\theta_{\mathrm{rpd}}}{2}\cos\frac{\theta_{\mathrm{axr}}}{2}=\varepsilon_{\mathrm{nrm}} .
$$

**The non-trivial claim.** $\varepsilon_{\mathrm{nrm}}$ is a derived number and not a label, and $\Sigma_{10}$ is the locus where it takes the values $\pm1$. Care is needed: the level set $|\varepsilon_{\mathrm{nrm}}|=1$ is strictly larger than the sector — one real equation selects seven dimensions, while the sector has six. The difference is a phase, and the sector is the two points of the unit circle where that phase is a multiple of $\pi$. The rigidity is the statement that on the sector only the two signs are reachable.

**Spin–velocity locking.**

$$
\frac{\vec u_s\!\cdot\!\vec v}{|\vec v|}=\sin\theta_{\mathrm{axr}},\qquad |\vec u_{s,\perp}|=|\cos\theta_{\mathrm{axr}}|,\qquad
\frac{\partial\theta_{\mathrm{rpd}}}{\partial R_{\imath}}=\pm\sec\frac{\theta_{\mathrm{axr}}}{2}\frac{\partial\theta_{\mathrm{axr}}}{\partial R_{\imath}}.
$$

**The non-trivial claim.** The spin direction is locked to the velocity through one angle, so a gradient of the rapidity forces a gradient of the spin angle. The fluid cannot have a velocity shear without a spin shear, and the sign is the two-valuedness of the reading.

**The domain of the polar decomposition.** The reading is defined on the invertible elements. The corpus states the domain and its boundary (the zero-divisor cone), and it notes that the boundary is not a set of measure zero for a field with nodes.

**The two scales.** Every field has a proper density and a Euclidean size; the two differ by the factor $\cosh\theta_{\mathrm{rpd}}$ and they are not interchangeable. The non-trivial claim is that the fluid density of the literature is sometimes one and sometimes the other, and that the corpus fixes which is which in each article.

**The massless fluid.** In the massless limit the label cone $N(\tilde\Upsilon_\Phi)=0$ and the pole set $N(\tilde\Upsilon_\Phi)=-\nu_m^{2}$ coincide, and both charts fail:

$$
\underbrace{N(\tilde\Upsilon_\Phi)=0}_{\text{label cone}}\qquad\text{and}\qquad \underbrace{N(\tilde\Upsilon_\Phi)=-\nu_m^{2}}_{\text{pole set}},
$$

$$
Q_{\mathrm{qnt}}\propto\frac{1}{m}\to\infty,\qquad
\frac{d\vec p}{dt}=\frac{1}{8\pi^{2}E}\vec\nabla_\Phi\Bigl(\frac{\Box_\Phi\varrho}{\varrho}\Bigr).
$$

**The non-trivial claim.** The massless fluid has no quantum potential in the usual sense, because the Bohm force diverges as $1/m$ while the momentum vanishes. The correct massless reading is a null fluid with a degenerate rank-four density matrix, and the corpus constructs it. An agent that takes the $m\to0$ limit of the massive formulas gets nonsense.

**Source.** `articles_physics/the-current-algebra.md`, `articles_physics/the-non-uniqueness-of-the-spin-half-fluid.md`, `articles_physics/the-sign-epsilon-and-the-rigidity-constraint-on-sigma-10.md`, `articles_physics/spin-velocity-locking-on-the-degenerate-sector.md`, `articles_physics/the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone.md`, `articles_physics/the-two-scales-of-the-field-the-proper-density-and-the-euclidean-size.md`, `articles_physics/the-massless-fluid-where-the-label-and-value-charts-both-fail.md`.

## Summary

**The category in five formulas.**

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r},\qquad
Q_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Box_\Phi\varrho}{\varrho},
$$

$$
\frac{d\vec p}{dt}=-\frac{1}{\gamma}\vec\nabla_\Phi Q_{\mathrm{qnt}},\qquad
\kappa=\frac{h n}{m},\qquad
\omega_{{\imath}{\jmath}}=\frac{ϙ}{m}F_{{\imath}{\jmath}}\ \text{(charged, irrotational)}.
$$

**Four results to keep.** The quantum potential is the only non-classical term, and it is a function of the density alone. Circulation is quantised because the phase is an angle, and the node carries no current. In a charged irrotational fluid the vorticity *is* the magnetic field. The reading is many-to-one and fails on the zero-divisor cone and in the massless limit.

**Three refusals.** The category does not claim that the fluid is the ontology; it calls the reading a map. It does not supply an equation of state: the algebra gives none. It does not extend the reading to the massless case by a limit; it constructs that case separately.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\varrho$, $\theta_{\mathrm{pha}}$ | amplitude, phase |
| $\rho_{\mathrm{num}}$, $\rho_{\mathrm{mass}}$ | number density, mass density |
| $v_{\imath}$, $w_{\imath}$, $k_{\imath}$ | Takabayasi velocity, spin vector, spin bivector |
| $Q_{\mathrm{qnt}}$ | quantum potential |
| $\omega_{{\imath}{\jmath}}$ | vorticity |
| $\kappa$ | circulation |
| $\varepsilon_{\mathrm{nrm}}$ | sign of the scalar part, $\pm1$ on $\Sigma_{10}$ |

## Further Reading

Core: `the-relativistic-quantum-space-as-a-fluid`, `the-spin-zero-fluid`, `the-spin-half-fluid-and-the-takabayasi-correspondence`, `the-charged-spin-zero-fluid-vorticity-is-the-field-strength`. Traps: `the-non-uniqueness-of-the-spin-half-fluid`, `the-massless-fluid-where-the-label-and-value-charts-both-fail`, `the-domain-of-the-polar-decomposition-invertible-elements-and-the-zero-divisor-cone`.
