# __Maxwell's Equations in Chiral Media: The Quaternionic Reformulation (simplified)__

----> <a href="../articles_physics/maxwells-equations-in-chiral-media-the-quaternionic-reformulation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The time-harmonic Maxwell system of a Drude–Born–Fedorov chiral medium is diagonalised by two complex quaternionic combinations of the fields, $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and $\tilde Ξ=\vec{\mathcal E}-i\vec{\mathcal H}$, each of which satisfies a scalar-shifted Beltrami equation $D_3Ξ=2\pi\nu_{\Phi,-}Ξ$ or $D_3\tilde Ξ=-2\pi\nu_{\Phi,+}\tilde Ξ$ whose two wavenumbers differ by exactly the optical activity.

**Symbols:** $\epsilon$, $\mu$ the ordinary permittivity and permeability, $\beta$ the chirality measure (Pasteur parameter, a length); $\vec D=\epsilon(\vec E+\beta\operatorname{rot}\vec E)$, $\vec B=\mu(\vec H+\beta\operatorname{rot}\vec H)$; $Z=\sqrt{\mu/\epsilon}$ the impedance; $\vec{\mathcal E}=\vec E$ and $\vec{\mathcal H}=Z\vec H$ the integer-dimension normalisation, $\vec j_{\mathrm n}=Z\vec j$ the normalised current; $k_\Phi=2\pi\nu_\Phi=\omega/c$ the ordinary wavenumber; $D_3=\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ the Moisil–Theodoresco operator with $D_3^2=-\Delta_\Phi$; $\alpha$ the scalar shift; $\mathrm{Sd}_\alpha$ the Helmholtz fundamental solution; $\delta\theta$ the rotation of polarisation over length $L$.

## The Load-Bearing Ideas

### 1. The medium is defined by one extra parameter

In a chiral medium the electric displacement and the magnetic induction each respond to both fields: the Drude–Born–Fedorov relations $\vec D=\epsilon(\vec E+\beta\operatorname{rot}\vec E)$ and $\vec B=\mu(\vec H+\beta\operatorname{rot}\vec H)$, with $\beta$ a real scalar of the dimension of a length, reduce to the ordinary relations at $\beta=0$. Three consequences follow: simultaneous polarisation (an electric excitation polarises the medium magnetically and conversely — the magnetoelectric coupling); optical activity (because $\beta\operatorname{rot}$ is first order in the wave vector and flips sign with the handedness of the polarisation, the two circular polarisations acquire different effective wavenumbers); and a conserved charge, since the field equations still imply $\operatorname{div}\vec j-i\omega\rho=0$. The word must be disambiguated: everywhere else in the series "chiral" names a property of a fermion, the inequivalence of left- and right-handed spinor components; here it names a property of the medium.

### 2. The system diagonalises into two Beltrami equations

In the normalisation $\vec{\mathcal E}=\vec E$, $\vec{\mathcal H}=Z\vec H$, $\vec j_{\mathrm n}=Z\vec j$, the chiral system reads $\operatorname{rot}\vec{\mathcal E}=ik_\Phi(\vec{\mathcal H}+\beta\operatorname{rot}\vec{\mathcal H})$ and $\operatorname{rot}\vec{\mathcal H}=-ik_\Phi(\vec{\mathcal E}+\beta\operatorname{rot}\vec{\mathcal E})+\vec j_{\mathrm n}$: the ordinary pair with the rotation terms shifted. The two combinations $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and $\tilde Ξ=\vec{\mathcal E}-i\vec{\mathcal H}$ — inverse to $\vec{\mathcal E}=\frac12(Ξ+\tilde Ξ)$, $\vec{\mathcal H}=\frac12(Ξ-\tilde Ξ)/i$ — are the two circular polarisations, and for real fields they are complex conjugates, $\tilde Ξ=Ξ^*$. In the absence of sources they satisfy the diagonal system

