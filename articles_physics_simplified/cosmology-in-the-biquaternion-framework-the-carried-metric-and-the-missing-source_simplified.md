# __Cosmology in the Biquaternion Framework: The Carried Metric and the Missing Source (simplified)__

----> <a href="../articles_physics/cosmology-in-the-biquaternion-framework-the-carried-metric-and-the-missing-source.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework carries the FLRW line element — $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=\mathrm{diag}(-1,a^{2},a^{2},a^{2})$ for an arbitrary supplied scale factor — but carrying is not deriving: nothing selects the metric or produces $a$, homogeneity has no home in the algebra, the perfect-fluid source collapses to its trace (and a radiation source to zero), the thermodynamics is rank two, and $\Lambda$ has no reading in any of its three senses, so no cosmological result can be reported as a framework result.

**Symbols:** $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$ the frame legs with Gram matrix $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$, $\langle\cdot,\cdot\rangle_{\natural}$ the inherited bilinear form; $a(r'_t)$ the scale factor, $N(r'_t)$ the lapse function, $k\in\{-1,0,+1\}$ the spatial-curvature parameter, $\gamma_{ij}$ the unit-curvature three-metric, $\sigma_i$ spatial frame vectors, $\delta_{ij}$ the flat three-metric, $\bar\gamma$ the normalised slice metric; $H\equiv(da/dt')/a$ the Hubble rate, $U(\phi,H)$ the effective potential coarse-grained at the Hubble scale and $X\equiv H^{-1}\partial U/\partial H$ its dimensionless running, $\rho$ density, $p$ pressure, $\Lambda$ the cosmological constant, $G$ Newton's constant, $c$ the light speed, $t'$ and $r'_t$ time coordinates; $T_{\imath\jmath}$ the stress array, $\varepsilon_\imath$ metric signs, $e_t$ the scalar unit; $c_{\mathrm{loc}}=1/\sqrt{\epsilon\mu}$ the local light speed; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ a Hermitian Hamiltonian in $\mathbb B_\Psi$, $\beta$ inverse temperature, $Z$ the partition function, $\mathrm{Sc}$ the scalar part; $\tilde U$ a unit real quaternion, $\mathbb B_H$ the quaternion subalgebra, $\mathbb B=\mathbb B_\Phi\oplus\mathbb B_\Psi$ the two-sector split.

## The Load-Bearing Ideas

### 1. The FLRW metric is carried, and nothing selects it

The frame route carries an arbitrary Lorentzian metric, since four fields $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$ with $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$ represent any such metric locally, a $g$-orthonormal frame being mappable into $\mathbb B_\Phi$ by a pointwise linear isometry of quadratic spaces of the same inertia. With $\tilde E_{\Phi,0}=iN(r'_t)e_t$ and $\tilde E_{\Phi,i}=a(r'_t)\sigma_i(r_x)$, where $\sigma_i$ spans the spatial span with $\langle\sigma_i,\sigma_j\rangle_{\natural}=\gamma_{ij}$, one has $g_{\imath\jmath}=\mathrm{diag}(-N^{2},a^{2}\gamma_{ij})$, and for flat slices the recomputed identity is $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=\mathrm{diag}(-1,a^{2},a^{2},a^{2})$ — the FLRW metric with $k=0$ and arbitrary scale factor, carried in the algebra's own operations. Three qualifications are the whole content: carrying is not deriving, since $a(r'_t)$ is a function the frame is given and the algebra produces no value, no equation and no reason to prefer FLRW; the verified identity is a consistency check on the carrier, not a computed scale factor; and the curved slice is a separate step, since for $k\neq0$ the spatial metric $a^{2}\gamma_{ij}$ is not flat and the frame must be built for it.

### 2. Isotropy has a home; homogeneity and the local-scale route do not

