# __The Zeeman and Stark Effects in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-zeeman-and-stark-effects-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

If an atom is placed in a static magnetic field, its energy levels split; the splitting is the **Zeeman effect**. If it is placed in a static electric field, its levels shift and split; this is the **Stark effect**. The two effects are the elementary static responses of a quantum system to the two classical fields, and together they fix the form of the field couplings that the rest of non-relativistic spin-1/2 physics uses. Magnetic resonance, the Stern–Gerlach deflection and the spin precession all use the Zeeman coupling; the atomic polarizability and Rydberg spectroscopy use the Stark coupling.

This article treats both effects in the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ of the read-list articles. The effects themselves are standard and are reproduced exactly. What the article establishes is the algebraic structure of the two couplings and the reason their leading behaviours differ:

1. **Both couplings are Hermitian elements of $\mathbb{B}_{\Psi}$.** The Zeeman coupling is $\tilde{H}_{\Psi,\mathrm{ham},Z} = -\gamma B\,\tilde{S}_{\Psi,3} = -\frac{f_{\mathrm{frq},L}}{2}i\vec e_z$; the Stark coupling in a two-level truncation is $\tilde{H}_{\Psi,\mathrm{ham},S} = -dE\,i\vec e_x$. Both are of the form $h_t\,e_t + i\vec h_\Psi$ with a real vector part, and both are scalar-free when the permanent diagonal moment vanishes.
2. **The Zeeman splitting is linear and isotropic.** A spin-1/2 in a field $\vec B = B\vec u$ has energies $\pm\frac{f_{\mathrm{frq},L}}{2}$ for every direction $\vec u$; the splitting $f_{\mathrm{frq},L}$ depends on $|\vec B|$ only, and the field direction selects the eigenbasis, not the eigenvalues.
3. **The Stark effect is linear for degenerate levels and quadratic otherwise.** The linear Stark effect is the spectrum of $-dE\,i\vec e_x$ at an exact degeneracy, $\pm dE$; the quadratic Stark effect is the second-order shift of a non-degenerate pair, $\delta E = -\frac{d^{2}\,E^{2}}{f_{\mathrm{frq},0}}= -\tfrac12\alpha E^2$, with $\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}$.
4. **The difference is diagonal versus off-diagonal coupling.** The magnetic coupling is diagonal in the energy basis because a spin-1/2 carries a permanent magnetic dipole; the electric coupling is off-diagonal because a state of definite parity has no permanent electric dipole. The first gives a first-order (linear) shift; the second gives a second-order (quadratic) shift or, at a degeneracy, a first-order splitting between the two mixed states.

The notation is the series notation: $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$, the two value projectors $\tfrac12(e_t\pm i\vec u)$, $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$, $\tilde H_{\Psi,\mathrm{ham}} = h_t\,e_t + i\vec h_\Psi$ with eigenvalues $h_t\pm|\vec h_\Psi|$, and $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$.

The companion articles supply the pieces:
- Companion article *Angular Momentum and Spin in Biquaternionic Form*, for the spin observable and its coupling to a field.
- Companion article *Quantum Physics in Biquaternionic Form*, for the two-level algebra and the plain form.
- Companion article *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case*, for the atomic levels and the electric-dipole matrix element.
- Companion article *Exercise: Measuring Spin Along an Arbitrary Direction*, for the spin observable along an arbitrary axis.

## The Zeeman Effect

### The Magnetic Coupling

A magnetic dipole $\vec\mu$ in a field $\vec B$ has energy $V_{\mathrm{pot}} = -\vec\mu\cdot\vec B$. For a spin-1/2 with $\vec\mu = \gamma\vec S$, the coupling is the Hermitian element

$$
\tilde{H}_{\Psi,\mathrm{ham},Z} = -\gamma\,\vec B\cdot\tilde S_{\Psi} = -\gamma B\,\tilde{S}_{\Psi}(\vec u)
= -\frac{f_{\mathrm{frq},L}}{2}\,i\vec u,
\qquad
\tilde{S}_{\Psi}(\vec u) = \sum_{\imath\in\{x,y,z\}}  u_{\imath}\tilde{S}_{\Psi,k} =\frac{1}{4\pi}\,i\vec u,
$$