| polarisation | field | equation | wavenumber |
| --- | --- | --- | --- |
| left-handed | $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ | $(D_3-2\pi\nu_{\Phi,-})Ξ=0$ | $\nu_{\Phi,-}=\dfrac{\nu_\Phi}{1-\nu_\Phi\beta}$ |
| right-handed | $\tilde Ξ=\vec{\mathcal E}-i\vec{\mathcal H}$ | $(D_3+2\pi\nu_{\Phi,+})\tilde Ξ=0$ | $\nu_{\Phi,+}=\dfrac{\nu_\Phi}{1+\nu_\Phi\beta}$ |

In vectors this is the Beltrami pair $\operatorname{rot}Ξ-2\pi\nu_{\Phi,-}Ξ=0$ and $\operatorname{rot}\tilde Ξ+2\pi\nu_{\Phi,+}\tilde Ξ=0$, and with sources the right-hand sides are $\frac{i}{2\pi\nu_\Phi}(2\pi\nu_{\Phi,-}\vec j_{\mathrm n}+\operatorname{div}\vec j_{\mathrm n})$ and $-\frac{i}{2\pi\nu_\Phi}(2\pi\nu_{\Phi,+}\vec j_{\mathrm n}-\operatorname{div}\vec j_{\mathrm n})$. The combination is not a new object: with $\vec{\mathcal E}=\vec E$ and $\vec{\mathcal H}=Z\vec H$ one has $Ξ=-i\tilde F=i\tilde F^\natural$, since $\tilde F$ is a pure vector and $\tilde F^\natural=-\tilde F$ on vectors — so the split the framework already makes between the two halves of the field is what performs the diagonalisation.

### 3. The two wavenumbers are the optical activity

At $\beta=0$ the constants coincide, $\nu_{\Phi,+}=\nu_{\Phi,-}=\nu_\Phi$, the two equations are the same, and the diagonalisation reduces to the ordinary split into circular polarisations. For $\beta\neq0$ one has $\nu_{\Phi,+}\nu_{\Phi,-}=\frac{\nu_\Phi^2}{1-\nu_\Phi^2\beta^2}$, $\nu_{\Phi,-}-\nu_{\Phi,+}=\frac{2\nu_\Phi^2\beta}{1-\nu_\Phi^2\beta^2}$ and $\nu_{\Phi,+}+\nu_{\Phi,-}=\frac{2\nu_\Phi}{1-\nu_\Phi^2\beta^2}$, and the difference is the optical activity. A linearly polarised incident wave is their superposition, and over a distance $L$ the plane of polarisation rotates by $\delta\theta=\frac12(2\pi\nu_{\Phi,-}-2\pi\nu_{\Phi,+})L=\frac{4\pi^2\nu_\Phi^2\beta}{1-4\pi^2\nu_\Phi^2\beta^2}L$, which tends to $4\pi^2\nu_\Phi^2\beta L$ for small $\beta$ — the standard law of optical activity, and the quantity a measurement of the rotation angle determines. The denominators $1-\nu_\Phi^2\beta^2$ also fix the domain of the linearised Drude–Born–Fedorov description.

### 4. The equations are Helmholtz–Dirac, and carry a function theory

Equations of the form $D_{3\pm\alpha}u=0$ with scalar shift $\alpha$ satisfy $\Delta_\Phi+\alpha^2=-(D_3+\alpha)(D_3-\alpha)$ — the same factorisation as the four-dimensional $\Box_\Phi$, one dimension lower — and they form the classical Helmholtz–Dirac family of Clifford analysis. The kernel is built from the Helmholtz fundamental solution $\mathrm{Sd}_\alpha(x)=-\frac{\exp(i\alpha|x|)}{4\pi|x|}$ with $\operatorname{Im}\alpha\ge0$, which selects the outgoing kernel, and $\mathcal V_{\mathrm{vek},\pm\alpha}=-(D_3\mp\alpha)\mathrm{Sd}_\alpha$ are fundamental solutions of $D_{3\pm\alpha}$. On a bounded domain with Liapunov boundary, the Teodorescu transform, the Cauchy-type integral, the singular integral $S_\alpha$ and the projections $P_\alpha=\frac12(I+S_\alpha)$, $Q_\alpha=I-P_\alpha$ satisfy the four classical theorems — Borel–Pompeiu, Cauchy, Plemelj–Sokhotski and the jump relations. The same kernel is a computational basis, not only a language: a collocation method solves the exterior chiral scattering problem with right-linear combinations of the fundamental solutions of $D_{3\pm\alpha}$, using their completeness and the extendability characterisation as its guarantee.

