# __The Regulator and the Subtraction of QCD+QED: The Lattice, the Ward Identity and the Slavnov–Taylor Identity (simplified)__

----> <a href="../articles_physics/the-regulator-and-the-subtraction-of-qcd-plus-qed-the-lattice-the-ward-identity-and-the-slavnov-taylor-identity.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** QCD+QED requires a regulator that preserves both gauge symmetries, and its subtraction must respect the abelian Ward identity and the non-abelian Slavnov–Taylor identities; these protect massless photons and gluons, single couplings, and the absence of mixed counterterms.

## The Load-Bearing Ideas

### 1. Gauge-invariant regulators
- **Dimensional regularisation** ($D=4-2\epsilon$): preserves both gauge symmetries and the abelian Ward identity; used for perturbation theory; the axial anomaly and $\mathsf{V}_{\mathrm{vol}}$ need the standard prescription, and instanton sectors are not regulated by it.
- **The lattice**: compact $\mathrm{SU}(3)$ links $U_{\imath}(x)$ and $\mathrm{U}(1)$ phases preserve both gauge symmetries exactly at finite spacing and regulate instantons/theta non-perturbatively. Wilson fermions remove doublers at the cost of explicit chiral-symmetry breaking; staggered/domain-wall/overlap forms restore chiral symmetry. Because the fermions are vector-like, the Nielsen–Ninomiya obstruction is milder; there is no scalar or weak link variable.

### 2. Abelian Ward–Takahashi identity
$$
k_{\imath}\Gamma_{\psi,\imath}(p+k,p)=eQ_\psi\left[S_\psi^{-1}(p+k)-S_\psi^{-1}(p)\right],\qquad k=p'-p.
$$
It implies:
- $k_{\imath}\Pi_{\imath\jmath}(k)=0$: the photon self-energy is transverse, so no photon mass is generated;
- $Z_{\psi,1,e}=Z_{2,\psi}$: the vertex renormalisation is tied to the fermion field renormalisation, leaving one electric coupling $e$;
- no mixed photon–gluon counterterm (together with $\mathrm{Tr}(T_{a})=0$).

### 3. Anomalous axial Ward identity
$$
\partial_{\imath} j_{5,\imath}=\frac{g_s^2N_f}{16\pi^2}G\tilde G+\alpha_u/2\sum_\psi N_cQ_\psi^2 F\tilde F.
$$
The gauge currents are vector and conserved; this is the axial anomaly, not a gauge anomaly. It carries the same coefficient as the theta term.

### 4. Slavnov–Taylor identities
For the quark–gluon vertex,
$$
k_{\imath}\Gamma_{q\bar q g,a,\imath}(p+k,p)
=g_sT_{a}\left[S^{-1}(p+k)-S^{-1}(p)\right]+\text{ghost dressing term}.
$$
The ghost dressing term vanishes in Feynman gauge (or for the longitudinal part in Landau gauge). The ghost–gluon, three-gluon and four-gluon identities enforce the single colour coupling $g_s$ and gluon transversality. Both symmetries combine into a two-parameter BRST master equation; only the colour ghosts couple, the abelian ghost decouples.

### 5. Subtraction
Counterterms are chosen in a scheme ($\overline{\mathrm{MS}}$ or on shell) preserving the identities: two couplings, nine masses, field renormalisations, and no perturbative theta counterterm because $G\tilde G$ is a total derivative and there is no other dimension-four CP-odd colour operator to mix with. $\theta_{\mathrm{QCD}}$ is defined physically through the theta vacuum and $\bar\theta$.


### 6. Additional review points
- A lattice regulator preserves gauge invariance at the cost of explicit Lorentz breaking; dimensional regularisation preserves Lorentz invariance and requires care with gamma-five.
- The Ward identity makes the photon–fermion vertex transverse and keeps electric-charge renormalisation universal.
- The Slavnov–Taylor identities relate gluon, ghost, three-gluon, and quark–gluon renormalisations in the colour sector.
- Subtractions are local and order-by-order; minimal subtraction keeps only poles, on-shell subtraction fixes physical electric charge and masses.
- Mixed amplitudes obey both identities, so a regulator must preserve or restore both before predictions are extracted.

### Why this article is longer than a bare definition

The full article compares lattice and dimensional regularization, derives the Ward and Slavnov–Taylor constraints, explains the subtraction schemes, and shows how the identities restrict the counterterm list.


### 7. Key checks and limits

**Derivation snapshot.** A lattice regulator preserves gauge invariance and the compact topology of the colour group, at the cost of breaking Lorentz invariance explicitly; a dimensional regulator preserves Lorentz invariance and the Ward identities for the abelian sector, and the non-abelian Slavnov–Taylor identities require a consistent treatment of the Levi-Civita tensor and the gamma-five sector, though the vector current and the beta functions do not depend on that choice. In either scheme the divergences are local polynomials in momenta and masses.

**Counting check.** The Ward identity protects the abelian vertex and electric-charge universality; the Slavnov–Taylor identity relates the gluon, ghost, and quark–gluon renormalisations. The regulator must preserve or restore these identities.

**Limit check.** In the QED limit $g_s=0$, only the Ward identity remains and the photon self-energy is transverse. In the QCD limit $e=0$, only the Slavnov–Taylor identities remain and the gluon–ghost relation fixes the colour beta function.


**Place in the category.** The identities constrain the counterterms of The Counterterms of QCD+QED and the one-loop coefficients of The One-Loop Coefficient. The gauge-fixing and ghost sector is in The Promotion. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Dimensional regularisation and the lattice provide gauge-invariant regulators for the colour and electromagnetic factors. The abelian Ward–Takahashi identity makes the photon self-energy transverse and ties the electric vertex to the fermion field renormalisation. The non-abelian Slavnov–Taylor identities make the gluon transverse and ensure one colour coupling across all vertices. The anomalous axial Ward identity has coefficients matching the theta term. Subtraction removes the divergences while preserving these identities, leaving two couplings, nine masses and $\theta_{\mathrm{QCD}}$ unrenormalised perturbatively.

## The One-Sentence Version
Gauge-invariant regulation plus the Ward and Slavnov–Taylor identities restrict the counterterms to two couplings, nine masses and field renormalisations, with $\theta_{\mathrm{QCD}}$ perturbatively unrenormalised.

## What This Simplification Omits
The detailed lattice fermion formulations, the full BRST derivation, the explicit ghost dressing structure, and the renormalisation-condition discussion are compressed. The full article states the identities, their consequences and the checks.