Isotropy is available: the isotropy group about a point is $SO(3)$ and the algebra contains its double cover, the unit real quaternions in $\mathbb B_H\subset\mathbb B$, a unit $\tilde U$ acting by rotor conjugation. Homogeneity is not: it is a statement about the three-parameter translation group acting transitively on spatial slices, hence about the manifold, not the tangent space at a point. The framework's own locality device — the local scale $c_{\mathrm{loc}}=1/\sqrt{\epsilon\mu}$ of the imaginary time axis — cannot write a scale factor either, and this is an exact negative: in its derivative-rule reading the metric is $g_{\imath\jmath}=\mathrm{diag}(-c_{\mathrm{loc}}(\cdot)^{2},1,1,1)$ with $c_{\mathrm{loc}}=c$, one free function, no shift and flat spatial slices, so a time-dependent $c_{\mathrm{loc}}(r'_t)$ gives a metric that is flat under $d\tau=c_{\mathrm{loc}}dt'$, producing no expansion, while a spatially varying $c_{\mathrm{loc}}$ gives genuine curvature but not an FLRW metric. If a cosmological metric enters, it enters by the frame route, which abandons that device.

### 3. The status ledger: three kinds of statement

Every item is sorted into established, obstacle with a known route, or obstacle with no route yet — and naming an object is not a route to it.

| Construction | Status |
| --- | --- |
| FLRW metric with $k=0$, arbitrary $a$ | established (carried, not derived) |
| constant-curvature frame, $k=\pm1$ | established: Cholesky factor of $a^{2}\bar\gamma$, curvature $6k/a^{2}$ |
| isotropy | available, as the $SO(3)$ double cover |
| homogeneity | not available: a manifold statement |
| Friedmann equations | obstacle with a known route |
| perfect-fluid source in rank-two form | obstacle with no route yet |
| continuum thermodynamics | obstacle with no route yet |
| $\Lambda$ | a term with no reading here — none of the three |
| Wilsonian running of the vacuum energy | no route; the target's shape is known |
| de Sitter stability of a carried background | no route; needs $H$ and $U(\phi,H)$ |

The Friedmann equations are $H^{2}=(8\pi G/3)\rho-kc^{2}/a^{2}+\Lambda c^{2}/3$ and $a^{-1}d^{2}a/dt'^{2}=-(4\pi G/3)(\rho+3p)+\Lambda c^{2}/3$, and they are the Einstein equations on a homogeneous and isotropic ansatz, inheriting whatever status those have — no more. Because the framework has not derived the Einstein equations, it has not derived the Friedmann equations, and no cosmological result can be reported as a framework result while that ceiling holds.

### 4. The two rank-two obstacles: the source and the thermodynamics

A perfect fluid needs a symmetric rank-two tensor with two independent functions $\rho$ and $p$ and a four-velocity, but the framework's packaging $\sum_{\imath\jmath}T_{\imath\jmath}\varepsilon_\imath\bar\varepsilon_\jmath=(\sum_\imath T_{\imath\imath})e_t$ collapses the whole tensor to its trace, and for a traceless symmetric object it vanishes identically. Two consequences: in the fluid rest frame $T_{\imath\jmath}=\mathrm{diag}(\rho,p,p,p)$ the packaging gives $(-\rho+3p)e_t$, losing the separate $\rho$ and $p$ the Friedmann equations need; and for radiation, $p=\rho/3$, so $-\rho+3p=0$ and the framework's natural packaging of a radiation-dominated source is zero. What is open is a carrier for symmetric rank-two content that does not collapse to the trace, or a dynamics that produces one — two different questions, the first of which is closed. The thermodynamics is the qubit thermodynamics: for $\tilde H_\Psi=h_te_t+i\vec h_\Psi$, $Z=2\mathrm{Sc}(\exp(-\beta H))=2\exp(-\beta h_t)\cosh(\beta|\vec h_\Psi|)$, the partition function of a two-level system with energies $h_t\pm|\vec h_\Psi|$, and its entropy is bounded by $\log2$. There is no field-theoretic partition function, no thermodynamic limit and no volume — the trace has no integral and no metric measure, so no density, no pressure and no extensive quantity can be formed — and no equation of state, since the two-level state supplies no $p=w\rho$. The pairing is a trace over the two-dimensional fibre, and that rank-two limitation is the article's main new observation.

### 5. $\Lambda$, the labelled speculation, and the two overclaims