where $\vec u = \vec B/B$ and

$$
\omega_L = \gamma B
$$

is the Larmor frequency. In the series convention $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$ and the isomorphism $\mathsf{M}_2$ sends $i\vec e_{\imath}\mapsto\sigma_{\imath}$, so $\tilde{H}_{\Psi,\mathrm{ham},Z}\mapsto  -\frac{f_{\mathrm{frq},L}}{2}(\vec u\cdot\boldsymbol{\sigma})$. The coupling is a Hermitian element of $\mathbb{B}_{\Psi}$ with $h_t = 0$ and $\vec h_\Psi = -\frac{f_{\mathrm{frq},L}}{2}\vec u$.

### The Spin-1/2 Splitting

The observable $\tilde{H}_{\Psi,\mathrm{ham},Z}$ has the spectral decomposition

$$
\tilde{H}_{\Psi,\mathrm{ham},Z} = -\frac{f_{\mathrm{frq},L}}{2}\,\tilde\Pi_{\mathrm{id},++}(\vec u) +\frac{f_{\mathrm{frq},L}}{2}\,\tilde\Pi_{\mathrm{id},--}(\vec u),
$$

because $\sum_{\imath\in\{x,y,z\}}  u_{\imath}\tilde{S}_{\Psi,k}\tilde\Pi_{\mathrm{id},++}(\vec u) = +\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \sum_{\imath\in\{x,y,z\}}  u_{\imath}\tilde{S}_{\Psi,k}\tilde\Pi_{\mathrm{id},--}(\vec u) = -\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}(\vec u)$ and $\tilde{H}_{\Psi,\mathrm{ham},Z}\propto \sum_{\imath\in\{x,y,z\}} u_{\imath}\tilde{S}_{\Psi,k}$. The two eigenvalues are

$$
E_\pm = \pm\frac{f_{\mathrm{frq},L}}{2},
$$

so the **Zeeman splitting** is

$$
\boxed{\;\delta E_{\mathrm{Zeeman}} =\frac{1}{2\pi}|\omega_L| =\frac{1}{2\pi}|\gamma|B\;},
$$

linear in the field and independent of its direction. The direction $\vec u$ enters only through the two eigenstates $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$: rotating the field rotates the eigenbasis on the Bloch sphere but leaves the two energy levels fixed. This is a clean algebraic statement: a scalar-free Hermitian element of $\mathbb{B}_{\Psi}$ has eigenvalues $\pm|\vec h_\Psi|$, and $|\vec h_\Psi|$ depends on the magnitude of the vector part alone.

For an electron, $\gamma = -2\pi g_{e}\,\mu_{B}$ with $g_e\approx2.0023$; the two levels are separated by $\frac{1}{2\pi}|\omega_L| = g_e\mu_B B$. The magnitude of the splitting, and with it the numerical value of the gyromagnetic ratio, is external data: the algebra supplies the two-dimensional spectral structure and the isotropy, not the value of $\gamma$. The spin g-factor close to 2 is a relativistic (Dirac) result and belongs to the relativistic companion series; the orbital g-factor and the Landé factor for coupled $L$–$S$ systems belong to the companion article *Angular Momentum and Spin in Biquaternionic Form*.

### The g-Tensor and Anisotropy

For a spin in a crystal or on a molecule, the magnetic coupling need not be isotropic: the response of the moment to the field is a tensor rather than a number. The most general linear coupling of a spin-1/2 to a magnetic field is

$$
\tilde{H}_{\Psi,\mathrm{ham},Z} =2\pi \mu_{B}\,B_i\, g_{ij}\tilde{S}_{\Psi,j},
$$

where $g_{ij}$ is the **g-tensor**, a real $3\times3$ matrix whose isotropic value is the g-factor $g_e$ of the preceding paragraph. This is still a Hermitian element of $\mathbb{B}_{\Psi}$, of the form $i h_j\vec e_j$ with

$$
h_j = \frac{\mu_B}{2}\,g_{ij}B_i,
$$

