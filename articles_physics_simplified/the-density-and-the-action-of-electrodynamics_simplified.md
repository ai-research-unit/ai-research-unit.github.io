# __The Density and the Action of Electrodynamics: Maxwell, Dirac, and the One Charge (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-density-and-the-action-of-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The density is Maxwell plus the minimally coupled Dirac term plus an optional scalar, with one charge $e$ in the derivative, the current and the vertex; the action is its four-volume integral, $S=\int\mathrm d^{4}r_{\Phi}\,\mathcal L_{\mathrm{em}}$, the object varied, exponentiated and continued.

## The Load-Bearing Ideas

### 1. The density

$$
\mathcal L_{\mathrm{em}}=-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}+\sum_{f\in\mathrm{ch}}\bar\psi_f \mathbf D_\partial\psi_f-2\pi e\sum_{f\in\mathrm{ch}}\bar\psi_f\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath} Q_f\psi_f-\sum_{f\in\mathrm{ch}}m_f\bar\psi_f\psi_f+\mathcal L_{\mathrm{scalar}},
$$
$$
\mathcal L_{\mathrm{scalar}}=(D_{\imath}\Xi)^{\natural}(D_{\imath}\Xi)-m_0^{2}\Xi^{\natural}\Xi-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2},
$$
with $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$. Since $F^{2}=2(\vec B^{2}-\vec E^{2})$, the $-\tfrac14$ makes the energy $\tfrac12(\vec E^{2}+\vec B^{2})$ positive; the mass is the only term pairing the chiralities; the scalar's coefficients are $1$, $-m_0^{2}$ and $-\varpi_{\mathrm{cpl}}/4$. No $A_{\imath} A_{\imath}$, $F^{3}$, $F^{4}$, four-fermion or magnetic-moment term appears: each absence is the fields slot's theorem. The kinetic and vertex terms are printed separately because the quadratic part and the interaction part must be separated before a propagator and a vertex can be read off; written with the covariant derivative they are one line. That pairing is why the massive theory has no separate chiral conservation law and the massless one does. The scalar line is optional, and when it is present it carries the same charge in the derivative and adds a second vertex, the seagull.

### 2. The status of each coefficient

| coefficient | status | why |
|---|---|---|
| $-\tfrac14$ | fixed | energy positivity |
| kinetic | fixed | canonical anticommutator |
| $m_fc$ | measured | nine masses |
| $e$ | measured | one coupling |
| $m_0$, $\varpi_{\mathrm{cpl}}$ | optional | scalar kept |
| $\theta$ | omitted | total derivative |

A normalisation is fixed by the field's definition — $A_{\imath}$'s momentum is $\vec E$, $\psi_f$'s anticommutator is $1/(2\pi)$ times a delta — so changing it changes convention, not physics. The masses are eigenvalues nothing fixes; $\theta$'s coefficient no local experiment measures. A coefficient fixed by a normalisation is fixed by a statement about what the field is: the canonical momentum of $A_{\imath}$ is $\vec E$, and the canonical anticommutator of $\psi_f$ is $1/(2\pi)$ times a delta function. Change the normalisation and the coefficient changes and the physics does not, which is the definition of a convention. The $\tfrac14$ is the one that looks like a parameter and is not. A reader who asks why the density has nine masses and one charge has found the asymmetry between the gauge sector and the matter sector: the gauge principle fixes the couplings' structure and leaves the masses free.

### 3. Why the curvature's coefficient is not a parameter

With coefficient $a$, $\mathcal L=-\tfrac{a}{4}F^{2}+\cdots$, the momentum is $\Pi_i=aE_i$ and
$$
\mathcal H=\frac{\Pi_i\Pi_i}{2a}+\frac{a}{2}B_iB_i=\frac{a}{2}\bigl(\vec E^{2}+\vec B^{2}\bigr),
$$
so $a=1$ means the energy is $\tfrac12(\vec E^{2}+\vec B^{2})$. Under $A_{\imath}\mapsto\lambda A_{\imath}$, $F\mapsto\lambda F$ and the curvature term is $-\tfrac{a\lambda^{2}}{4}F^{2}$; but the covariant derivative contains $\kappa A_{\imath}$ with $\kappa=2\pi e$, so
$$
A_{\imath}\mapsto\lambda A_{\imath},\qquad a\mapsto a/\lambda^{2},\qquad \kappa\mapsto\kappa/\lambda,\qquad a^{1/2}\kappa\ \text{invariant}.
$$
Fixing $a=1$ fixes the charge's unit, not a coupling: $a=2$ with half the charge is the same theory, because the invariant is $a^{1/2}\kappa$ and the only genuine parameter of the gauge sector is $\kappa$, which is measured. The matter fields obey the same argument: $\psi_f\mapsto\mu\psi_f$ moves the kinetic and mass terms by $\mu^{2}$, so it moves both together and changes no ratio, and the nine mass ratios are the content's. What would break the argument is a term mixing the two rescalings, a coupling absorbed by neither; the abelian density has none.

### 4. The two invariants and the plane wave