### 5. The energy balance, and what is and is not claimed

Applying the quaternionic Stokes theorem to the pair of fields gives the energy balance as a corollary: the flux of the complex Poynting vector $\langle[\vec{\mathcal E}\times\vec{\mathcal H}^*],\vec u\rangle$ through the boundary equals the stored and dissipated terms in the volume, with coefficients $\frac{2\pi i\nu_\Phi^*}{1-2\pi\nu_\Phi^{*2}\beta^{*2}}$ and $\frac{2\pi i\nu_\Phi}{1-4\pi^2\nu_\Phi^2\beta^2}$ on the two field pairings and the current terms on the right. Two restrictions bound the scope: $\beta$ is taken real and the medium lossless, so the absorbing case in which $\beta$ is complex and the two circular polarisations are absorbed differently — circular dichroism — is not treated. The reformulation, the diagonalisation and the two differential identities it rests on are recomputed and exact; the boundary-integral identity itself is recorded as attributed rather than re-derived, and the numerical method's convergence is reported from the source rather than proved here. Inhomogeneous and stratified media are covered by letting $\epsilon$, $\mu$ and $\beta$ be continuously differentiable functions of position.

## What the Article Does Not Claim

- It does not re-derive the boundary-integral energy identity.
- It does not reproduce the completeness proof.
- It does not treat the absorbing case.
- It does not treat a fully inhomogeneous medium.

## Five-Sentence Summary

1. A chiral medium is an isotropic medium with a magnetoelectric response, described by the Drude–Born–Fedorov relations and one extra parameter $\beta$ of dimension length.
2. The two complex combinations $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and $\tilde Ξ=\vec{\mathcal E}-i\vec{\mathcal H}$ diagonalise the Maxwell system into two Beltrami equations with wavenumbers $\nu_\Phi/(1\mp\nu_\Phi\beta)$.
3. Their difference is the optical activity, giving the rotation $\delta\theta=\frac{4\pi^2\nu_\Phi^2\beta}{1-4\pi^2\nu_\Phi^2\beta^2}L$, which is $4\pi^2\nu_\Phi^2\beta L$ for small $\beta$.
4. The diagonal equations are the Helmholtz–Dirac family $D_{3\pm\alpha}u=0$, whose kernel, integral theorems and completeness support both the analysis and a numerical scattering method.
5. The energy balance follows from quaternionic Stokes, while complex $\beta$, circular dichroism and a proved convergence rate are explicitly not claimed.

## One-Sentence Version

The Drude–Born–Fedorov chiral system is diagonalised by $Ξ=\vec{\mathcal E}+i\vec{\mathcal H}$ and its complex conjugate into two scalar-shifted Beltrami equations with wavenumbers $\nu_\Phi/(1\mp\nu_\Phi\beta)$, whose difference is precisely the optical activity.

## What This Simplification Omits

- The two-line derivation of the diagonal system, the detailed statements of the four integral theorems, the numerical collocation scheme and its convergence discussion, the full energy-balance identity, the stratified-medium treatment, and the notation table.

Kept: the claim; the symbol list; the three consequences of the constitutive relations and the word disambiguation; the normalised system, the polarisation table with both equations and wavenumbers, the sourced right-hand sides and the $Ξ=-i\tilde F$ bridge; the wavenumber relations and the rotation formula with its small-$\beta$ limit; the Helmholtz–Dirac factorisation, kernel and four theorems; and the energy balance with both restrictions, the attributed identity and the inhomogeneous extension.