so the spectrum is $\pm\tfrac12\mu_B|g\vec B|$ and the Zeeman splitting is $\mu_B|g\vec B|$: the splitting depends on the angle between the field and the principal axes of the g-tensor. In the algebra the anisotropy is the statement that the vector part $\vec h_\Psi$ of the observable is a linear image of the field, and the eigenvalues are still $\pm|\vec h_\Psi|$. The isotropic case $g_{ij} = g_e\delta_{ij}$ reduces to the preceding subsection, where $\tilde{H}_{\Psi,\mathrm{ham},Z} =2\pi \mu_{B}\,g_{e}\,B\,\tilde{S}_{\Psi,3}= -\gamma B\tilde{S}_{\Psi,3}$ for $\gamma = -2\pi g_{e}\,\mu_{B}$. The g-tensor is measured by electron paramagnetic resonance; the framework supplies the two-dimensional spectral structure and the vector-part formula, and takes the tensor itself as external data.

### Level Crossings and the Field Axis

Because the two Zeeman levels are non-degenerate for $B>0$ and their splitting is proportional to $B$, a spin-1/2 in a field has a single crossing at $B = 0$, where the two idempotents become degenerate and any axis is an eigenbasis. The Zeeman spectrum contains no accidental degeneracy and no level repulsion; the field cannot mix the two states because the coupling is diagonal in the basis it defines. This is in sharp contrast to the Stark case below, where the coupling is off-diagonal and produces an avoided crossing. The reason is algebraic: the Zeeman coupling is proportional to the same element $i\vec u$ whose idempotents it diagonalises, so it is a function of the observable being measured.

### The Selection Rule as a Commutator

A drive transverse to the static field is a Hermitian element built from $i\vec e_x$ and $i\vec e_y$. The commutator of a transverse coupling with the longitudinal Zeeman term is, using the identity $[\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2}] = -2(\vec h_{\Psi,1}\times\vec h_{\Psi,2})$ of the companion article *Quantum Physics in Biquaternionic Form*,

$$
\left[\tilde{H}_{\Psi,\mathrm{ham},Z},\,dE\,i\vec e_x\right] = -2\left(-\frac{f_{\mathrm{frq},L}}{2}\vec u\right)\times(dE\,\vec u_x)
=f_{\mathrm{frq},L}\,d\,E\,\vec u\,\vec u_{x},
$$

which is non-zero precisely when the transverse coupling is not parallel to the field. The selection rule $\delta m = \pm1$ for a transverse drive and $\delta m = 0$ for a longitudinal one is thus a statement about the vanishing of this cross product: the observable component along $\vec u$ commutes with $\tilde{H}_{\Psi,\mathrm{ham},Z}$ and the orthogonal components do not. In the spin-1/2 case the two non-commuting components are exactly the off-diagonal elements that connect the two eigenstates.

## The Stark Effect

### The Electric Coupling

An electric dipole $\vec d$ in a field $\vec E$ has energy $V_{\mathrm{pot}} = -\vec d\cdot\vec E$, giving the Hermitian coupling

$$
\tilde{H}_{\Psi,\mathrm{ham},S} = -\vec d\cdot\vec E = -E\,d\,i\vec e_x
$$

when the dipole operator is taken along the field direction and truncated to its off-diagonal matrix element $d$ between two levels. The choice $i\vec e_x$ is a choice of basis in the two-level space; a general dipole coupling is $-E(d_1\,i\vec e_x + d_2\,i\vec e_y)$, and the two components correspond to the two independent dipole matrix elements. In the two-level truncation the coupling is a scalar-free Hermitian element of $\mathbb{B}_{\Psi}$ with $\vec h_\Psi = (-d_1E, -d_2E, 0)$.

A physical dipole operator has a definite parity: $\vec d$ is odd under spatial inversion, so its diagonal matrix elements between states of definite parity vanish. For a pair of levels of opposite parity the only non-zero matrix element is the off-diagonal one, and the coupling therefore has no diagonal part. A spin-1/2 with no orbital structure — a bare magnetic moment — has no electric dipole coupling at this order at all; the electric field couples to the orbital motion, and the two-level truncation above represents a pair of opposite-parity orbital states dressed by the spin. The electron electric dipole moment, which would give a diagonal coupling, is a beyond-Standard-Model quantity and is not part of this framework.