Two field strengths give two invariants,
$$
\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}=2\bigl(\vec B^{2}-\vec E^{2}\bigr),\qquad \sum_{\imath,\jmath}F_{\imath\jmath}\tilde F_{\imath\jmath}\propto\vec E\cdot\vec B,\qquad \tilde F_{\imath\jmath}=\tfrac12\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma}.
$$
The first is kept; the second is omitted as a total derivative, whose integral is the instanton number (zero on the trivial bundle), and parity-odd. On a plane wave $|\vec E|=|\vec B|$ and $\vec E\perp\vec B$, so both invariants vanish and $\mathcal L_{\mathrm{em}}=0$. The second invariant is omitted for three reasons that agree: it is a total derivative, so it contributes nothing to the equation of motion; its integral is the instanton number, which vanishes on the trivial bundle of this category; and it is parity-odd, so a nonzero coefficient would be a parity-violating coupling of the photon to the vacuum that the content does not supply. The energy is not the density: $\tfrac12(\vec E^{2}+\vec B^{2})$ is $T_{00}$, while the density is $-\tfrac12(\vec E^{2}-\vec B^{2})$ plus matter, so a wave has zero density and nonzero energy; the density is bounded below by $-\tfrac12(\vec E^{2}+\vec B^{2})$.

### 5. The action, minimal coupling, and the one charge

$$
S=\int\mathrm d^{4}r\,\mathcal L_{\mathrm{em}}=\int\mathrm d^{4}r_{\Phi}\,\mathcal L_{\mathrm{em}},
$$
with $\theta=2\pi S$ dimensionless; the $\theta$ term is a surface term at every order. Minimal coupling is forced: under $\psi_f\mapsto e^{2\pi iQ_f\Lambda}\psi_f$ the kinetic term shifts by $\partial_{\imath}\Lambda$, and exactly one shift cancels it,
$$
A_{\imath}\longmapsto A_{\imath}-\frac{1}{2\pi e}\partial_{\imath}\Lambda,
$$
with $D_{\imath}=\partial_{\imath}+2\pi ieA_{\imath}$; a coupling outside the derivative or with another power leaves an uncancelled term. The same $e$ appears in the derivative, the current $J_{\imath}=-\partial\mathcal L/\partial A_{\imath}=2\pi e\sum_f\bar\psi_f\mathbf{g}_{\imath} Q_f\psi_f$ plus the scalar's piece, and the vertex $-2\pi e\bar\psi_f\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath} Q_f\psi_f$. Their equality is the tree-level Ward identity, making the charge universal: a particle's coupling to the field, its contribution to the source and its response to the potential are one number and not three. electron $Q=-1$ with $e^{2}=\alpha_u=1/861.023$, and the sign is the content's, not the algebra's. Minimal coupling is moreover forced: a coupling outside the derivative leaves a term in $\partial_{\imath}\Lambda$ that no shift of $A_{\imath}$ absorbs, and a coupling with a different power of $A_{\imath}$ leaves a mismatch at order $e^{2}$.

### 6. The current, the stress, and the free layer

The current is conserved identically by the local phase's Noether identity and is the Maxwell source. The stress is the sum of three positive terms — Maxwell, Dirac, scalar: the Maxwell part is traceless in four dimensions, the Dirac part has trace $m_f\bar\psi_f\psi_f$, and the scalar quartic is positive for $\varpi_{\mathrm{cpl}}>0$. The free layer is the density with the vertex deleted, $e=0$; it is not the $e\to0$ limit, since $g,g_{\mathrm Y}\to0$ deletes the whole gauge sector. The layers are complementary, not nested: the crossing is a deletion, not a limit. Sending $g$ and $g_{\mathrm Y}$ to zero sends the whole gauge sector with them, so the free layer is the density with the interaction term absent. The density's stress is what the fluid slot reads as an energy density and a pressure; a negative contribution would make the fluid unstable, and the sign of each term is fixed by the positivity of the energy.

## What the Article Does Not Claim

- It does not vary the density or fix a gauge; those are the field-equation and gauge slots.
- It does not include gauge-fixing, ghost, counterterm, higher-dimension or gravitational terms.
- It does not make the free layer the $e\to0$ limit: that deletes the gauge field too.
- It does not fix the masses or $e$: their values are the measurement's.

## Five-Sentence Summary

1. The density is Maxwell plus Dirac plus an optional scalar, one charge in derivative, current and vertex.
2. The $-\tfrac14$ and kinetic terms are normalisations, the masses and $e$ measured, the scalar's optional, $\theta$ omitted.
3. The curvature's coefficient is a unit choice, since $a^{1/2}\kappa$ is invariant under $A\mapsto\lambda A$.
4. The two invariants vanish on a wave, so the density vanishes pointwise while the energy does not.
5. The action is the four-volume integral, minimal coupling is forced, and the free layer deletes the vertex.

## One-Sentence Version

Maxwell plus Dirac plus an optional scalar, one charge in derivative, current and vertex, integrates to the action whose $-\tfrac14$ is a normalisation, whose masses and $e$ are measured, and whose free layer is the density with the vertex deleted.

## What This Simplification Omits

- The fuller conventions, the coefficient discussion, the minimal-coupling derivation, the de-gauging prose, the fourteen checks, the notation summary, the summary, and the further reading.

Kept: the boxed density and scalar line; the status table; the $a$-rescaling; the two invariants and their vanishing on a wave; the density-energy distinction; the action with $\theta$; minimal coupling and the one charge; and the current, stress and free layer.