Standard cosmology treats $\Lambda$ as a parameter of the field equation $G_{\imath\jmath}+\Lambda g_{\imath\jmath}=(8\pi G/c^{4})T_{\imath\jmath}$ or as an integration constant of the unimodular formulation, and the framework has neither interpretation available: there is no field equation for a parameter to sit in and no trace-free structure to take, no framework quantity with $\Lambda$'s dimensions, and no route from the two-sector structure to a value. A third reading exists in Wilsonian treatments of scalar cosmology and the framework lacks it too: coarse-graining the potential at the Hubble scale puts the correction into the density as $-H^{2}X$ with $X\equiv H^{-1}\partial U/\partial H$, and constant $H$ pins $X_\star=-\frac{H_\star^{2}}{32\pi^{2}}\frac{h}{2\pi}$ and $U_0=3M_p^{2}H_\star^{2}-\frac{H_\star^{4}}{32\pi^{2}}\frac{h}{2\pi}$, so $\Lambda$ is the coefficient of a running rather than a parameter or an integration constant. It predicts no number and is unreachable here, but it fixes the form an adequate source must reduce to, $\rho=\tfrac12\dot\phi^{2}+U-H^{2}X$, which a candidate carrier can be tested against before any action exists. The two-sector cosmological reading — material sector for geometry and sources, informational sector for something else — is a speculation with no derivation, labelled as such: the framework supplies no coupling beyond the kinematic rotor conjugation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$, which is a Lorentz transformation of the material sector and does no cosmological work; a genuine one-sector-sources-the-other mechanism would contribute to an effective $T_{\imath\jmath}$ and hence to the Friedmann equations, and its absence is the absence of the mechanism. Two overclaims are named so that they are not made: "the extra sector is dark energy" (or dark matter), which has no coupling, no source term and no equation behind it; and "the framework predicts a scale factor or a Hubble rate", which it does not, since $\mathrm{diag}(-1,a^{2},a^{2},a^{2})$ for an arbitrary supplied $a$ is an identity about the bilinear form. The no-upgrade rule applies: a carried metric must not be read as a derived solution, and a transcribed Friedmann equation must not be read as a framework result.

## What the Article Does Not Claim

It does not claim the scale factor is derived: it is supplied. It does not claim homogeneity is available: only isotropy is. It does not claim the Friedmann equations are framework results: the Einstein equations are underived. It does not claim a perfect-fluid source exists in rank-two form: it collapses to the trace, and radiation to zero. It does not claim continuum thermodynamics: the entropy is bounded by $\log2$. It does not claim $\Lambda$ has a reading in any of its three senses — parameter, integration constant, coefficient of a running. It does not claim the two-sector cosmology: it is labelled speculation. It does not claim dark energy or dark matter, nor a predicted $H$.

## Five-Sentence Summary

1. The frame route carries the $k=0$ FLRW metric with an arbitrary scale factor, and the constant-curvature slices with curvature $6k/a^{2}$.
2. Isotropy is available through the $SO(3)$ double cover, homogeneity is not, and the local-scale device cannot write a scale factor at all.
3. The Friedmann equations are an obstacle with a known route, under the ceiling that the Einstein equations are not derived.
4. The perfect-fluid source and continuum thermodynamics are obstacles with no route, because the packaging collapses to the trace and the thermodynamics is rank two.
5. $\Lambda$ has none of the three readings — parameter, integration constant, coefficient of a running — the two-sector cosmology is labelled speculation, and the dark-energy and predicted-$H$ overclaims are refused.

## One-Sentence Version

The framework carries the FLRW geometry exactly but derives no scale factor, no Friedmann equation, no perfect-fluid source, no continuum thermodynamics and no $\Lambda$, and its one cosmological speculation is labelled as such.

## What This Simplification Omits

- The explicit Cholesky construction of the curved-slice frame; the detailed thermodynamic rank-two argument; the ordered programme of six items; notation and further reading.

Kept: the claim; the symbol list; the carried metric with its three qualifications; isotropy, homogeneity and the local-scale negatives; the full status table; the Friedmann equations and their ceiling; the trace collapse with the radiation case; the two-level $Z$ and $\log2$ bound; all three $\Lambda$ readings and why none is available, with the source form the third one fixes; the speculation and the two refused overclaims.