### Linear Stark in a Degenerate Pair

Consider a pair of states of opposite parity and equal unperturbed energy, $f_{\mathrm{frq},0}= 0$. The Hamiltonian in the two-level space is

$$
\tilde H_{\Psi,\mathrm{ham}} = -E\,d\,i\vec e_x .
$$

This is a scalar-free Hermitian element with $\vec h_\Psi = (-dE,0,0)$, so its eigenvalues are

$$
\boxed{\;E_\pm = \pm\,dE\;},
$$

a **linear** Stark splitting. The eigenstates are $\tilde\Pi_{\mathrm{id},++}(\vec u_x),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_x)$, the equal superpositions of the two parity eigenstates, which carry opposite permanent dipole moments $\pm d$ along $\vec u_x$ and are therefore shifted linearly by the field. This is the situation of the hydrogen $n=2$ manifold, where the $2s$ and $2p$ states are degenerate and the Stark effect is linear; the degeneracy is what permits a permanent dipole moment to exist in the field direction.

In the algebra the linear Stark effect is nothing but the spectral decomposition of a scalar-free Hermitian element with a vector part along the field axis: $\tilde{H}_{\Psi,\mathrm{ham},S} = -dE\,i\vec e_x = -dE\,(\tilde\Pi_{\mathrm{id},++}(\vec u_x)-\tilde\Pi_{\mathrm{id},--}(\vec u_x))$, so the two eigenvalues are $\mp dE$ and the two eigenstates are the two idempotents of the field axis. The essential input is the degeneracy; without it the two idempotents are not degenerate and the linear splitting is modified, as the next subsection shows.

### Quadratic Stark and the Polarizability

Now take a non-degenerate pair, with unperturbed splitting $f_{\mathrm{frq},0}$ and the same off-diagonal coupling,

$$
\tilde H_{\Psi,\mathrm{ham}}(\digamma_{\mathrm{prm}}) = -\frac{f_{\mathrm{frq},0}}{2}\,i\vec e_z - E\,d\,i\vec e_x .
$$

The two eigenvalues are the spectral endpoints of a scalar-free Hermitian element with $\vec h_\Psi = (-Ed,0,-\frac{f_{\mathrm{frq},0}}{2})$:

$$
\boxed{\;E_\pm(E) = \pm\sqrt{\left(\frac{f_{\mathrm{frq},0}}{2}\right)^2 + (Ed)^2}\;}.
$$

For small fields, $|Ed|\ll f_{\mathrm{frq},0}$, expanding the square root gives

$$
E_-(E) = -\frac{f_{\mathrm{frq},0}}{2} -\frac{E^{2}\,d^{2}}{f_{\mathrm{frq},0}} + O(E^4),
\qquad
E_+(E) = +\frac{f_{\mathrm{frq},0}}{2} +\frac{E^{2}\,d^{2}}{f_{\mathrm{frq},0}} + O(E^4).
$$

The ground state therefore shifts downward by

$$
\delta E_0 = -\frac{E^{2}\,d^{2}}{f_{\mathrm{frq},0}} = -\frac{1}{2}\,\alpha E^2,
\qquad
\boxed{\;\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}\;}
$$

This is the **quadratic Stark effect**, and $\alpha$ is the static polarizability of the two-level system. The shift is second order in the field because the first-order shift $-\langle v_\pm,\vec d\cdot\vec E v_\pm\rangle$ vanishes: the two states have definite parity and no permanent dipole moment. Equivalently, in the algebra the diagonal part of the coupling in the unperturbed basis vanishes, so the coupling contributes only at second order. The exact expression above is the resummation of that perturbation series; its leading term is the polarizability formula.

The same result can be read directly in the algebra as a level repulsion: the two eigenvalues move apart as $E$ grows, and their separation

$$
E_+(E)-E_-(E) = \sqrt{(f_{\mathrm{frq},0})^2 + (2Ed)^2}
$$

increases from $f_{\mathrm{frq},0}$ toward $2|Ed|$. At $|Ed| =\frac{f_{\mathrm{frq},0}}{2}$ the nonlinearity is already appreciable: the exact lower-level shift is $-0.20711\,f_{\mathrm{frq},0}$ against the quadratic prediction $-0.25\,f_{\mathrm{frq},0}$. Deep in the perturbative regime, at $Ed =\frac{f_{\mathrm{frq},0}}{100}$, the two agree to five places, $-0.9999\,f_{\mathrm{frq},0}$ against $-0.f_{\mathrm{frq},0}$. The quadratic formula is the leading term of a convergent expansion in $(\frac{E\,d}{f_{\mathrm{frq},0}})^2$.

### The Resolvent and the Full Polarizability

The polarizability formula of the two-level model is the truncation of the standard second-order expression. For a state $v_0$ coupled by $V = -\vec d\cdot\vec E$ to a complete set of states $\{v_{n_{\mathrm{mag}}}\}$, the second-order shift is

$$
E_0^{(2)} = \sum_{n_{\mathrm{mag}}\neq 0}\frac{|\langle v_{n_{\mathrm{mag}}},Vv_0\rangle|^2}{E_0-E_{n_{\mathrm{mag}}}}
= -E_i E_j \sum_{n_{\mathrm{mag}}\neq 0}\frac{\langle v_0,d_iv_{n_{\mathrm{mag}}}\rangle\langle v_{n_{\mathrm{mag}}},d_jv_0\rangle}{E_{n_{\mathrm{mag}}}-E_0},
$$

which defines the polarizability tensor $\alpha_{ij} = 2\sum_{n_{\mathrm{mag}}\neq 0}\frac{\langle v_0,d_iv_{n_{\mathrm{mag}}}\rangle\langle v_{n_{\mathrm{mag}}},d_jv_0\rangle}{E_{n_{\mathrm{mag}}}-E_0}$ through $\delta E_0 = -\tfrac12\alpha_{ij}E_iE_j$. The two-level formula $\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}$ is the single-term version with one intermediate state. In the algebra the sum is over the spectral resolutions of the intermediate states, and the structure of the expression is the standard one: the coupling enters twice, once in the matrix element and once in the energy denominator, and the overall sign is negative because the ground state is pushed down by the admixture of the excited states.

For the hydrogen ground state the sum gives the standard result $\alpha_{\mathrm H} = \tfrac92 a_0^3$ in atomic units, i.e. $\alpha_{\mathrm H} = 4\pi\epsilon_0\cdot\tfrac92 a_0^3$ in SI; the $2p$ states dominate the sum, which is why the two-level truncation with the $1s$–$2p$ matrix element and the $1s$–$2p$ splitting already gives the correct order of magnitude. The framework does not evaluate the sum: the dipole matrix elements and the level spacings are data of the atomic problem, treated in the companion article *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case*.

### The Avoided Crossing

The two-level Stark Hamiltonian is the standard avoided-crossing problem. As the field is swept, the levels repel rather than cross; in the absence of the coupling they would cross at zero detuning, and the coupling $Ed$ opens a gap $2|Ed|$ at that point. In the algebra the repulsion is the statement that the two eigenvalues of a scalar-free Hermitian element are $\pm|\vec h_\Psi|$, and $|\vec h_\Psi| = \sqrt{(Ed)^2 + (\frac{f_{\mathrm{frq},0}}{2})^2}$ never vanishes when both components are present. The situation is exactly the effective Hamiltonian of the Rabi problem with the roles of detuning and drive exchanged: there the longitudinal component was $(\omega_0-\omega)$ and the transverse was $\omega_1$; here the longitudinal component is the detuning divided by two and the transverse component is the dipole coupling. The two problems are the same algebraic object, read in different physical variables.

## The Two Couplings Compared

### Both Are Hermitian Elements of $\mathbb{B}_{\Psi}$

The Zeeman and Stark couplings are

$$
\tilde{H}_{\Psi,\mathrm{ham},Z} = -\frac{f_{\mathrm{frq},L}}{2}\,i\vec e_z,
\qquad
\tilde{H}_{\Psi,\mathrm{ham},S} = -E\left(d_1\,i\vec e_x + d_2\,i\vec e_y\right),
$$

after choosing $\vec u_z$ along the magnetic field and noting that an electric field can have components along both transverse directions relative to it. Both are of the form $i\vec h_\Psi$ with real $\vec h_\Psi$; both are traceless if the permanent moments vanish; and both are elements of the informational sector, so both couple to the state through the Hermitian form, read through the trace and the spectral decomposition of $\mathbb{B}_{\Psi}$. Neither coupling requires an element of the material sector: the fields are external data that multiply Hermitian observables.

### Diagonal Versus Off-Diagonal

The difference between the two effects is the placement of the coupling in the energy eigenbasis.

| Feature | Zeeman | Stark |
|---|---|---|
| Coupling | $\tilde{H}_{\Psi,\mathrm{ham},Z} = -\frac{f_{\mathrm{frq},L}}{2}i\vec e_z$ | $\tilde{H}_{\Psi,\mathrm{ham},S} = -E(d_1i\vec e_x+d_2i\vec e_y)$ |
| Position in the $\vec u_z$ eigenbasis | diagonal | off-diagonal |
| Permanent moment? | yes (magnetic) | no (parity) |
| First-order shift | linear, $\pm\frac{f_{\mathrm{frq},L}}{2}$ | zero unless degenerate |
| Degenerate case | level crossing at $B=0$ | linear Stark, $\pm Ed$ |
| Non-degenerate case | — | quadratic Stark, $-\tfrac12\alpha E^2$ |
| Mixes the eigenstates? | no | yes |

The reason the magnetic coupling is diagonal is that the two spin states carry definite, opposite magnetic moments; the reason the electric coupling is off-diagonal is that they carry no definite electric dipole moment. In the algebra the first is the statement that $\tilde{H}_{\Psi,\mathrm{ham},Z}$ is a function of the same element $i\vec e_z$ that defines the eigenbasis, and the second is the statement that $\tilde{H}_{\Psi,\mathrm{ham},S}$ is built from $i\vec e_x$, which anticommutes with $i\vec e_z$: $i\vec e_x\,i\vec e_z = -i\vec e_z\,i\vec e_x = \vec e_y$. The commutator $[\tilde{H}_{\Psi,\mathrm{ham},Z},\tilde{H}_{\Psi,\mathrm{ham},S}] = -2(\vec h_{\Psi,Z}\times\vec h_{\Psi,S})$ is non-zero, so the two couplings are incompatible observables when the fields are not parallel; this is the algebraic statement of the fact that a magnetic field and a transverse electric field cannot be simultaneously diagonalised.

### Conventions of Sign

The signs in the two couplings follow from $V_{\mathrm{pot}} = -\vec\mu\cdot\vec B$ and $V_{\mathrm{pot}} = -\vec d\cdot\vec E$. In the convention of the companion exercise *Exercise: Spin Precession in a Magnetic Field*, the spin magnetic moment is taken along the spin, $\vec\mu = \gamma\vec S$, so that $\tilde{H}_{\Psi,\mathrm{ham},Z} = -\gamma B\tilde{S}_{\Psi,3} = -\frac{f_{\mathrm{frq},L}}{2}i\vec e_z$ with $\omega_L = \gamma B$. A negative gyromagnetic ratio (the electron) reverses the ordering of the two levels but not the structure; the algebra treats the sign of $\gamma$ as external data.

## What the Algebra Adds and What It Does Not

**Standard physics, transcribed.** The Zeeman Hamiltonian, the linear Zeeman splitting, the g-factor, the linear and quadratic Stark effects, the polarizability formula $\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}$, and the avoided crossing are all standard. The article adds no predictions.

**What the algebra organises.**

- **A common home.** Both field couplings are Hermitian elements of $\mathbb{B}_{\Psi}$, and both effects are read off by the two mechanisms of that subspace: the spectral decomposition for the eigenvalues and the normalised Hermitian form for the expectation values.
- **Isotropy of the Zeeman splitting as a spectral statement.** The eigenvalues $\pm|\vec h_\Psi|$ of a scalar-free Hermitian element depend on the magnitude of the vector part only, which is why the Zeeman splitting is independent of the field direction.
- **The diagonal/off-diagonal dichotomy.** The distinction between the linear Zeeman effect and the quadratic Stark effect is the distinction between a diagonal and an off-diagonal coupling, and in the algebra this is the distinction between a coupling proportional to $i\vec e_z$ and one proportional to $i\vec e_x$.
- **A unified avoided crossing.** The Stark two-level problem and the Rabi effective Hamiltonian are the same scalar-free Hermitian element read in different variables; the framework makes the identity of the two problems explicit.

**What the algebra does not supply.** The gyromagnetic ratio $\gamma$, the electric dipole matrix element $d$, and the level spacing $f_{\mathrm{frq},0}$ are external data of the specific system. The algebra supplies the two-dimensional structure and the way the parameters enter it; it does not supply their values. The relativistic corrections that give the electron $g\approx2$ are outside the scope of this subcategory.

## Open Questions

1. **The electric dipole moment of the electron.** A non-zero electron EDM would add a diagonal electric coupling and produce a linear Stark effect for a spin-1/2 in an electric field. Whether the framework has anything to say about the size of such a coupling, or about the discrete symmetries that forbid it, is open; the question is a standard one in particle physics and is not addressed here.

2. **Non-linear response beyond second order.** The exact two-level Stark shift is a square root, not a polynomial. Is there a systematic algebraic expansion of the eigenvalues of a two-level Hermitian element in powers of the transverse coupling, and does it have the structure of the standard perturbative series?

3. **The polarizability as a trace.** The polarizability $\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}$ is written here in terms of the two-level parameters. Can it be written as a bilinear pairing in the algebra, $\alpha\propto2\,\mathrm{Sc}(\ldots)$? The second-order formula suggests a resolvent kernel, which the algebra may or may not be able to represent.

4. **Combined fields and the crossed-field problem.** With both a magnetic and a transverse electric field present, the effective Hamiltonian is $\tilde H_{\Psi,\mathrm{ham}} = -\frac{f_{\mathrm{frq},L}}{2}i\vec e_z - E(d_1i\vec e_x+d_2i\vec e_y)$, the same form as the Rabi effective Hamiltonian. Is there a distinguished "crossed-field" geometry in which the two couplings are arranged symmetrically, and does the algebra name it?

5. **Empirical contact.** As everywhere in the series, the reformulation reproduces the standard predictions; whether its additional structure implies a measurable deviation is open.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the field axis, and the projection read is the magnetic or electric quantum number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The two elementary static field couplings of a spin-1/2 are Hermitian elements of the informational sector. The **Zeeman coupling** in a field $\vec B = B\vec u$ is

$$
\tilde{H}_{\Psi,\mathrm{ham},Z} = -\gamma B\,\tilde{S}_{\Psi}(\vec u) = -\frac{f_{\mathrm{frq},L}}{2}\,i\vec u,
\qquad \omega_L = \gamma B,
$$

with the spectral decomposition $\tilde{H}_{\Psi,\mathrm{ham},Z} = -\frac{f_{\mathrm{frq},L}}{2}\tilde\Pi_{\mathrm{id},++}(\vec u) +\frac{f_{\mathrm{frq},L}}{2}\tilde\Pi_{\mathrm{id},--}(\vec u)$ and linear, isotropic splitting $\delta E =\frac{1}{2\pi}|\omega_L| =\frac{1}{2\pi}|\gamma|B$. The field direction selects the eigenbasis $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$ and not the eigenvalues.

The **Stark coupling** is off-diagonal in the energy basis, $\tilde{H}_{\Psi,\mathrm{ham},S} = -E\,d\,i\vec e_x$ in a two-level truncation, and its effect depends on the degeneracy. For a degenerate pair it gives the linear Stark splitting $E_\pm = \pm Ed$, the exact spectrum of a scalar-free Hermitian element with the vector part along the field. For a non-degenerate pair with splitting $f_{\mathrm{frq},0}$ it gives $E_\pm = \pm\sqrt{(\frac{f_{\mathrm{frq},0}}{2})^2+(Ed)^2}$, whose expansion is the quadratic Stark shift

$$
\delta E_0 = -\frac{E^{2}\,d^{2}}{f_{\mathrm{frq},0}} = -\frac{1}{2}\alpha E^2,
\qquad
\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}},
$$

and whose level repulsion is the avoided crossing with gap $2|Ed|$.

The two effects differ because a spin-1/2 carries a permanent magnetic dipole and no permanent electric dipole: the magnetic coupling is diagonal and gives a first-order shift, and the electric coupling is off-diagonal and gives a second-order shift unless a degeneracy supplies a permanent moment in the field direction. The algebra expresses this as the difference between a coupling proportional to the same $i\vec e_z$ that defines the energy basis and a coupling proportional to a transverse $i\vec e_x$. Both couplings are incompatible observables when the fields are not parallel, with commutator $[\tilde{H}_{\Psi,\mathrm{ham},Z},\tilde{H}_{\Psi,\mathrm{ham},S}] = -2(\vec h_{\Psi,Z}\times\vec h_{\Psi,S})$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) subspace; home of both couplings |
| $\tilde{S}_{\Psi}(\vec u) =\frac{1}{4\pi}i\vec u$ | Spin observable along $\vec u$ |
| $\tilde{H}_{\Psi,\mathrm{ham},Z} = -\gamma B\tilde{S}_{\Psi}(\vec u) = -\frac{f_{\mathrm{frq},L}}{2}i\vec u$ | Zeeman coupling |
| $\omega_L = \gamma B$ | Larmor frequency |
| $\delta E_{\mathrm{Zeeman}} =\frac{1}{2\pi}\lvert\omega_L\rvert =\frac{1}{2\pi}\lvert\gamma\rvert B$ | Zeeman splitting |
| $\tilde{H}_{\Psi,\mathrm{ham},S} = -E(d_1i\vec e_x+d_2i\vec e_y)$ | Stark coupling (two-level truncation) |
| $d$ | Electric dipole matrix element between the two levels |
| $E_\pm = \pm Ed$ | Linear Stark splitting (degenerate pair) |
| $E_\pm = \pm\sqrt{(\frac{f_{\mathrm{frq},0}}{2})^2+(Ed)^2}$ | Exact two-level Stark levels |
| $\alpha =\frac{2\,d^{2}}{f_{\mathrm{frq},0}}$ | Static polarizability of the two-level system |
| $\delta E_0 = -\tfrac12\alpha E^2$ | Quadratic Stark shift |
| $[\tilde{H}_{\Psi,1},\tilde{H}_{\Psi,2}] = -2(\vec h_{\Psi,1}\times\vec h_{\Psi,2})$ | Commutator of two Hermitian elements |

## Further Reading

- P. Zeeman, "On the Influence of Magnetism on the Nature of the Light Emitted by a Substance," *Philosophical Magazine* **43** (1897) 226–239, for the discovery of the magnetic splitting.
- A. E. Ruark, "The Zeeman Effect and Stark Effect of Hydrogen in Wave Mechanics," *Physical Review* **31** (1928) 533–538, for the early wave-mechanical treatment of both effects.
- J. Stark, "Beobachtungen über den Effekt des elektrischen Feldes auf Spektrallinien," *Annalen der Physik* **43** (1914) 965–982, for the discovery of the electric splitting.
- P. S. Epstein, "The Stark Effect from the Point of View of Schrödinger's Quantum Theory," *Physical Review* **28** (1926) 695–710, for the linear Stark effect of the degenerate hydrogenic levels.
- L. D. Landau and E. M. Lifshitz, *Quantum Mechanics: Non-Relativistic Theory* (Pergamon, 1977), for the systematic perturbation theory of the Stark and Zeeman effects.
- H. A. Bethe and E. E. Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms* (Springer, 1957), for the atomic polarizability and the higher-order Stark corrections.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the spin-1/2 Zeeman Hamiltonian and the g-factor.
- Claude Cohen-Tannoudji, Bernard Diu, and Franck Laloë, *Quantum Mechanics* (Wiley, 1977), for the two-level Stark treatment and the avoided crossing.
